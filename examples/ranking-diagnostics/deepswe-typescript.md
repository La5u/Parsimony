# Same-task net ratio diagnostics

Panel: `deepswe-v1.1-typescript-38-pooled-80-20-v0.11` · `same-task-net-diagnostics-v2`

Ratios compare net units against the human fix on the same solved tasks. Ranking requires at least 15 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MiMo V2.5 Pro · DeepSWE 1.0 | 1 | 0.721 | 15 | 32/36 | 0.125 | 1–1 | 1–1 | 14/26 |
| Gemini 3.5 Flash (high) | 2 | 0.801 | 20 | 47/51 | 0.084 | 1–4 | 1–4 | 0/26 |
| Kimi K2.7 Code | 3 | 0.816 | 19 | 38/39 | 0.096 | 2–4 | 2–3 | 0/26 |
| Claude Opus 4.8 (max) | 4 | 0.825 | 22 | 61/64 | 0.078 | 2–5 | 2–5 | 0/26 |
| Claude Fable 5 (xhigh) | 5 | 0.836 | 29 | 83/89 | 0.060 | 4–5 | 4–5 | 0/26 |
| Claude Sonnet 4.6 (high) | 6 | 0.868 | 16 | 40/44 | 0.111 | 4–7 | 5–7 | 1/26 |
| Claude Opus 4.6 (max) · DeepSWE 1.0 | 7 | 0.906 | 16 | 40/44 | 0.115 | 6–8 | 6–7 | 0/26 |
| GLM-5.2 (max) | 8 | 0.911 | 27 | 58/61 | 0.063 | 6–8 | 6–8 | 0/26 |
| Claude Sonnet 5 (max) | 9 | 0.941 | 25 | 62/69 | 0.068 | 8–10 | 8–14 | 0/26 |
| Kimi K3 (max) | 10 | 0.961 | 27 | 77/84 | 0.065 | 9–12 | 9–12 | 0/26 |
| Qwen3.8 Max (xhigh) | 11 | 0.979 | 27 | 68/75 | 0.063 | 10–13 | 10–13 | 0/26 |
| Grok 4.6 (medium) | 12 | 0.980 | 24 | 73/81 | 0.071 | 10–14 | 10–14 | 0/26 |
| DeepSeek V4 Flash (max) | 13 | 0.983 | 24 | 66/73 | 0.071 | 8–14 | 8–14 | 0/26 |
| Grok 4.5 (high) | 14 | 0.992 | 25 | 61/68 | 0.070 | 10–15 | 10–20 | 0/26 |
| Gemini 3.6 Flash (high) | 15 | 1.005 | 23 | 55/57 | 0.075 | 10–18 | 12–18 | 0/26 |
| GLM-5.3 (max) | 16 | 1.014 | 26 | 80/85 | 0.065 | 14–18 | 14–22 | 0/26 |
| GLM-5.3 Flash (max) | 17 | 1.022 | 26 | 68/72 | 0.067 | 14–20 | 15–20 | 0/26 |
| MiniMax M3 · DeepSWE 1.0 | 18 | 1.035 | 18 | 28/32 | 0.102 | 14–21 | 14–22 | 0/26 |
| Claude Opus 5 (max) | 19 | 1.043 | 28 | 82/88 | 0.060 | 17–22 | 17–22 | 0/26 |
| GPT-5.6 Sol (max) | 20 | 1.049 | 29 | 88/92 | 0.058 | 16–23 | 16–23 | 0/26 |
| Claude Opus 4.7 (max) · DeepSWE 1.0 | 21 | 1.054 | 27 | 70/73 | 0.065 | 18–23 | 19–23 | 0/26 |
| GPT-5.6 Terra (max) | 22 | 1.059 | 29 | 84/91 | 0.059 | 17–24 | 15–24 | 0/26 |
| DeepSeek V4 Pro (max) | 23 | 1.060 | 27 | 81/86 | 0.064 | 18–24 | 11–24 | 0/26 |
| Gemini 3.7 Flash (medium) | 24 | 1.065 | 26 | 82/86 | 0.065 | 20–24 | 15–24 | 0/26 |
| GPT-5.6 Luna (max) | 25 | 1.114 | 27 | 77/81 | 0.065 | 24–26 | 24–26 | 0/26 |
| GPT-5.5 (xhigh) | 26 | 1.137 | 28 | 82/87 | 0.061 | 25–26 | 25–26 | 0/26 |
| GPT-5.4 (xhigh) | 27 | 1.192 | 25 | 66/70 | 0.067 | 26–27 | 26–27 | 0/26 |
| Muse Spark 1.2 (xhigh) | 28 | 1.233 | 24 | 67/71 | 0.072 | 27–28 | 26–28 | 0/26 |
| Muse Spark 1.1 (xhigh) | 29 | 1.382 | 25 | 63/68 | 0.069 | 28–29 | 27–29 | 0/26 |
| Claude Haiku 4.5 · DeepSWE 1.0 | — | — | 0 | 0/0 | — | — | — | 26/26 |
| Gemini 3 Flash Preview · DeepSWE 1.0 | — | 0.754 | 4 | 5/5 | 0.510 | — | — | 26/26 |
| GLM-5.1 · DeepSWE 1.0 | — | 0.802 | 13 | 30/32 | 0.136 | — | — | 26/26 |
| GPT-5.4 mini (xhigh) · DeepSWE 1.0 | — | 0.896 | 9 | 14/17 | 0.171 | — | — | 26/26 |
| Grok Build 0.1 · DeepSWE 1.0 | — | 0.973 | 6 | 14/16 | 0.283 | — | — | 26/26 |
| Kimi K2.6 · DeepSWE 1.0 | — | 0.763 | 12 | 28/28 | 0.138 | — | — | 26/26 |
| MiniMax M2.7 · DeepSWE 1.0 | — | — | 0 | 0/0 | — | — | — | 26/26 |
| Qwen3.6 Plus · DeepSWE 1.0 | — | 1.226 | 2 | 2/2 | 0.924 | — | — | 26/26 |
| Gemini 3.1 Pro Preview (high) | — | 0.635 | 8 | 16/17 | 0.191 | — | — | 26/26 |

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
