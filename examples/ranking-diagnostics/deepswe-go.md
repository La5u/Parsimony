# Same-task net ratio diagnostics

Panel: `deepswe-v1.1-go-v0.8-pooled-archived-80-20` · `same-task-net-diagnostics-v2`

Ratios compare net units against the human fix on the same solved tasks. Ranking requires at least 15 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5 (xhigh) | 1 | 0.815 | 31 | 97/97 | 0.066 | 1–2 | 1–2 | 0/29 |
| GLM-5.1 · DeepSWE 1.0 | 2 | 0.821 | 15 | 23/23 | 0.122 | 1–3 | 1–3 | 14/29 |
| Kimi K2.6 · DeepSWE 1.0 | 3 | 0.836 | 22 | 39/39 | 0.085 | 2–4 | 2–4 | 0/29 |
| Claude Sonnet 5 (max) | 4 | 0.843 | 27 | 67/67 | 0.068 | 2–5 | 2–5 | 0/29 |
| Claude Opus 4.8 (max) | 5 | 0.857 | 29 | 84/84 | 0.071 | 3–6 | 3–7 | 0/29 |
| MiMo V2.5 Pro · DeepSWE 1.0 | 6 | 0.867 | 16 | 23/23 | 0.125 | 2–9 | 2–9 | 1/29 |
| GLM-5.2 (max) | 6 | 0.867 | 28 | 67/67 | 0.072 | 4–9 | 4–8 | 0/29 |
| Gemini 3.5 Flash (high) | 8 | 0.873 | 24 | 54/54 | 0.091 | 5–9 | 5–9 | 0/29 |
| Kimi K2.7 Code | 9 | 0.877 | 24 | 58/58 | 0.087 | 6–10 | 4–10 | 0/29 |
| Kimi K3 (max) | 10 | 0.885 | 32 | 107/107 | 0.065 | 5–10 | 7–10 | 0/29 |
| Gemini 3.6 Flash (high) | 11 | 0.908 | 30 | 80/80 | 0.072 | 10–13 | 10–13 | 0/29 |
| Claude Sonnet 4.6 (high) | 12 | 0.913 | 21 | 36/36 | 0.099 | 10–14 | 10–14 | 0/29 |
| Claude Opus 4.6 (max) · DeepSWE 1.0 | 13 | 0.926 | 15 | 27/27 | 0.134 | 12–14 | 12–14 | 13/29 |
| Qwen3.8 Max (xhigh) | 13 | 0.926 | 28 | 84/84 | 0.072 | 11–14 | 11–14 | 0/29 |
| DeepSeek V4 Flash (max) | 15 | 0.969 | 29 | 84/84 | 0.071 | 13–15 | 13–15 | 0/29 |
| GLM-5.3 (max) | 16 | 0.997 | 32 | 104/104 | 0.065 | 14–17 | 14–17 | 0/29 |
| GLM-5.3 Flash (max) | 17 | 1.010 | 31 | 94/94 | 0.067 | 15–21 | 15–21 | 0/29 |
| Grok 4.6 (medium) | 18 | 1.011 | 30 | 100/100 | 0.068 | 14–20 | 14–20 | 0/29 |
| Claude Opus 4.7 (max) · DeepSWE 1.0 | 19 | 1.014 | 31 | 77/78 | 0.067 | 16–21 | 15–21 | 0/29 |
| Grok 4.5 (high) | 19 | 1.014 | 25 | 77/77 | 0.079 | 15–21 | 15–21 | 0/29 |
| Gemini 3.7 Flash (medium) | 21 | 1.017 | 29 | 102/102 | 0.071 | 15–21 | 15–21 | 0/29 |
| Claude Opus 5 (max) | 22 | 1.036 | 32 | 108/108 | 0.066 | 19–23 | 19–23 | 0/29 |
| MiniMax M3 · DeepSWE 1.0 | 23 | 1.051 | 17 | 24/24 | 0.109 | 20–24 | 20–24 | 0/29 |
| DeepSeek V4 Pro (max) | 24 | 1.059 | 32 | 91/91 | 0.065 | 21–25 | 21–25 | 0/29 |
| GPT-5.5 (xhigh) | 25 | 1.068 | 32 | 102/102 | 0.065 | 22–25 | 21–25 | 0/29 |
| GPT-5.6 Sol (max) | 26 | 1.088 | 30 | 107/107 | 0.069 | 23–28 | 23–28 | 0/29 |
| GPT-5.6 Terra (max) | 27 | 1.090 | 32 | 105/105 | 0.067 | 24–28 | 24–28 | 0/29 |
| GPT-5.4 mini (xhigh) · DeepSWE 1.0 | 28 | 1.092 | 21 | 48/48 | 0.102 | 22–28 | 22–28 | 0/29 |
| GPT-5.6 Luna (max) | 29 | 1.114 | 33 | 107/107 | 0.063 | 27–30 | 27–30 | 0/29 |
| GPT-5.4 (xhigh) | 30 | 1.124 | 28 | 86/86 | 0.074 | 27–30 | 27–30 | 0/29 |
| Muse Spark 1.2 (xhigh) | 31 | 1.194 | 29 | 85/85 | 0.071 | 29–31 | 29–31 | 0/29 |
| Muse Spark 1.1 (xhigh) | 32 | 1.241 | 28 | 81/81 | 0.075 | 30–32 | 30–32 | 0/29 |
| Claude Haiku 4.5 · DeepSWE 1.0 | — | — | 0 | 0/0 | — | — | — | 29/29 |
| Gemini 3 Flash Preview · DeepSWE 1.0 | — | 0.649 | 7 | 10/10 | 0.268 | — | — | 29/29 |
| Grok Build 0.1 · DeepSWE 1.0 | — | 0.778 | 13 | 19/19 | 0.166 | — | — | 29/29 |
| MiniMax M2.7 · DeepSWE 1.0 | — | — | 0 | 0/0 | — | — | — | 29/29 |
| Qwen3.6 Plus · DeepSWE 1.0 | — | 1.268 | 7 | 8/8 | 0.264 | — | — | 29/29 |
| Gemini 3.1 Pro Preview (high) | — | 0.711 | 11 | 20/20 | 0.168 | — | — | 29/29 |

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
