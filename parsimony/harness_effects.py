"""Descriptive footprint differences on the frozen DeepSWE harness cohort."""
import argparse
from collections import defaultdict
from itertools import combinations
import json
from math import copysign, log1p
from pathlib import Path
from statistics import fmean

from . import hlb
from .merged_diagnostics import board_directories, load_board, repositories
from .scoring import measured, out_of_scope, score_records

METRICS = {'net_units': 'Net units', 'units_added': 'Units added', 'churn': 'Churn',
           'net_tokens': 'Net tokens', 'complexity_delta': 'Complexity change'}
FACTORS = ('harness', 'model', 'effort')


def collect(boards):
    """One equally weighted observation per task, model, effort and harness."""
    tasks = {}
    attempts = 0
    for language, (_, records) in boards.items():
        repos = repositories(records)
        pooled = defaultdict(list)
        for r in records:
            m = r['metrics']
            if not (r['resolved'] and measured(r) and m['mode'] == 'full_file' and not out_of_scope(m)):
                continue
            if any(m.get(k) is None for k in METRICS):
                raise ValueError('incomplete footprint vector')
            task = r['task_id'].split('#')[0]
            model, effort, harness = r['agent'].removeprefix(hlb.PREFIX).split('_')
            pooled[task, model, effort, harness].append(m)
            attempts += 1
        for (task, model, effort, harness), rows in sorted(pooled.items()):
            key = language, task, repos[task].casefold()
            tasks.setdefault(key, {})[model, effort, harness] = {
                k: fmean(m[k] for m in rows) for k in METRICS}
    return tasks, attempts


def paired(tasks, metric, models):
    """Compare single-factor switches within complete model × effort × harness blocks."""
    first, second = models
    settings = [(m, e) for m in models for e in ('low', 'high')]
    by_task = []

    def gap(x, y):
        return 2 * abs(x - y) / (abs(x) + abs(y)) if x or y else 0.

    for (_, _, repo), cells in tasks.items():
        harnesses = sorted(h for m, e, h in cells if (m, e) == settings[0] and
                           all((model, effort, h) in cells for model, effort in settings))
        if len(harnesses) < 2:
            continue

        def value(m, e, h):
            return cells[m, e, h][metric]

        harness = fmean(gap(value(m, e, a), value(m, e, b))
                        for m, e in settings for a, b in combinations(harnesses, 2))
        model = fmean(gap(value(first, e, h), value(second, e, h))
                      for e in ('low', 'high') for h in harnesses)
        effort = fmean(gap(value(m, 'low', h), value(m, 'high', h)) for m in models for h in harnesses)
        by_task.append((repo, len(harnesses), harness, model, effort))
    if not by_task:
        return None
    differences = [h - m for _, _, h, m, _ in by_task]
    repos = sorted({row[0] for row in by_task})
    omissions = [fmean(d for row, d in zip(by_task, differences) if row[0] != repo)
                 for repo in repos] if len(repos) > 1 else []
    return dict(tasks=len(by_task), repositories=len(repos), cells=4 * sum(row[1] for row in by_task),
                gaps={name: round(fmean(row[i] for row in by_task), 6) for i, name in enumerate(FACTORS, 2)},
                harness_larger_tasks=sum(d > 0 for d in differences),
                harness_minus_model_range=[round(min(omissions), 6), round(max(omissions), 6)] if omissions else None)


def design(tasks):
    """Reference coding for model/harness and one symmetric effort contrast per varied model."""
    keys = sorted({k for cells in tasks.values() for k in cells})
    models = sorted({m for m, _, _ in keys})
    harnesses = sorted({h for _, _, h in keys})
    efforts = {m: {e for model, e, _ in keys if m == model} for m in models}
    varied = [m for m in models if len(efforts[m]) > 1]
    if any(efforts[m] != {'low', 'high'} for m in varied):
        raise ValueError('unexpected effort levels')
    columns = [('harness', h) for h in harnesses[1:]] + [('model', m) for m in models[1:]]
    columns += [('effort', m) for m in varied]
    rows = {}
    for m, e, h in keys:
        active = {('harness', h): 1, ('model', m): 1, ('effort', m): 1 if e == 'high' else -1}
        rows[m, e, h] = [(i, active[c]) for i, c in enumerate(columns) if c in active]
    return columns, rows, varied


