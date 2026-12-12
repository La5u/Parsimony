# Same-task net ratio diagnostics

Panel: `swe-bench-multilingual-typescript-17` · `same-task-net-diagnostics-v2`

Ratios compare net units against the human fix on the same solved tasks. Ranking requires at least 8 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Claude Opus 4.5 · mini-SWE-agent 2.0 | 1 | 0.527 | 8 | 8/9 | 0.500 | 1–2 | — | 3/3 |
| GLM-5 · mini-SWE-agent 2.0 | 2 | 0.758 | 9 | 9/10 | 0.503 | 1–2 | — | 3/3 |
| Claude Opus 4.6 · mini-SWE-agent 2.0 | 3 | 1.142 | 9 | 9/10 | 0.463 | 2–4 | — | 3/3 |
| GLM-5.3 (max) · Rusta 1.0.0 | 4 | 1.228 | 9 | 9/10 | 0.402 | 1–4 | — | 3/3 |
| DeepSeek V4.1 Flash (max) · Rusta 1.0.0 | 5 | 1.463 | 11 | 11/12 | 0.301 | 3–6 | 1–1 | 2/3 |
| Claude Sonnet 4.5 · mini-SWE-agent 2.0 | 6 | 1.608 | 8 | 8/9 | 0.500 | 5–6 | — | 3/3 |
| DeepSeek V3.2 · mini-SWE-agent 2.0 | 7 | 2.130 | 8 | 8/8 | 0.543 | 5–8 | — | 3/3 |
| Kimi K2.8 Preview (max) · Rusta 1.0.0 | 8 | 2.228 | 9 | 9/10 | 0.402 | 5–8 | — | 3/3 |
| GPT-5.2 Codex · mini-SWE-agent 2.0 | 9 | 2.655 | 8 | 8/9 | 0.425 | 6–9 | — | 3/3 |
| MiniMax M2.5 · mini-SWE-agent 2.0 | 10 | 3.440 | 8 | 8/9 | 0.720 | 5–10 | — | 3/3 |
| Claude Haiku 4.5 · mini-SWE-agent 2.0 | — | 2.703 | 6 | 6/7 | 0.500 | — | — | 3/3 |
| Gemini 3 Flash · mini-SWE-agent 2.0 | — | 1.378 | 7 | 7/8 | 0.500 | — | — | 3/3 |
| Gemini 3 Pro · mini-SWE-agent 2.0 | — | 1.689 | 7 | 7/8 | 0.500 | — | — | 3/3 |
| GPT-5.2 (high) · mini-SWE-agent 2.0 | — | 0.868 | 7 | 7/8 | 0.325 | — | — | 3/3 |
| GPT-5 mini · mini-SWE-agent 2.0 | — | 1.176 | 4 | 4/5 | 0.725 | — | — | 3/3 |
| Kimi K2.5 · mini-SWE-agent 2.0 | — | 2.242 | 5 | 5/6 | 0.597 | — | — | 3/3 |
| Gemini 3.5 Flash · mini-SWE-agent 2.4.6 | — | 1.708 | 3 | 3/4 | 0.542 | — | — | 3/3 |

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
