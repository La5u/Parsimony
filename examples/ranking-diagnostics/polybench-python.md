# Same-task net ratio diagnostics

Panel: `swe-polybench-verified-python-v1` · `same-task-net-diagnostics-v2`

Ratios compare net units against the peer mean on the same solved tasks. Ranking requires at least 15 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GPT-5.6 Sol · Slingshot 3.4.0 | 1 | 0.658 | 50 | 64/64 | 0.300 | 1–1 | 1–3 | 0/5 |
| Claude Opus 5.5 (high) · AiWork.Code | 2 | 1.054 | 50 | 80/80 | 0.339 | 2–4 | 1–3 | 0/5 |
| Claude Opus 4.8 · HMigBot | 3 | 1.064 | 50 | 69/70 | 0.290 | 2–3 | 2–4 | 0/5 |
| Claude Opus 5.5 (high) · Jitto Build (Claude Code) | 4 | 1.276 | 50 | 97/97 | 0.284 | 3–4 | 2–4 | 0/5 |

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
