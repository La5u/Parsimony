"""Offline 80/20 task-normalized scoring of existing full-file measurements."""
import argparse
from bisect import bisect_left, bisect_right
import hashlib
import json
import math
import statistics
from pathlib import Path

from .benchmark import read_jsonl
from . import storage

VERSION = 'parsimony-80-20-v0.5'
UNCALIBRATED = 'full-population-uncalibrated-bounds-v1'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def metrics(m):
    require(isinstance(m, dict) and m.get('mode') == 'full_file', 'full-file metrics required')
    for key in ('units_added', 'units_deleted', 'churn'):
        require(type(m.get(key)) is int and m[key] >= 0, f'invalid {key}')
    require(type(m.get('net_units')) is int, 'integer net delta required')
    require(m['net_units'] == m['units_added'] - m['units_deleted'], 'net mismatch')
    require(m['churn'] == m['units_added'] + m['units_deleted'], 'churn mismatch')
    return m


def measured(r):
    """Complete full-file unit measurements (units are None when a file does not parse)."""
    return r['analysis_status'] == 'ok' and bool(r.get('metrics')) and r['metrics'].get('churn') is not None


def out_of_scope(m):
    """Every touched file was excluded: the fix is unmeasured, not a zero footprint."""
    return bool(m.get('touched_files')) and set(m.get('excluded_files', [])) == set(m['touched_files'])


def unique(records):
    seen = set()
    for r in records:
        key = (r['agent'], r['task_id'])
        require(key not in seen, f'duplicate agent/task: {key}')
        require(type(r['resolved']) is bool, 'resolved must be boolean')
        seen.add(key)


def freeze(records, name):
    records = list(records)
    unique(records)
    require(bool(records), 'empty reference records')
    tracks = [r.get('measurement_track') for r in records]
    require(all(track == tracks[0] for track in tracks), 'mixed measurement tracks')
    versions = {(r['analyzer_version'], r['python_version']) for r in records}
    require(len(versions) == 1, 'mixed analyzer/Python versions')
    tasks = {r['task_id']: [] for r in records}
    for r in records:
        if not r['resolved'] or not measured(r):
            continue
        if out_of_scope(metrics(r['metrics'])):
            continue  # an unmeasured patch cannot calibrate footprint percentiles
        tasks[r['task_id']].append({key: r[key] for key in ('agent', 'metrics', 'provenance')})
    for task, refs in tasks.items():
        require(bool(refs), f'no successful reference patch for {task}; select the cohort explicitly')
        bases = {(r['provenance']['repo'], r['provenance']['base_commit']) for r in refs}
        require(len(bases) == 1, f'mixed base repositories/commits: {task}')
    analyzer, python = next(iter(versions))
    panel = dict(score_version=VERSION, name=name, scope='fixed-cohort-sample',
                 analyzer_version=analyzer, python_version=python,
                 net_weight=0.8, churn_weight=0.2, failure_cap=25,
                 tasks={task: sorted(refs, key=lambda r: r['agent']) for task, refs in sorted(tasks.items())})
    if tracks[0] is not None:
        panel['measurement_track'] = tracks[0]
    return panel


def freeze_population(records, name, population):
    """Keep an independently frozen population; absent calibration gets bounds.

    The successful/failed formulas are unchanged. This never creates reference
    measurements or selects task membership from candidate success.
    """
    records = list(records)
    unique(records)
    require(bool(records), 'empty records')
    require(population.get('format') == 'parsimony-beta-population-v1', 'invalid frozen population')
    bases = population.get('tasks', {})
    require(bool(bases) and len(bases) == population['task_count'], 'invalid population task count')
    versions = {(r['analyzer_version'], r['python_version']) for r in records}
    require(len(versions) == 1, 'mixed analyzer/Python versions')
    for r in records:
        require(r['task_id'] in bases, 'record outside frozen population')
        require(r.get('measurement_track') == population.get('measurement_track'), 'mixed measurement tracks')
        require(r['python_version'] == population['python_version'], 'population Python version mismatch')
        require(r.get('analyzer_commit') == population['analyzer_commit'], 'population analyzer commit mismatch')
        expected = bases[r['task_id']]
        require((r['provenance'].get('repo'), r['provenance'].get('base_commit')) ==
                (expected['repo'], expected['base_commit']), 'population base commit mismatch')
    eligible = [r for r in records if r['resolved'] and measured(r) and not out_of_scope(metrics(r['metrics']))]
    analyzer, python = next(iter(versions))
    panel = (freeze(eligible, name) if eligible else
             dict(score_version=VERSION, name=name, analyzer_version=analyzer, python_version=python,
                  net_weight=0.8, churn_weight=0.2, failure_cap=25, tasks={}))
    panel.update(scope='independently-frozen-full-population', calibration_policy=UNCALIBRATED,
                 population_sha256=hashlib.sha256(json.dumps(population, sort_keys=True).encode()).hexdigest(),
                 analyzer_commit=population['analyzer_commit'],
                 task_bases=bases, tasks={t: panel['tasks'].get(t, []) for t in sorted(bases)})
    if population.get('measurement_track') is not None:
        panel['measurement_track'] = population['measurement_track']
    return panel