def crossproducts(tasks, metric, columns, rows):
    """Per-repo [X,y]'[X,y] after subtracting each task's means, including predictor means."""
    size = len(columns) + 1
    repos = defaultdict(lambda: [[0.] * size for _ in range(size)])
    languages = defaultdict(list)
    for (lang, _, repo), cells in tasks.items():
        mat = repos[repo]
        totals = [0.] * size
        for key, metrics in cells.items():
            raw = metrics[metric]
            y = copysign(log1p(abs(raw)), raw)
            languages[lang].append(y)
            values = rows[key] + [(size - 1, y)]
            for i, x in values:
                totals[i] += x
                for j, v in values:
                    mat[i][j] += x * v
        for i, x in enumerate(totals):
            for j, v in enumerate(totals):
                mat[i][j] -= x * v / len(cells)
    total = sum(sum(y * y for y in ys) - sum(ys) ** 2 / len(ys) for ys in languages.values())
    return repos, total


def fit(mat, indices):
    """Solve the small positive-definite normal system. Fail closed on unidentified contrasts."""
    n = len(indices)
    a = [[mat[i][j] for j in indices] + [mat[i][-1]] for i in indices]
    for k in range(n):
        if a[k][k] < 1e-9:
            raise ValueError('singular design')
        for i in range(k + 1, n):
            factor = a[i][k] / a[k][k]
            for j in range(k + 1, n + 1):
                a[i][j] -= factor * a[k][j]
    beta = [0.] * n
    for i in reversed(range(n)):
        beta[i] = (a[i][-1] - sum(a[i][j] * beta[j] for j in range(i + 1, n))) / a[i][i]
    return list(zip(indices, beta))


def loss(mat, coefficients):
    return mat[-1][-1] + sum(x * (sum(mat[i][j] * y for j, y in coefficients) - 2 * mat[i][-1])
                             for i, x in coefficients)


def decompose(tasks, metric, columns, rows):
    repos, total = crossproducts(tasks, metric, columns, rows)
    full = [[sum(col) for col in zip(*rs)] for rs in zip(*repos.values())]
    within = full[-1][-1]
    if total <= 0 or within <= 1e-9:
        return None
    # Hold out the entire repository. Task means are nuisance parameters, so
    # held-out loss compares *within-task contrasts*, never absolute predictions.
    errors = {}
    for drop in ('full', *FACTORS):
        indices = [i for i, (name, _) in enumerate(columns) if name != drop]
        held = 0.
        for test in repos.values():
            train = [[x - y for x, y in zip(a, b)] for a, b in zip(full, test)]
            held += loss(test, fit(train, indices))
        errors[drop] = held
    return dict(task_share=round(1 - within / total, 6), held_out_r2=round(1 - errors['full'] / within, 6),
                unique={k: round((errors[k] - errors['full']) / within, 6) for k in FACTORS})


def report(tasks, attempts, inputs):
    columns, rows, models = design(tasks)
    metrics = {k: dict(matched=paired(tasks, k, models), adjusted=decompose(tasks, k, columns, rows))
               for k in METRICS}
    return dict(version='harness-effects-v1', inputs=inputs, attempts=attempts, tasks=len(tasks),
                repositories=len({t[2] for t in tasks}), cells=sum(map(len, tasks.values())),
                models=sorted({m for m, _, _ in rows}), varied=models, harnesses=len({h for _, _, h in rows}),
                metrics=metrics)


