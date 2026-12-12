# Same-task net ratio diagnostics

Panel: `swe-bench-multilingual-php-17` · `same-task-net-diagnostics-v2`

Ratios compare net units against the human fix on the same solved tasks. Ranking requires at least 15 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GPT-5 mini · mini-SWE-agent 2.0 | 1 | 1.135 | 21 | 21/21 | 0.235 | 1–5 | 1–6 | 1/4 |
| MiniMax M2.5 · mini-SWE-agent 2.0 | 2 | 1.505 | 27 | 27/27 | 0.767 | 2–5 | 4–4 | 1/4 |
| GLM-5.3 (max) · Rusta 1.0.0 | 3 | 1.525 | 36 | 36/36 | 0.404 | 2–6 | 1–7 | 0/4 |
| Kimi K2.8 Preview (max) · Rusta 1.0.0 | 4 | 1.576 | 30 | 30/30 | 0.591 | 2–8 | 2–11 | 0/4 |
| Kimi K2.5 · mini-SWE-agent 2.0 | 5 | 1.620 | 29 | 29/30 | 0.680 | 1–9 | 2–9 | 0/4 |
| Claude Opus 4.5 · mini-SWE-agent 2.0 | 6 | 1.810 | 31 | 31/31 | 0.512 | 3–12 | 3–8 | 0/4 |
| Gemini 3 Flash · mini-SWE-agent 2.0 | 7 | 1.862 | 30 | 30/30 | 0.692 | 4–13 | 1–11 | 0/4 |
| Gemini 3.5 Flash · mini-SWE-agent 2.4.6 | 8 | 1.951 | 33 | 33/33 | 0.530 | 4–12 | 7–10 | 0/4 |
| Claude Sonnet 4.5 · mini-SWE-agent 2.0 | 9 | 1.966 | 32 | 32/32 | 0.515 | 5–12 | 5–12 | 0/4 |
| GLM-5 · mini-SWE-agent 2.0 | 10 | 1.983 | 33 | 33/34 | 0.444 | 6–12 | 3–12 | 0/4 |
| Claude Opus 4.6 · mini-SWE-agent 2.0 | 11 | 2.028 | 33 | 33/33 | 0.561 | 6–13 | 5–13 | 0/4 |
| DeepSeek V4.1 Flash (max) · Rusta 1.0.0 | 12 | 2.051 | 35 | 35/35 | 0.323 | 1–14 | 3–15 | 0/4 |
| Gemini 3 Pro · mini-SWE-agent 2.0 | 13 | 2.404 | 28 | 28/28 | 0.808 | 8–16 | 5–15 | 1/4 |
| Claude Haiku 4.5 · mini-SWE-agent 2.0 | 14 | 2.539 | 32 | 32/32 | 0.517 | 4–16 | 13–14 | 0/4 |
| DeepSeek V3.2 · mini-SWE-agent 2.0 | 15 | 2.575 | 30 | 30/30 | 0.650 | 13–16 | 11–15 | 1/4 |
| GPT-5.2 Codex · mini-SWE-agent 2.0 | 16 | 2.734 | 31 | 31/31 | 0.511 | 13–16 | 4–16 | 0/4 |
| GPT-5.2 (high) · mini-SWE-agent 2.0 | 17 | 4.432 | 30 | 30/30 | 0.710 | 17–17 | 13–17 | 0/4 |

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