def quantile(values, p):
    """Linearly interpolated sample quantile (numpy's default); index flooring biased upper bounds low."""
    ordered = sorted(values)
    if not ordered:
        raise ValueError('quantile requires at least one value')
    position = p * (len(ordered) - 1)
    low = int(position)
    high = min(low + 1, len(ordered) - 1)
    return ordered[low] + (ordered[high] - ordered[low]) * (position - low)


def percentile(value, references):
    return sum((value < ref) + 0.5 * (value == ref) for ref in references) / len(references)


def reference_index(refs):
    churns = sorted(r['metrics']['churn'] for r in refs)
    return (sorted(r['metrics']['net_units'] for r in refs), churns,
            max(1, statistics.median(churns)) if churns else None)


def indexed_percentile(value, ordered):
    # Same strict wins and half-credit ties as percentile(), without a scan per candidate.
    return (len(ordered) - .5 * (bisect_left(ordered, value) + bisect_right(ordered, value))) / len(ordered)


def task_score(record, refs, *, index=None):
    """Return a point or conservative bounds; missing data never means zero."""
    if record is None:
        return dict(status='unknown', score=None, lower=-25, upper=100)
    resolved = record['resolved']
    categories = set(record.get('published_result_categories', []))
    no_attempt = bool(categories & {'no_generation', 'no_submission'})
    empty = 'empty_patch' in categories
    failed = bool(categories & {'unresolved', 'failed', 'not_resolved'})
    require(not (resolved and (no_attempt or empty or failed)), 'resolved record carries a failure/no-attempt category')
    if not resolved and (no_attempt or empty):
        # Do not grant a zero penalty to a nonempty attempted patch mislabeled no_generation/empty_patch.
        empty_hash = hashlib.sha256(b'').hexdigest()
        patch_hash = record.get('provenance', {}).get('patch_sha256')
        require(patch_hash in (None, empty_hash), 'no-attempt/empty record contains a nonempty patch')
        require(record.get('metrics') is None, 'no-attempt/empty record unexpectedly carries metrics')
        # Spec section 6: an explicitly empty failed patch scores 0, like no attempt.
        return dict(status='no_attempt' if no_attempt else 'empty_patch', score=0, lower=0, upper=0)
    if not resolved and (not failed or 'no_logs' in categories):
        return dict(status='unknown', score=None, lower=-25, upper=100)
    if not measured(record):
        return dict(status='missing_metrics', score=None,
                    lower=1 if resolved else -25, upper=100 if resolved else 0)
    m = metrics(record['metrics'])
    if out_of_scope(m):
        return dict(status='out_of_scope', score=None,
                    lower=1 if resolved else -25, upper=100 if resolved else 0)
    if not refs:
        # Unknown calibration is not a zero score or an invented reference.
        # These enclose every possible unchanged 80/20 score / failure scale.
        return dict(status='uncalibrated', score=None,
                    lower=1 if resolved else -25, upper=100 if resolved else 0)
    expected = refs[0]['provenance']
    actual = record['provenance']
    require((actual.get('repo'), actual.get('base_commit')) == (expected['repo'], expected['base_commit']),
            'candidate base repository/commit differs from frozen reference')
    nets, churns, scale = index if index is not None else reference_index(refs)
    if resolved:
        net = indexed_percentile(m['net_units'], nets)
        churn = indexed_percentile(m['churn'], churns)
        score = 1 + 99 * (0.8 * net + 0.2 * churn)
        details = dict(net_percentile=net, churn_percentile=churn)
    else:
        growth = max(m['net_units'], 0)
        burden = 0.8 * growth / (scale + growth) + 0.2 * m['churn'] / (scale + m['churn'])
        score = -25 * burden
        details = dict(failure_scale=scale, failure_burden=burden)
    return dict(status='resolved' if resolved else 'failed', score=score, lower=score, upper=score, **details)


def require_measurement_track(panel, record):
    require(record.get('measurement_track') == panel.get('measurement_track'),
            'incompatible measurement track')


