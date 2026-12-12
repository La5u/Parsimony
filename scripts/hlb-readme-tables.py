"""Regenerate harness coverage from frozen records and archived peer tables from the built pages.

    python scripts/hlb-readme-tables.py --coverage-only  # offline
    python scripts/hlb-readme-tables.py   # after scripts/rebuild-site.sh

Rewrites, in examples/hlb-deepswe/README.md (site/index.html) and examples/hlb-deepswe-LANG/README.md
(site/harnesses-LANG.html), the table under '## Archived peer ranking' and the 'Averaged over its ranked setups' line.
"""
import argparse
import json
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from parsimony import storage
from parsimony.benchmark import read_jsonl
from parsimony.scoring import measured, out_of_scope

LANGUAGES = ('python', 'javascript', 'typescript', 'go')
HEADER = ('| Rank | Model | Vs. others, same tasks | 95% range | Tasks | Net units, solved (mean) | '
          'Net units, all measured (mean) | Solved | Measured |\n|---:|---|---:|---|---:|---:|---:|---:|---:|')


def data(page):
    html = (ROOT / 'site' / page).read_text()
    return json.loads(re.search(r'<script id="parsimony-data" type="application/json"[^>]*>(.*?)</script>', html, re.S)[1])


def units(value):
    return '—' if value is None else f'{value:+,.1f}'


def table(d):
    minimum = d['min_rank_tasks']
    rows = d['models']
    ranked = sorted((m for m in rows if m.get('same_task_net') is not None and m['same_task_net_tasks'] >= minimum),
                    key=lambda m: (m['same_task_net'], m['name']))
    rest = sorted((m for m in rows if m not in ranked), key=lambda m: m['name'])
    lines, rank = [HEADER], {}
    for i, m in enumerate(ranked):
        rank[m['agent']] = rank[ranked[i - 1]['agent']] if i and m['same_task_net'] == ranked[i - 1]['same_task_net'] else i + 1
    for m in ranked + rest:
        r = m.get('same_task_net')
        ci = m.get('same_task_net_ci')
        lines.append('| ' + ' | '.join([
            str(rank.get(m['agent'], '—')), m['name'], '—' if r is None else f'{r:.2f}×',
            f'{ci[0]:.2f}–{ci[1]:.2f}×' if ci and m['agent'] in rank else '—',
            str(m.get('same_task_net_tasks') or '—'), units(m.get('measured_solved_net_mean')),
            units(m.get('measured_net_mean')), f"{100 * (m.get('resolve_rate') or 0):.1f}%",
            f"{m.get('measured_solved_attempts', 0)}/{m.get('upstream_solved_attempts', 0)}"]) + ' |')
    by = defaultdict(list)
    for m in ranked:
        by[m['color_group']].append(m['same_task_net'])
    means = sorted((statistics.mean(v), h) for h, v in by.items())
    average = ("Averaged over its ranked setups, each harness's ratio: "
               + ', '.join(f'{h} {v:.2f}×' for v, h in means) + '. Individual setups move further between low and high effort.')
    return '\n'.join(lines), average


def rewrite(readme, page):
    path = ROOT / readme
    text = path.read_text()
    rows, average = table(data(page))
    text, n = re.subn(r'\| Rank \| Model \|[^\n]*\n(?:\|[^\n]*\n)+', rows + '\n', text, count=1)
    assert n == 1, readme
    text = re.sub(r"Averaged over its ranked setups, each harness's ratio: .*", average, text, count=1)
    path.write_text(text)
    print(f'{readme}: {rows.count(chr(10)) - 1} rows')


def coverage(examples):
    setups = json.loads(storage.read_text(examples / 'hlb-deepswe/trials.json'))['setups']
    counts = defaultdict(Counter)
    for lang in LANGUAGES:
        folder = examples / f'hlb-deepswe-{lang}'
        tasks = json.loads(storage.read_text(folder / 'population.json'))['tasks']
        for name, setup in setups.items():
            outcomes = {f"{t['task']}#{t['attempt']}": t['outcome'] == 'pass' for t in setup['trials']}
            rows = read_jsonl(folder / f'{name}.jsonl')
            if len(rows) != len(tasks) or {r['task_id'] for r in rows} != tasks.keys():
                raise ValueError(f'{lang}/{name} does not cover the frozen population exactly once')
            for r in rows:
                if r['agent'] != 'hlb-deepswe_' + name or r['resolved'] != outcomes[r['task_id']]:
                    raise ValueError(f"{lang}/{name}/{r['task_id']} differs from frozen trials")
                status = r['analysis_status']
                if status == 'ok':
                    if not measured(r) or r['metrics']['mode'] != 'full_file':
                        raise ValueError(f'Incomplete measurement for {lang}/{name}')
                    if out_of_scope(r['metrics']):
                        status = 'excluded'
                elif status not in ('missing_patch', 'error'):
                    raise ValueError(f'Unknown analysis status {status}')
                counts[name][status, r['resolved']] += 1
    return counts


def coverage_text(counts):
    total = sum(counts.values(), Counter())
    lines = ['| Analysis result | All attempts | Successful attempts |', '|---|---:|---:|']
    for key, label in [('ok', 'Measured in scope'), ('excluded', 'All touched files excluded'),
                       ('missing_patch', 'Missing patch'), ('error', 'Analysis error')]:
        lines.append(f'| {label} | {total[key, True] + total[key, False]:,} | {total[key, True]:,} |')
    solved = sum(n for (_, passed), n in total.items() if passed)
    lines.append(f'| Total | {sum(total.values()):,} | {solved:,} |')
    glm = counts['glm-5.3-flash_high_opencode']
    ripple = counts['ripple-65b-preview_default_zcode']
    inkling = counts['inkling-2-mini_max_mistral-vibe']
    analyzed = sum(n for (k, _), n in total.items() if k in ('ok', 'excluded'))
    return '\n'.join(lines) + (
        f"\n\nAnalysis succeeded for {analyzed:,} attempts. The ranking tables count only in-scope successes "
        "in the numerator of **Measured** and all upstream successes in the denominator.\n\n"
        f"Ripple-65B Preview with ZCode accounts for {ripple['missing_patch', True] + ripple['missing_patch', False]} "
        f"missing patches, including {ripple['missing_patch', True]} of the {total['missing_patch', True]} missing "
        f"successful patches. Only {ripple['ok', True]} of its {sum(v for (_, passed), v in ripple.items() if passed)} "
        f"successes contributed a measurement. GLM-5.3 Flash (high) with OpenCode had "
        f"{glm['missing_patch', True]} missing successful patch. Inkling 2 Mini with Mistral Vibe had "
        f"{sum(v for (_, passed), v in inkling.items() if passed)} successes in {sum(inkling.values())} attempts "
        f"and {inkling['missing_patch', False] + inkling['missing_patch', True]} missing patches."
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--coverage-only', action='store_true')
    args = parser.parse_args()
    path = ROOT / 'examples/hlb-deepswe/README.md'
    summary = coverage_text(coverage(ROOT / 'examples'))
    text, n = re.subn(r'(?<=<!-- coverage -->\n).*?(?=\n<!-- /coverage -->)', summary, path.read_text(), flags=re.S)
    if n != 1:
        raise ValueError('Expected one coverage block')
    path.write_text(text)
    if not args.coverage_only:
        rewrite('examples/hlb-deepswe/README.md', 'index.html')
        for lang in LANGUAGES:
            rewrite(f'examples/hlb-deepswe-{lang}/README.md', f'harnesses-{lang}.html')


if __name__ == '__main__':
    main()
