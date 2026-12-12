# Same-task net ratio diagnostics

Panel: `deepswe-v1.1-python-26-pooled-80-20-v0.5` · `same-task-net-diagnostics-v2`

Ratios compare net units against the human fix on the same solved tasks. Ranking requires at least 15 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5 (xhigh) | 1 | 0.858 | 28 | 97/101 | 0.049 | 1–2 | 1–2 | 0/27 |
| Claude Sonnet 5 (max) | 2 | 0.868 | 25 | 78/81 | 0.054 | 1–4 | 1–4 | 0/27 |
| Kimi K2.7 Code | 3 | 0.878 | 20 | 32/33 | 0.064 | 2–5 | 2–6 | 0/27 |
| Claude Sonnet 4.6 (high) | 4 | 0.882 | 19 | 36/40 | 0.068 | 1–5 | 1–8 | 0/27 |
| Claude Opus 4.8 (max) | 5 | 0.892 | 29 | 83/86 | 0.046 | 3–7 | 3–7 | 0/27 |
| Kimi K3 (max) | 6 | 0.900 | 30 | 89/92 | 0.045 | 4–7 | 4–7 | 0/27 |
| Claude Opus 4.6 (max) · DeepSWE 1.0 | 7 | 0.910 | 18 | 35/37 | 0.072 | 3–8 | 3–8 | 0/27 |
| Gemini 3.6 Flash (high) | 8 | 0.930 | 22 | 53/57 | 0.060 | 7–11 | 7–11 | 0/27 |
| DeepSeek V4 Flash (max) | 9 | 0.934 | 27 | 63/66 | 0.049 | 7–11 | 6–11 | 0/27 |
| Gemini 3.5 Flash (high) | 10 | 0.942 | 17 | 38/40 | 0.082 | 8–12 | 5–12 | 0/27 |
| GLM-5.2 (max) | 11 | 0.948 | 24 | 53/57 | 0.055 | 9–12 | 9–12 | 0/27 |
| Qwen3.8 Max (xhigh) | 12 | 0.951 | 27 | 74/75 | 0.050 | 9–12 | 9–12 | 0/27 |
| Grok 4.6 (medium) | 13 | 1.032 | 28 | 89/92 | 0.050 | 13–14 | 13–14 | 0/27 |
| Grok 4.5 (high) | 14 | 1.037 | 28 | 79/80 | 0.049 | 13–16 | 13–16 | 0/27 |
| Gemini 3.7 Flash (medium) | 15 | 1.059 | 27 | 80/82 | 0.050 | 13–18 | 13–18 | 0/27 |
| Claude Opus 4.7 (max) · DeepSWE 1.0 | 16 | 1.069 | 27 | 63/68 | 0.051 | 13–19 | 13–19 | 0/27 |
| GPT-5.6 Sol (max) | 17 | 1.081 | 29 | 98/101 | 0.046 | 15–19 | 15–19 | 0/27 |
| GLM-5.3 Flash (max) | 18 | 1.084 | 29 | 93/95 | 0.047 | 16–20 | 16–20 | 0/27 |
| GPT-5.4 (xhigh) | 19 | 1.100 | 25 | 59/63 | 0.056 | 17–21 | 16–21 | 0/27 |
| GLM-5.3 (max) | 20 | 1.113 | 29 | 87/90 | 0.047 | 19–23 | 19–23 | 0/27 |
| GPT-5.6 Terra (max) | 21 | 1.114 | 29 | 90/93 | 0.046 | 17–21 | 17–22 | 0/27 |
| GPT-5.5 (xhigh) | 22 | 1.128 | 28 | 87/91 | 0.048 | 20–23 | 20–22 | 0/27 |
| DeepSeek V4 Pro (max) | 23 | 1.142 | 29 | 77/81 | 0.046 | 22–23 | 21–23 | 0/27 |
| Claude Opus 5 (max) | 24 | 1.192 | 28 | 97/101 | 0.049 | 24–25 | 24–25 | 0/27 |
| GPT-5.6 Luna (max) | 25 | 1.203 | 30 | 85/89 | 0.044 | 24–25 | 24–25 | 0/27 |
| Muse Spark 1.2 (xhigh) | 26 | 1.384 | 27 | 66/69 | 0.050 | 26–26 | 26–26 | 0/27 |
| Muse Spark 1.1 (xhigh) | 27 | 1.416 | 24 | 68/72 | 0.055 | 27–27 | 27–27 | 0/27 |
| Claude Haiku 4.5 · DeepSWE 1.0 | — | — | 0 | 0/0 | — | — | — | 27/27 |
| Gemini 3 Flash Preview · DeepSWE 1.0 | — | 0.697 | 2 | 2/4 | 0.518 | — | — | 27/27 |
| GLM-5.1 · DeepSWE 1.0 | — | 1.166 | 8 | 11/13 | 0.170 | — | — | 27/27 |
| GPT-5.4 mini (xhigh) · DeepSWE 1.0 | — | 1.112 | 14 | 27/29 | 0.101 | — | — | 27/27 |
| Grok Build 0.1 · DeepSWE 1.0 | — | 1.003 | 8 | 15/15 | 0.181 | — | — | 27/27 |
| Kimi K2.6 · DeepSWE 1.0 | — | 0.960 | 14 | 23/25 | 0.108 | — | — | 27/27 |
| MiMo V2.5 Pro · DeepSWE 1.0 | — | 0.888 | 12 | 20/21 | 0.120 | — | — | 27/27 |
| MiniMax M2.7 · DeepSWE 1.0 | — | — | 0 | 0/0 | — | — | — | 27/27 |
| MiniMax M3 · DeepSWE 1.0 | — | 0.996 | 12 | 22/24 | 0.101 | — | — | 27/27 |
| Qwen3.6 Plus · DeepSWE 1.0 | — | 1.334 | 1 | 1/1 | 1.000 | — | — | 27/27 |
| Gemini 3.1 Pro Preview (high) | — | 0.804 | 8 | 11/11 | 0.157 | — | — | 27/27 |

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
