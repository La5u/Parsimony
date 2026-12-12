# Same-task net ratio diagnostics

Panel: `swe-bench-multilingual-javascript-17` · `same-task-net-diagnostics-v2`

Ratios compare net units against the human fix on the same solved tasks. Ranking requires at least 14 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Claude Opus 4.6 · mini-SWE-agent 2.0 | 1 | 0.865 | 26 | 26/26 | 0.247 | 1–1 | 1–1 | 1/4 |
| Kimi K2.8 Preview (max) · Rusta 1.0.0 | 2 | 0.928 | 25 | 25/25 | 0.258 | 2–5 | 2–2 | 1/4 |
| DeepSeek V4.1 Flash (max) · Rusta 1.0.0 | 3 | 1.077 | 25 | 25/25 | 0.258 | 2–10 | 3–4 | 1/4 |
| Claude Haiku 4.5 · mini-SWE-agent 2.0 | 4 | 1.183 | 19 | 19/19 | 0.207 | 2–6 | 3–6 | 1/4 |
| MiniMax M2.5 · mini-SWE-agent 2.0 | 5 | 1.191 | 19 | 19/19 | 0.221 | 3–6 | 5–6 | 1/4 |
| Claude Sonnet 4.5 · mini-SWE-agent 2.0 | 6 | 1.215 | 19 | 19/19 | 0.220 | 3–9 | 5–7 | 1/4 |
| Claude Opus 4.5 · mini-SWE-agent 2.0 | 7 | 1.298 | 24 | 24/24 | 0.162 | 4–10 | 7–8 | 1/4 |
| Gemini 3 Flash · mini-SWE-agent 2.0 | 8 | 1.316 | 20 | 20/20 | 0.190 | 4–9 | 4–9 | 1/4 |
| Gemini 3 Pro · mini-SWE-agent 2.0 | 9 | 1.386 | 23 | 23/23 | 0.162 | 6–10 | 7–9 | 1/4 |
| GLM-5.3 (max) · Rusta 1.0.0 | 10 | 1.435 | 22 | 22/22 | 0.190 | 8–10 | 10–10 | 1/4 |
| Gemini 3.5 Flash · mini-SWE-agent 2.4.6 | 11 | 1.539 | 21 | 21/21 | 0.280 | 11–12 | 11–11 | 1/4 |
| GLM-5 · mini-SWE-agent 2.0 | 12 | 1.733 | 18 | 18/18 | 0.261 | 11–13 | 12–12 | 1/4 |
| GPT-5.2 Codex · mini-SWE-agent 2.0 | 13 | 2.003 | 21 | 21/21 | 0.322 | 13–15 | 13–14 | 1/4 |
| GPT-5.2 (high) · mini-SWE-agent 2.0 | 14 | 2.062 | 22 | 22/22 | 0.323 | 13–15 | 13–15 | 1/4 |
| Kimi K2.5 · mini-SWE-agent 2.0 | 15 | 2.094 | 19 | 19/20 | 0.247 | 12–16 | 14–16 | 1/4 |
| DeepSeek V3.2 · mini-SWE-agent 2.0 | 16 | 4.594 | 17 | 17/17 | 0.304 | 15–16 | 15–16 | 1/4 |
| GPT-5 mini · mini-SWE-agent 2.0 | — | 1.748 | 10 | 10/10 | 0.408 | — | — | 4/4 |

Largest task share divides the largest absolute per-task comparison footprint by the total comparison footprint. Cancellation can make it exceed 1. Rank ranges exclude unranked scenarios.

## Interpretation

- Descriptive sensitivity, not confidence intervals or a replacement ranking.
- Successful measured repairs only; missing footprints are not imputed.
- Omissions keep the original board metric and minimum task count.
- Human fixes are independent of competitors, so peer omission is inapplicable.
- Pairwise comparisons use all shared solved measured base tasks, without the three-peer gate.
- Repository omission tests influence; it is not a repository-cluster bootstrap.
- Harness, retry policy and upstream outcome validity are not inferred from model labels.
- Combined-language ranking is not evaluated; run this separately for each language board.

JSON includes missing-success reasons, top influences, unavailable scenarios, and pairwise matched-task means. Rank ranges are sensitivity extrema, not 95% intervals.
