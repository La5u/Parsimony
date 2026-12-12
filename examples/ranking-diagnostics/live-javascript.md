# Same-task net ratio diagnostics

Panel: `live-multilang-javascript-v1` · `same-task-net-diagnostics-v2`

Ratios compare net units against the peer mean on the same solved tasks. Ranking requires at least 15 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Claude Opus 4.6 · AMI Agent 0.7.0 | 1 | 0.562 | 23 | 54/60 | 0.337 | 1–2 | 1–1 | 1/38 |
| GPT-5.6 Sol · Slingshot 3.4.0 | 2 | 0.803 | 27 | 72/79 | 0.239 | 1–2 | 2–2 | 1/38 |
| GPT-5.5 · Slingshot 3.0.0 | 3 | 1.109 | 27 | 44/46 | 0.279 | 3–4 | 3–4 | 1/38 |
| Claude Sonnet 4.5 · Slingshot 2.6.0 | 4 | 1.114 | 15 | 21/23 | 0.332 | 3–4 | 3–4 | 12/38 |
| GPT-5.5 · Slingshot 2.6.0 | 5 | 1.556 | 25 | 30/31 | 0.230 | 4–5 | 4–5 | 1/38 |

Largest task share divides the largest absolute per-task comparison footprint by the total comparison footprint. Cancellation can make it exceed 1. Rank ranges exclude unranked scenarios.

## Interpretation

- Descriptive sensitivity, not confidence intervals or a replacement ranking.
- Successful measured repairs only; missing footprints are not imputed.
- Omissions keep the original board metric and minimum task count.
- Peer eligibility is recomputed. Rank changes from peer omission exclude the removed competitor.
- Pairwise comparisons use all shared solved measured base tasks, without the three-peer gate.
- Repository omission tests influence; it is not a repository-cluster bootstrap.
- Harness, retry policy and upstream outcome validity are not inferred from model labels.
- Combined-language ranking is not evaluated; run this separately for each language board.

JSON includes missing-success reasons, top influences, unavailable scenarios, and pairwise matched-task means. Rank ranges are sensitivity extrema, not 95% intervals.
