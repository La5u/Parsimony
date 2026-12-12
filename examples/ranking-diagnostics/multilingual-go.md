# Same-task net ratio diagnostics

Panel: `swe-bench-multilingual-go-17` · `same-task-net-diagnostics-v2`

Ratios compare net units against the human fix on the same solved tasks. Ranking requires at least 15 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MiniMax M2.5 · mini-SWE-agent 2.0 | 1 | 1.093 | 24 | 24/25 | 0.317 | 1–3 | 1–3 | 0/5 |
| Kimi K2.8 Preview (max) · Rusta 1.0.0 | 2 | 1.168 | 25 | 25/25 | 0.230 | 1–3 | 2–4 | 0/5 |
| Claude Haiku 4.5 · mini-SWE-agent 2.0 | 3 | 1.370 | 20 | 20/20 | 0.317 | 2–12 | 2–5 | 1/5 |
| Claude Opus 4.5 · mini-SWE-agent 2.0 | 4 | 1.394 | 23 | 23/24 | 0.402 | 3–6 | 4–6 | 0/5 |
| GLM-5 · mini-SWE-agent 2.0 | 5 | 1.421 | 23 | 23/24 | 0.212 | 3–8 | 3–8 | 0/5 |
| Claude Opus 4.6 · mini-SWE-agent 2.0 | 6 | 1.457 | 23 | 23/23 | 0.411 | 1–8 | 1–8 | 0/5 |
| Gemini 3 Pro · mini-SWE-agent 2.0 | 7 | 1.505 | 22 | 22/22 | 0.310 | 4–9 | 5–10 | 0/5 |
| GLM-5.3 (max) · Rusta 1.0.0 | 8 | 1.564 | 26 | 27/27 | 0.318 | 3–10 | 6–10 | 0/5 |
| Gemini 3 Flash · mini-SWE-agent 2.0 | 9 | 1.637 | 26 | 26/26 | 0.354 | 3–11 | 1–11 | 0/5 |
| DeepSeek V4.1 Flash (max) · Rusta 1.0.0 | 10 | 1.662 | 27 | 27/27 | 0.395 | 3–12 | 3–12 | 0/5 |
| GPT-5.2 Codex · mini-SWE-agent 2.0 | 11 | 1.870 | 20 | 20/20 | 0.423 | 9–13 | 9–13 | 1/5 |
| GPT-5.2 (high) · mini-SWE-agent 2.0 | 12 | 1.921 | 22 | 22/22 | 0.342 | 11–14 | 11–15 | 0/5 |
| Kimi K2.5 · mini-SWE-agent 2.0 | 13 | 2.004 | 23 | 23/25 | 0.305 | 10–15 | 8–14 | 0/5 |
| Claude Sonnet 4.5 · mini-SWE-agent 2.0 | 14 | 2.085 | 22 | 22/23 | 0.634 | 4–16 | 4–14 | 1/5 |
| DeepSeek V3.2 · mini-SWE-agent 2.0 | 15 | 2.514 | 20 | 20/21 | 0.241 | 8–16 | 9–16 | 1/5 |
| Gemini 3.5 Flash · mini-SWE-agent 2.4.6 | 16 | 2.542 | 25 | 25/26 | 0.327 | 14–16 | 9–16 | 0/5 |
| GPT-5 mini · mini-SWE-agent 2.0 | — | 1.138 | 14 | 14/14 | 0.267 | — | — | 5/5 |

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
