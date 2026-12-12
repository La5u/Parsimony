"""Leave one repository out across all languages of the published human-fix boards."""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path

from . import site, storage
from .deepswe import cluster
from .scoring import score_records

ROOT = Path(__file__).resolve().parents[1]
METRIC = 'human-task-net-ratio-merged-v1'


def board_directories(go_dir=None):
    """Match scripts/rebuild-site.sh, including language order."""
    examples = ROOT / 'examples'
    languages = ('python', 'javascript', 'typescript', 'go')
    boards = {
        'index': {lang: examples / f'hlb-deepswe-{lang}' for lang in languages},
        'swe-milestone': {lang: examples / f'swe-milestone-{lang}' for lang in ('go', 'typescript', 'python')},
    }
    if go_dir is not None:
        boards['models'] = {lang: examples / f'deepswe-{lang}' for lang in languages[:-1]}
        boards['models']['go'] = Path(go_dir)
    return boards


def load_language(directory):
    panel = directory / 'score-panel.json'
    paths = [p for p in sorted(directory.glob('*.jsonl*')) if p.name.removesuffix('.gz') != 'population.jsonl']
    inputs = []

    def read(path):
        raw = storage.read_bytes(path)
        inputs.append(dict(file=path.name.removesuffix('.gz'), sha256=hashlib.sha256(raw).hexdigest()))
        return raw

    return json.loads(read(panel)), [json.loads(line) for p in paths for line in read(p).split(b'\n')
                                     if line.strip()], inputs


def load_board(directories):
    boards, inputs = {}, {}
    for lang, directory in directories.items():
        panel, records, inputs[lang] = load_language(directory)
        boards[lang] = panel, records
    return boards, inputs


def repositories(records):
    """Recover a single repository per base task across agents and attempts."""
    repos = {}
    for r in records:
        task = cluster(r['task_id'])
        repo = r.get('provenance', {}).get('repo')
        if repo and repos.setdefault(task, repo).casefold() != repo.casefold():
            raise ValueError(f'conflicting repositories for {task}')
    for r in records:
        if cluster(r['task_id']) not in repos:
            raise ValueError(f"missing repository for {r['task_id']}")
    return repos


def prepare(boards):
    pairs, omissions, canonical = defaultdict(dict), defaultdict(lambda: defaultdict(list)), {}
    for language, (panel, records) in boards.items():
        score_records(panel, records)
        repos = repositories(records)
        for task, repo in repos.items():
            repo = canonical.setdefault(repo.casefold(), repo)
            omissions[repo][language].append(task)
        groups = defaultdict(list)
        for r in records:
            groups[r['agent']].append(r)
        human = site.human_by_task(records)
        for agent, rows in groups.items():
            own = site.solved_by_task(rows)
            pairs[agent][language] = [(canonical[repos[t].casefold()], (v[0], human[t]))
                                      for t, v in own.items() if t in human]
    return pairs, omissions


def evaluate(pairs, languages, minimum, removed=None):
    rows, eligible = {}, {}
    for agent, by_language in pairs.items():
        usable = site.usable_language_pairs({
            lang: [pair for repo, pair in tasks if repo != removed] for lang, tasks in by_language.items()})
        value = site.merged_ratio(usable)
        count = sum(map(len, usable.values()))
        ratio = round(value, 3) if value is not None else None
        partial = len(by_language) < languages
        rows[agent] = dict(ratio=ratio, comparison_tasks=count, partial=partial, rank=None)
        if not partial and ratio is not None and count >= minimum:
            eligible[agent] = ratio
    for agent, ratio in eligible.items():
        rows[agent]['rank'] = 1 + sum(other < ratio for other in eligible.values())
    return rows


def verify(page, baseline, minimum, tasks):
    if (page['ranking_metric'] != METRIC or page['min_rank_tasks'] != minimum or page['task_count'] != tasks
            or len(page['models']) != len(baseline)):
        raise ValueError('published merged board population or metric mismatch')
    values = {m['agent']: m['human_task_net'] for m in page['models']
              if not (m.get('few_tasks') or m.get('partial')) and m['human_task_net'] is not None}
    for model in page['models']:
        agent = model['agent']
        rank = 1 + sum(v < values[agent] for v in values.values()) if agent in values else None
        if baseline.get(agent) != dict(ratio=model['human_task_net'], comparison_tasks=model['human_task_net_tasks'],
                                       partial=bool(model.get('partial')), rank=rank):
            raise ValueError(f'published merged baseline mismatch for {agent}')


def leaders(rows):
    return sorted(a for a, row in rows.items() if row['rank'] == 1)


