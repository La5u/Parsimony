"""Audit merged human-relative rankings under alternative frozen footprint metrics."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import statistics

from .deepswe import cluster
from .merged_diagnostics import board_directories, load_board
from .scoring import measured, out_of_scope, score_records
from .site import human_by_task, label, merged_ratio, min_rank_tasks, solved_by_task, human_pairs, usable_language_pairs

METRICS = ('net_units', 'units_added', 'churn', 'net_tokens', 'complexity_delta')


def language_pairs(records, metrics=METRICS):
    """Keep whole base tasks, including every attempt used for the website mean."""
    human = human_by_task(records)
    references, groups = {}, defaultdict(list)
    for r in records:
        groups[r['agent']].append(r)
        h = r.get('human_metrics')
        if h and h.get('mode') == 'full_file' and h.get('net_units') is not None and not out_of_scope(h):
            task = cluster(r['task_id'])
            values = tuple(h.get(k) for k in metrics)
            if references.setdefault(task, values) != values:
                raise ValueError(f'conflicting human scalars for {task}')
    result = {}
    for agent, rows in groups.items():
        own = solved_by_task(rows)
        baseline = human_pairs(own, human)
        attempts = defaultdict(list)
        for r in rows:
            task, m = cluster(r['task_id']), r.get('metrics')
            if task in references and r['resolved'] and measured(r) and m.get('mode') == 'full_file' and not out_of_scope(m):
                attempts[task].append(m)
        pairs = {k: [] for k in metrics}
        for task, patches in attempts.items():
            ref = references[task]
            if None in ref or any(m.get(k) is None for m in patches for k in metrics):
                continue
            for key, value in zip(metrics, ref):
                pairs[key].append((statistics.fmean(m[key] for m in patches), value))
        missing = len(baseline) - len(pairs['net_units'])
        # Ratios of sums allow negative individual changes, but require positive totals.
        excluded = [k for k, p in pairs.items() if p and sum(h for _, h in p) <= 0]
        result[agent] = dict(baseline=baseline, missing=missing, no_reference=len(own) - len(baseline),
                             excluded=excluded, pairs={} if excluded else pairs)
    return result


def ranks(scores, *, mid=False):
    """Competition ranks for display and average tied positions for Spearman."""
    values = list(scores.values())
    return {a: 1 + sum(x < v for x in values) + ((values.count(v) - 1) / 2 if mid else 0)
            for a, v in scores.items()}


def summarize(models, key):
    scores = {a: m['ratios'][key] for a, m in models.items() if m['ranked']}
    base = {a: models[a]['ratios']['net_units'] for a in scores}
    before, after = ranks(base), ranks(scores)
    rho = None
    if len(set(base.values())) > 1 and len(set(scores.values())) > 1:
        rho = round(statistics.correlation(list(ranks(base, mid=True).values()),
                                           list(ranks(scores, mid=True).values())), 6)
    for a in scores:
        models[a]['ranks'][key] = after[a]
    top = sorted((a for a in after if after[a] <= 3), key=after.get)
    return dict(spearman=rho, top_three=top, entered=[a for a in top if before[a] > 3],
                left=sorted(a for a in scores if before[a] <= 3 < after[a]),
                max_shift=max((abs(after[a] - before[a]) for a in scores), default=None))


def compare(languages, minimum, metrics=METRICS):
    models = {}
    for agent in sorted(set().union(*languages.values())):
        rows = {lang: data[agent] for lang, data in languages.items() if agent in data}
        full = len(rows) == len(languages)
        baseline = usable_language_pairs({lang: row['baseline'] for lang, row in rows.items()})
        count = sum(map(len, baseline.values()))
        common = {lang: row['pairs'] for lang, row in rows.items() if row['pairs'].get('net_units')}
        tasks = {lang: len(p['net_units']) for lang, p in common.items()}
        models[agent] = dict(
            name=label(agent), partial=not full, site_tasks=count,
            site_net=round(merged_ratio(baseline), 3) if baseline else None,
            missing_scalars=sum(row['missing'] for row in rows.values()),
            missing_human=sum(row['no_reference'] for row in rows.values()),
            nonpositive={lang: row['excluded'] for lang, row in rows.items() if row['excluded']},
            tasks=tasks, ranked=full and sum(tasks.values()) >= minimum,
            ratios={k: round(merged_ratio({lang: p[k] for lang, p in common.items()}), 3) if common else None
                    for k in metrics}, ranks={})
    site = ranks({a: m['site_net'] for a, m in models.items() if not m['partial'] and m['site_tasks'] >= minimum})
    summary = {k: summarize(models, k) for k in metrics}
    for agent, m in models.items():
        m['site_rank'] = site.get(agent)
    changed = [a for a, m in models.items() if m['site_tasks'] != sum(m['tasks'].values())
               or m['site_net'] != m['ratios']['net_units'] or m['site_rank'] != m['ranks'].get('net_units')]
    return dict(min_rank_tasks=minimum, ranked=sum(m['ranked'] for m in models.values()),
                baseline_changes=changed, metrics=summary, models=models)


def pair_support(records, shared, key):
    """Reuse the five-metric pairs unless a missing value or denominator changed support."""
    if any(row['missing'] or row['excluded'] for row in shared.values()):
        return language_pairs(records, ('net_units', key))
    return shared


def markdown(report):
    models = report['models']

    def names(agents):
        return ', '.join(models[a]['name'] for a in agents) or '—'

    lines = [f"# Metric robustness for {report['board']}", '',
             f"{report['ranked']} of {len(models)} setups rank with all language boards represented and "
             f"at least {report['min_rank_tasks']} shared tasks. Lower ratios rank first.", '',
             "Each setup keeps the same solved tasks across metrics. Different setups can solve different tasks. "
             "Successful full-file, in-scope attempts are averaged per task. Each language divides the sum of "
             "these means by the sum of human changes, then task counts weight the language ratios.", '',
             "A missing scalar drops the whole task. A nonpositive human total drops that language for the setup "
             "across all metrics. Missing or unmeasured solutions never count as zero. "
             "Small positive totals can amplify signed changes, especially complexity.", '',
             "## Effect of filtering", '']
    for m in models.values():
        for lang, keys in m['nonpositive'].items():
            lines.append(f"- {m['name']} loses {lang} because the human total is nonpositive for {', '.join(keys)}.")
    if not report['baseline_changes']:
        lines.append('Net ratios, task counts and ranks match the site baseline.')
    for agent in report['baseline_changes']:
        m = models[agent]
        lines.append(f"- {m['name']} moves from site rank {m['site_rank'] or '—'} to "
                     f"{m['ranks'].get('net_units', '—')} on net units "
                     f"({m['site_tasks']} → {sum(m['tasks'].values())} tasks).")
    lines += ['', '## Comparison on shared tasks', '',
             "Spearman compares three-decimal ratios with net units using average ranks for ties. "
             "A constant or undersized sample has no correlation. Top three and shifts use competition ranks.", '',
             'The first correlation uses tasks shared across all five metrics. The pairwise columns require '
             'only net units and the row metric, so an unavailable third metric cannot change the comparison. '
             'Shifts and top-three changes use the five-metric task set.', '',
             '| Metric | Spearman | Pairwise Spearman | Pairwise setups | Largest shift | Top three (ties included) | Entered | Left |',
             '|---|---:|---:|---:|---:|---|---|---|']
    for k, s in report['metrics'].items():
        rho = '—' if s['spearman'] is None else f"{s['spearman']:.3f}"
        pair = s.get('pairwise')
        pair_rho = '—' if not pair or pair['spearman'] is None else f"{pair['spearman']:.3f}"
        lines.append(f"| {k} | {rho} | {pair_rho} | {pair['ranked'] if pair else '—'} | "
                     f"{s['max_shift'] if s['max_shift'] is not None else '—'} | "
                     f"{names(s['top_three'])} | {names(s['entered'])} | {names(s['left'])} |")
    lines += ['', '## Ranks by setup', '', '| Setup | Tasks | ' + ' | '.join(METRICS) + ' |',
              '|---|---:|' + '---:|' * len(METRICS)]
    for m in sorted(models.values(), key=lambda m: (m['ranks'].get('net_units', len(models) + 1), m['name'])):
        lines.append(f"| {m['name']} | {sum(m['tasks'].values())} | "
                     + ' | '.join(str(m['ranks'].get(k, '—')) for k in METRICS) + ' |')
    return '\n'.join(lines) + '\n'


def write_report(board, boards, inputs, output):
    """Report on a board whose records have passed score_records validation."""
    languages, population = {}, 0
    pairwise = {k: {} for k in METRICS[1:]}
    for lang, (panel, records) in boards.items():
        population += len({cluster(t) for t in panel['tasks']} | {cluster(r['task_id']) for r in records})
        languages[lang] = language_pairs(records)
        for key, subset in pairwise.items():
            subset[lang] = pair_support(records, languages[lang], key)
    report = dict(version='merged-metric-robustness-v1', board=board, inputs=inputs,
                  **compare(languages, min_rank_tasks(population)))
    for key, subset in pairwise.items():
        pair = compare(subset, report['min_rank_tasks'], ('net_units', key))
        report['metrics'][key]['pairwise'] = dict(ranked=pair['ranked'], **pair['metrics'][key])
    path = output / f'metric-{board}'
    path.with_suffix('.json').write_text(json.dumps(report, indent=2, allow_nan=False) + '\n')
    path.with_suffix('.md').write_text(markdown(report))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--go-dir', type=Path, help='DeepSWE Go inputs including release 1.0, required for models')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for board, directories in board_directories(args.go_dir).items():
        boards, inputs = load_board(directories)
        for panel, records in boards.values():
            score_records(panel, records)
        write_report(board, boards, inputs, args.output)
        del boards


if __name__ == '__main__':
    main()
