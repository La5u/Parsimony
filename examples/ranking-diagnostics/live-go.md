# Same-task net ratio diagnostics

Panel: `live-multilang-go-v1` · `same-task-net-diagnostics-v2`

Ratios compare net units against the peer mean on the same solved tasks. Ranking requires at least 15 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Astra (high) · HarnessOpt-Codex | 1 | 0.731 | 32 | 41/42 | 0.259 | 1–1 | 1–1 | 0/83 |
| Claude Opus 4.6 · AMI Agent 0.7.0 | 2 | 0.874 | 75 | 97/103 | 0.193 | 2–3 | 2–3 | 0/83 |
| Claude Haiku 4.5 · AMI Agent 0.7.0 | 3 | 0.886 | 70 | 82/90 | 0.228 | 2–4 | 2–4 | 0/83 |
| Gemini 3.6 Flash · AMI Agent 0.7.0 | 4 | 0.923 | 64 | 72/78 | 0.218 | 2–4 | 2–4 | 0/83 |
| Gemini 3.1 Pro Preview · AMI Agent 0.7.0 | 5 | 1.052 | 61 | 64/72 | 0.089 | 5–5 | 5–5 | 0/83 |
| Claude Sonnet 4.6 · AMI Agent 0.7.0 | 6 | 1.226 | 70 | 91/99 | 0.173 | 6–6 | 6–6 | 0/83 |
| Qwen3.8-27B · AMI Agent 0.7.2 | 7 | 1.412 | 32 | 39/41 | 0.206 | 7–7 | 7–7 | 0/83 |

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