def diagnose(boards, page):
    pairs, omissions = prepare(boards)
    tasks = sum(len(ts) for langs in omissions.values() for ts in langs.values())
    minimum = site.min_rank_tasks(tasks)
    baseline = evaluate(pairs, len(boards), minimum)
    verify(page, baseline, minimum, tasks)
    first = leaders(baseline)
    cases, results = {}, defaultdict(list)
    for repo, langs in sorted(omissions.items()):
        rows = evaluate(pairs, len(boards), minimum, repo)
        lost, gained = [], []
        for agent, row in rows.items():
            before = baseline[agent]['rank']
            after = row['rank']
            if before is not None and after is None:
                lost.append(agent)
            if before is None and after is not None:
                gained.append(agent)
            results[agent].append(dict(removed=repo, **row))
        winners = leaders(rows)
        cases[repo] = dict(tasks={lang: sorted(ts) for lang, ts in langs.items()},
                           leaders=winners, leaders_changed=winners != first,
                           lost_eligibility=sorted(lost), gained_eligibility=sorted(gained))
    for agent, base in baseline.items():
        rows = results[agent]
        ranks = [r['rank'] for r in rows if r['rank'] is not None]
        ratios = [r['ratio'] for r in rows if r['ratio'] is not None]
        shifts = [dict(removed=r['removed'], rank=r['rank'], ratio=r['ratio'],
                       rank_change=r['rank'] - base['rank']) for r in rows
                  if base['rank'] is not None and r['rank'] is not None]
        base.update(name=site.label(agent), unranked_scenarios=len(rows) - len(ranks),
                    rank_range=[min(ranks), max(ranks)] if ranks else None,
                    ratio_range=[min(ratios), max(ratios)] if ratios else None,
                    largest_rank_change=max(shifts, key=lambda s: abs(s['rank_change']), default=None))
    return dict(diagnostic_version='merged-repository-omission-v1', ranking_metric=METRIC,
                min_rank_tasks=minimum, base_tasks=tasks, repositories=len(cases), leaders=first,
                leader_changes=sum(c['leaders_changed'] for c in cases.values()),
                models=baseline, leave_one_repository_out=cases)


def markdown(board, report):
    models = report['models']
    cases = report['leave_one_repository_out']

    def names(agents):
        return ', '.join(models[a]['name'] for a in agents) or '—'

    lines = [f'# Repository sensitivity for {board}.html', '',
             f"Baseline leader(s) — {names(report['leaders'])}. "
             f"The leader set changes in {report['leader_changes']} of {len(cases)} omissions.", '',
             'Each omission removes one repository across all languages and attempts. '
             'Solved, measured attempts are averaged per task. Each language contributes its ratio of sums '
             'against human fixes, weighted by comparable tasks when its denominator is positive. '
             f"Ranks use three-decimal ratios and the original {report['min_rank_tasks']}-task minimum. "
             'Partial entries stay unranked. These ranges describe omissions and give no confidence level.', '',
             '## Changes in leaders or eligibility', '',
             '| Removed | Leaders after removal | Lost rank eligibility | Gained eligibility |',
             '|---|---|---|---|']
    for repo, case in cases.items():
        if case['leaders_changed'] or case['lost_eligibility'] or case['gained_eligibility']:
            lines.append(f"| {repo} | {names(case['leaders'])} | {names(case['lost_eligibility'])} "
                         f"| {names(case['gained_eligibility'])} |")
    if lines[-1].startswith('|---'):
        lines.append('| None | — | — | — |')
    lines.extend(['', '## Ranges across omissions', '',
                  'Rank ranges cover eligible cases only. The last column shows one largest absolute '
                  'rank change while eligible. Positive changes mean a worse rank.', '',
                  '| Entry | Rank | Ratio | Rank range | Ratio range | Unranked cases | Largest shift |',
                  '|---|---:|---:|---:|---:|---:|---|'])
    for row in sorted(models.values(), key=lambda r: (r['rank'] or len(models) + 1, r['name'])):
        shift = row['largest_rank_change']
        change = f"{shift['rank_change']:+} ({shift['removed']})" if shift and shift['rank_change'] else '—'
        ranks = '–'.join(map(str, row['rank_range'])) if row['rank_range'] else '—'
        ratios = '–'.join(f'{v:.3f}' for v in row['ratio_range']) if row['ratio_range'] else '—'
        ratio = f"{row['ratio']:.3f}" if row['ratio'] is not None else '—'
        lines.append(f"| {row['name']} | {row['rank'] or '—'} | {ratio} | {ranks} | {ratios} "
                     f"| {row['unranked_scenarios']} | {change} |")
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--go-dir', type=Path, help='DeepSWE Go scalars including release 1.0, required for models')
    parser.add_argument('--all-reports', action='store_true',
                        help='Reuse the validated board inputs for metric and harness reports')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for board, directories in board_directories(args.go_dir).items():
        boards, inputs = load_board(directories)
        html = (ROOT / 'site' / f'{board}.html').read_text()
        page = json.loads(html.split('id="parsimony-data" type="application/json">')[1].split('</script>')[0])
        report = dict(board=board, inputs=inputs, **diagnose(boards, page))
        path = args.output / f'merged-{board}.json'
        path.write_text(json.dumps(report, indent=2, sort_keys=True, allow_nan=False) + '\n')
        path.with_suffix('.md').write_text(markdown(board, report))
        print(f"{board}: verified {len(report['models'])} entries, {report['leader_changes']} "
              f"leader changes in {report['repositories']} omissions")

        if args.all_reports:
            from . import harness_effects, metric_robustness
            metric_robustness.write_report(board, boards, inputs, args.output)
            if board == 'index':
                harness_effects.write_report(boards, inputs, args.output)
        del boards  # release the large reference panels before loading the next board


if __name__ == '__main__':
    main()