def markdown(data):
    first = data['metrics']['net_units']['matched']
    labels = {key.split('/')[-1].lower(): name for key, name in hlb.MODELS.items()}
    lines = ['# How much does the harness matter?', '',
             '## Changing one factor at a time', '',
             f"Only {' and '.join(labels[m] for m in data['varied'])} ran at both low and high reasoning effort. "
             "Keep a harness on a task only when all four settings have successful measured repairs. "
             "Keep tasks with at least two such harnesses. "
             f"This leaves {first['cells']:,} task–setup means over {first['tasks']} tasks "
             f"in {first['repositories']} repositories.", '',
             "For each switch, hold the other two factors fixed. Take the absolute difference divided "
             "by the mean of the two absolute footprints (zero for two zeros). Average over all pairs "
             "and settings within a task, then weight tasks equally. A 10% gap describes distance, "
             "without implying either side is larger. The last column removes each repository in turn "
             "and gives the range of harness gap minus model gap, in percentage points.", '',
             '| Footprint | Harness gap | Model gap | Effort gap | Tasks with larger harness gap | Omission range (pp) |',
             '|---|---:|---:|---:|---:|---:|']
    for k, label in METRICS.items():
        p = data['metrics'][k]['matched']
        lo, hi = p['harness_minus_model_range']
        gaps = ' | '.join(f"{100 * p['gaps'][key]:.2f}%" for key in FACTORS)
        lines.append(f"| {label} | {gaps} | {p['harness_larger_tasks']}/{p['tasks']} | "
                     f"{100 * lo:+.2f} to {100 * hi:+.2f} |")
    lines += ['', '## Which differences carry over to another repository?', '',
              f"All {len(data['models'])} models and {data['harnesses']} harnesses contribute "
              f"{data['attempts']:,} successful, in-scope full-file measurements, pooled into "
              f"{data['cells']:,} equally weighted task–setup means on {data['tasks']} tasks in "
              f"{data['repositories']} repositories. This includes sparse configurations. "
              "Both analyses use the same five scalars and never impute failures or missing patches.", '',
              "Transform each cell mean with sign(x) × log(1 + |x|) to limit the influence of large patches. "
              "Task share is the fraction of variation within languages accounted for by task means. "
              "The other columns use the **remaining within-task variation** as denominator.", '',
              "Fit additive least squares with task, model and harness indicators and a separate high–low "
              "contrast for each model tested at both efforts. Center predictors and outcomes within each task. "
              "For each repository, fit on all others and score the held-out within-task differences. "
              "Full R² compares pooled squared error against predicting no differences within a task. "
              "Each factor column gives the loss in R² when omitted and refitted, in percentage points. "
              "Contributions can overlap or be negative and need not sum to full R².", '',
              '| Footprint | Task share | Full R² | Harness (pp) | Model (pp) | Effort (pp) |',
              '|---|---:|---:|---:|---:|---:|']
    for k, label in METRICS.items():
        a = data['metrics'][k]['adjusted']
        unique = ' | '.join(f"{100 * a['unique'][key]:.2f}" for key in FACTORS)
        lines.append(f"| {label} | {100 * a['task_share']:.2f}% | {100 * a['held_out_r2']:.2f}% | {unique} |")
    lines += ['', '## Limits', '',
              "The first analysis favors tasks solved across many settings and covers a single model pair. "
              "The second includes single-effort models whose model and effort effects cannot be separated. "
              "Run variability and interactions can increase pairwise gaps without yielding stable additive effects. "
              "Selection on success, missing measurements and differences in solve rate preclude causal claims. "
              "Omission ranges are sensitivity checks, not confidence intervals.", '',
              '[Machine-readable results and input hashes](harness-effects.json)']
    return '\n'.join(lines) + '\n'


def write_report(boards, inputs, output):
    """Report on the validated harness board."""
    data = report(*collect(boards), inputs)
    (output / 'harness-effects.json').write_text(json.dumps(data, sort_keys=True, indent=2, allow_nan=False) + '\n')
    (output / 'harness-effects.md').write_text(markdown(data))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    boards, inputs = load_board(board_directories()['index'])
    for panel, records in boards.values():
        score_records(panel, records)
    args.output.mkdir(parents=True, exist_ok=True)
    write_report(boards, inputs, args.output)


if __name__ == '__main__':
    main()
