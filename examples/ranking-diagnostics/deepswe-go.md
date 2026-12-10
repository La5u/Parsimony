# Same-task net ratio diagnostics

Panel: `deepswe-v1.1-go-v0.8-pooled-archived-80-20` · `same-task-net-diagnostics-v1`

These diagnostics do not change the website ranking. Lower footprint is not better coding quality.

## Coverage and influence

| Configuration | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range |
|---|---:|---:|---:|---:|---:|---:|
| Claude Fable 5 (xhigh) | 0.823 | 31 | 97/97 | 0.070 | 1–2 | 1–2 |
| Kimi K2.6 · DeepSWE 1.0 | 0.843 | 22 | 39/39 | 0.096 | 1–4 | 1–4 |
| GLM-5.1 · DeepSWE 1.0 | 0.854 | 15 | 23/23 | 0.142 | 2–3 | 2–3 |
| Claude Opus 4.8 (max) | 0.860 | 29 | 84/84 | 0.075 | 3–5 | 3–5 |
| Claude Sonnet 5 (max) | 0.868 | 27 | 67/67 | 0.079 | 4–7 | 4–7 |
| MiMo V2.5 Pro · DeepSWE 1.0 | 0.871 | 16 | 23/23 | 0.132 | 2–10 | 2–10 |
| Kimi K2.7 Code | 0.877 | 24 | 58/58 | 0.092 | 4–10 | 3–10 |
| Gemini 3.5 Flash (high) | 0.880 | 24 | 54/54 | 0.096 | 6–9 | 6–9 |
| Claude Sonnet 4.6 (high) | 0.883 | 21 | 36/36 | 0.101 | 4–11 | 4–11 |
| GLM-5.2 (max) | 0.889 | 28 | 67/67 | 0.078 | 6–11 | 6–10 |
| Kimi K3 (max) | 0.891 | 32 | 107/107 | 0.069 | 5–11 | 6–11 |
| Claude Opus 4.6 (max) · DeepSWE 1.0 | 0.912 | 15 | 27/27 | 0.140 | 11–13 | 11–13 |
| Gemini 3.6 Flash (high) | 0.914 | 30 | 80/80 | 0.077 | 11–14 | 11–14 |
| Qwen3.8 Max (xhigh) | 0.921 | 28 | 84/84 | 0.076 | 11–14 | 11–14 |
| DeepSeek V4 Flash (max) | 0.977 | 29 | 84/84 | 0.075 | 13–15 | 13–15 |
| GLM-5.3 (max) | 1.002 | 32 | 104/104 | 0.069 | 14–17 | 14–17 |
| GLM-5.3 Flash (max) | 1.004 | 31 | 94/94 | 0.070 | 14–19 | 14–19 |
| Gemini 3.7 Flash (medium) | 1.012 | 29 | 102/102 | 0.074 | 14–20 | 14–20 |
| MiniMax M3 · DeepSWE 1.0 | 1.018 | 17 | 24/24 | 0.124 | 14–21 | 14–21 |
| Claude Opus 4.7 (max) · DeepSWE 1.0 | 1.020 | 31 | 77/78 | 0.071 | 17–22 | 17–22 |
| Grok 4.5 (high) | 1.021 | 25 | 77/77 | 0.083 | 17–22 | 17–22 |
| Grok 4.6 (medium) | 1.028 | 30 | 100/100 | 0.072 | 17–22 | 17–22 |
| Claude Opus 5 (max) | 1.044 | 32 | 108/108 | 0.069 | 20–23 | 20–23 |
| DeepSeek V4 Pro (max) | 1.083 | 32 | 91/91 | 0.069 | 22–25 | 22–25 |
| GPT-5.5 (xhigh) | 1.089 | 32 | 102/102 | 0.070 | 23–25 | 22–25 |
| GPT-5.6 Sol (max) | 1.108 | 30 | 107/107 | 0.074 | 23–27 | 23–27 |
| GPT-5.6 Terra (max) | 1.111 | 32 | 105/105 | 0.071 | 24–27 | 24–27 |
| GPT-5.6 Luna (max) | 1.133 | 33 | 107/107 | 0.067 | 26–28 | 26–28 |
| GPT-5.4 (xhigh) | 1.147 | 28 | 86/86 | 0.079 | 27–29 | 26–29 |
| GPT-5.4 mini (xhigh) · DeepSWE 1.0 | 1.171 | 21 | 48/48 | 0.113 | 28–30 | 28–30 |
| Muse Spark 1.2 (xhigh) | 1.239 | 29 | 85/85 | 0.076 | 29–31 | 29–31 |
| Muse Spark 1.1 (xhigh) | 1.285 | 28 | 81/81 | 0.081 | 30–32 | 30–32 |
| Claude Haiku 4.5 · DeepSWE 1.0 | — | 0 | 0/0 | — | — | — |
| Gemini 3 Flash Preview · DeepSWE 1.0 | 0.630 | 7 | 10/10 | 0.290 | — | — |
| Grok Build 0.1 · DeepSWE 1.0 | 0.818 | 13 | 19/19 | 0.183 | — | — |
| MiniMax M2.7 · DeepSWE 1.0 | — | 0 | 0/0 | — | — | — |
| Qwen3.6 Plus · DeepSWE 1.0 | 1.109 | 7 | 8/8 | 0.259 | — | — |
| Gemini 3.1 Pro Preview (high) | 0.704 | 11 | 20/20 | 0.175 | — | — |

Largest task share is the largest absolute per-task peer footprint divided by the total peer footprint; cancellation can make it exceed 1. Unavailable perturbations are counted separately in JSON, not included in rank ranges.

## Interpretation

- Descriptive sensitivity, not confidence intervals or a replacement ranking.
- Successful measured repairs only; missing footprints are not imputed.
- Each task/repository deletion preserves peer eligibility rules; peer deletion recomputes them.
- Peer rank changes exclude the mechanical effect of removing a competing candidate.
- Pairwise comparisons use all shared solved measured base tasks, without the three-peer gate.
- Repository omission tests influence; it is not a repository-cluster bootstrap.
- Harness, retry policy and upstream outcome validity are not inferred from model labels.
- Combined-language ranking is not evaluated; run this separately for each language board.

JSON includes missing-success reasons, top task/repository/peer influences, unavailable scenarios, and pairwise matched-task means. Rank ranges are sensitivity extrema, not 95% intervals.