def score_records(panel, records):
    records = list(records)
    require(panel['score_version'] == VERSION, 'unsupported score version')
    require((panel['net_weight'], panel['churn_weight'], panel['failure_cap']) == (0.8, 0.2, 25),
            'weights differ from score version')
    require(bool(panel['tasks']), 'empty task set')
    bounded = panel.get('calibration_policy') == UNCALIBRATED
    if bounded:
        require(panel.get('scope') == 'independently-frozen-full-population', 'invalid bounded panel scope')
        require(set(panel.get('task_bases', {})) == set(panel['tasks']), 'bounded panel population mismatch')
    for task, refs in panel['tasks'].items():
        require(bool(refs) or bounded, 'empty reference panel for task')
        require(len({r['agent'] for r in refs}) == len(refs), 'duplicate reference agent')
        bases = {(ref['provenance']['repo'], ref['provenance']['base_commit']) for ref in refs}
        require(len(bases) <= 1, f'mixed reference base repositories/commits: {task}')
        for ref in refs:
            metrics(ref['metrics'])
            require(not out_of_scope(ref['metrics']), 'out-of-scope reference')
            if bounded:
                expected = panel['task_bases'][task]
                require(not out_of_scope(ref['metrics']), 'out-of-scope reference')
                require((ref['provenance'].get('repo'), ref['provenance'].get('base_commit')) ==
                        (expected['repo'], expected['base_commit']), 'reference base differs from frozen population')
    unique(records)
    groups = {}
    for r in records:
        require_measurement_track(panel, r)
        require((r['analyzer_version'], r['python_version']) ==
                (panel['analyzer_version'], panel['python_version']), 'incompatible analyzer/Python version')
        if bounded:
            require(r.get('analyzer_commit') == panel['analyzer_commit'], 'candidate analyzer commit differs from population')
            require(r['task_id'] in panel['task_bases'], 'candidate outside frozen population')
            expected = panel['task_bases'][r['task_id']]
            require((r['provenance'].get('repo'), r['provenance'].get('base_commit')) ==
                    (expected['repo'], expected['base_commit']), 'candidate base differs from frozen population')
        groups.setdefault(r['agent'], {})[r['task_id']] = r
    results = []
    indices = {t: reference_index(refs) for t, refs in panel['tasks'].items()}
    for agent, group in sorted(groups.items()):
        tasks = {t: task_score(group.get(t), refs, index=indices[t]) for t, refs in panel['tasks'].items()}
        n = len(tasks)
        known = [v['score'] for v in tasks.values() if v['score'] is not None]
        complete = len(known) == n
        for r in group.values():
            rate = r['resolve_rate']
            require(type(rate) in (int, float) and math.isfinite(rate) and 0 <= rate <= 1,
                    'invalid published resolve rate')
        rates = {r['resolve_rate'] for r in group.values()}
        require(len(rates) == 1, 'inconsistent published resolve rate')
        results.append(dict(agent=agent, score_version=VERSION, panel=panel['name'],
                            score=sum(known) / n if complete else None,  # same arithmetic as the bounds
                            lower=sum(t['lower'] for t in tasks.values()) / n,
                            upper=sum(t['upper'] for t in tasks.values()) / n,
                            success_credit=sum(max(v, 0) for v in known) / n if complete else None,
                            failure_penalty=-sum(min(v, 0) for v in known) / n if complete else None,
                            task_count=n, scored_tasks=len(known), published_resolve_rate=next(iter(rates)),
                            tasks=tasks))
    return sorted(results, key=lambda r: (r['score'] is None, -(r['score'] or 0), r['agent']))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    make = commands.add_parser('freeze', help='freeze a reference panel; refuses to overwrite')
    make.add_argument('records', nargs='+')
    make.add_argument('--name', required=True)
    make.add_argument('--output', required=True)
    make.add_argument('--population', help='independently frozen population; retain uncalibrated tasks as bounds')
    run = commands.add_parser('score', help='score existing JSONL against an unchanged panel')
    run.add_argument('panel')
    run.add_argument('records', nargs='+')
    run.add_argument('--output', required=True)
    args = parser.parse_args()
    try:
        records = [r for path in args.records for r in read_jsonl(path)]
        if args.command == 'freeze':
            result = (freeze_population(records, args.name, json.loads(storage.read_text(args.population)))
                      if args.population else freeze(records, args.name))
            result['source_sha256'] = {p: hashlib.sha256(storage.read_bytes(p)).hexdigest() for p in args.records}
        else:
            raw = storage.read_bytes(args.panel)
            panel = json.loads(raw)
            result = dict(panel_sha256=hashlib.sha256(raw).hexdigest(), score_version=VERSION,
                          scope=panel['scope'], leaderboard=score_records(panel, records))
        with storage.claim(args.output).open('x' if args.command == 'freeze' else 'w') as stream:
            stream.write(json.dumps(result, indent=2, allow_nan=False) + '\n')
        print(f'Wrote {args.output} (offline; no patch analysis)')
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f'error: {exc}\n')


if __name__ == '__main__':
    main()
