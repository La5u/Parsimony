# Same-task net ratio diagnostics

Panel: `live-multilang-typescript-v1` · `same-task-net-diagnostics-v2`

Ratios compare net units against the peer mean on the same solved tasks. Ranking requires at least 15 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Claude Sonnet 4.5 · Slingshot 2.6.0 | 1 | 0.701 | 23 | 27/28 | 0.253 | 1–2 | 1–2 | 0/49 |
| GPT-5.6 Sol · Slingshot 3.4.0 | 2 | 0.784 | 34 | 66/70 | 0.173 | 1–3 | 1–3 | 0/49 |
| Claude Opus 4.6 · AMI Agent 0.7.0 | 3 | 0.801 | 33 | 56/62 | 0.204 | 2–3 | 2–3 | 0/49 |
| GPT-5.5 · Slingshot 3.0.0 | 4 | 1.260 | 33 | 51/52 | 0.194 | 4–5 | 4–5 | 0/49 |
| GPT-5.5 · Slingshot 2.6.0 | 5 | 1.454 | 34 | 45/46 | 0.154 | 4–5 | 4–5 | 0/49 |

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
