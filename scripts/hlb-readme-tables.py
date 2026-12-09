"""Regenerate the ranking tables of the harness-comparison READMEs from the built site pages.

    python scripts/hlb-readme-tables.py   # after scripts/rebuild-site.sh

Rewrites, in examples/hlb-deepswe/README.md (site/index.html) and examples/hlb-deepswe-LANG/README.md
(site/harnesses-LANG.html), the table under '## Ranking' and the 'Averaged over its ranked setups' line.
"""
import json
import re
import statistics
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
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


rewrite('examples/hlb-deepswe/README.md', 'index.html')
for lang in ('python', 'javascript', 'typescript', 'go'):
    rewrite(f'examples/hlb-deepswe-{lang}/README.md', f'harnesses-{lang}.html')
