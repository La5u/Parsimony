# Same-task net ratio diagnostics

Panel: `sweeper-php-v1` · `same-task-net-diagnostics-v2`

Ratios compare net units against the peer mean on the same solved tasks. Ranking requires at least 15 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.8 Max (none) · Codex | 1 | 0.133 | 38 | 38/40 | 0.101 | 1–1 | 1–1 | 0/98 |
| GLM-5.3 Flash (max) · Codex | 2 | 0.297 | 51 | 53/55 | 0.044 | 2–2 | 2–2 | 0/98 |
| DeepSeek V4.1 Flash (xhigh) · DeepSeek harness | 3 | 0.573 | 64 | 67/68 | 0.061 | 3–4 | 3–4 | 0/98 |
| Kimi K3 (high) · Kimi Code | 4 | 0.592 | 62 | 65/66 | 0.054 | 3–5 | 3–5 | 0/98 |
| GPT-5.6 Terra (xhigh) · Codex | 5 | 0.604 | 45 | 45/46 | 0.072 | 3–5 | 3–5 | 0/98 |
| GPT-5.6 Luna (xhigh) · Codex | 6 | 0.739 | 54 | 55/57 | 0.061 | 6–6 | 6–6 | 0/98 |
| Muse Spark 1.3 (xhigh) · Muse Code | 7 | 0.796 | 61 | 62/65 | 0.068 | 7–8 | 7–8 | 0/98 |
| Claude Opus 5 (xhigh) · Claude Code | 8 | 0.829 | 67 | 70/71 | 0.063 | 7–8 | 7–8 | 0/98 |
| GLM-5.3 (max) · Codex | 9 | 0.950 | 55 | 55/56 | 0.056 | 9–10 | 9–10 | 0/98 |
| GPT-6 Astra (xhigh) · Codex | 10 | 0.989 | 72 | 75/78 | 0.056 | 9–12 | 9–12 | 0/98 |
| DeepSeek V4 Pro (xhigh) · DeepSeek harness | 11 | 1.010 | 63 | 64/66 | 0.054 | 10–12 | 10–12 | 0/98 |
| GPT-5.6 Sol (xhigh) · Codex | 12 | 1.050 | 60 | 60/63 | 0.060 | 10–12 | 10–12 | 0/98 |
| Claude Fable 5.1 (xhigh) · Claude Code | 13 | 1.198 | 67 | 70/73 | 0.050 | 13–13 | 13–13 | 0/98 |
| Qwen3.8 Flash (xhigh) · Codex | 14 | 2.167 | 70 | 73/76 | 0.066 | 14–14 | 14–14 | 0/98 |
| Grok 4.6 (xhigh-fast) · Cursor | 15 | 2.675 | 64 | 71/78 | 0.055 | 15–15 | 15–15 | 0/98 |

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
