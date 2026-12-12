# Same-task net ratio diagnostics

Panel: `live-lite-python-300-80-20-v0.5` · `same-task-net-diagnostics-v2`

Ratios compare net units against the peer mean on the same solved tasks. Ranking requires at least 15 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Claude Opus 4.8 · AiWork.Code | — | — | 0 | 102/102 | — | — | — | 63/63 |
| GPT-5.5 · agav 0.2.0-beta.2 | — | — | 0 | 185/186 | — | — | — | 63/63 |
| GPT-5.6 Sol · Slingshot 3.4.0 | — | — | 0 | 205/211 | — | — | — | 63/63 |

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
