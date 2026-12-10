# Same-task net ratio diagnostics

Panel: `deepswe-v1.1-python-26-pooled-80-20-v0.5` · `same-task-net-diagnostics-v1`

These diagnostics do not change the website ranking. Lower footprint is not better coding quality.

## Coverage and influence

| Configuration | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range |
|---|---:|---:|---:|---:|---:|---:|
| Claude Fable 5 (xhigh) | 0.800 | 28 | 97/101 | 0.063 | 1–3 | 1–3 |
| Claude Opus 4.6 (max) · DeepSWE 1.0 | 0.818 | 18 | 35/37 | 0.090 | 1–5 | 1–5 |
| Claude Sonnet 5 (max) | 0.838 | 25 | 78/81 | 0.066 | 3–5 | 3–5 |
| Claude Opus 4.8 (max) | 0.842 | 29 | 83/86 | 0.061 | 2–7 | 2–7 |
| GLM-5.2 (max) | 0.843 | 24 | 53/57 | 0.069 | 3–6 | 3–6 |
| Kimi K3 (max) | 0.849 | 30 | 89/92 | 0.059 | 3–8 | 3–8 |
| Gemini 3.5 Flash (high) | 0.857 | 17 | 38/40 | 0.104 | 3–8 | 3–8 |
| Claude Sonnet 4.6 (high) | 0.867 | 19 | 36/40 | 0.094 | 1–8 | 1–8 |
| Kimi K2.7 Code | 0.891 | 20 | 32/33 | 0.090 | 9–9 | 9–9 |
| DeepSeek V4 Flash (max) | 0.932 | 27 | 63/66 | 0.062 | 10–11 | 10–11 |
| Qwen3.8 Max (xhigh) | 0.935 | 27 | 74/75 | 0.062 | 10–12 | 10–12 |
| Gemini 3.6 Flash (high) | 0.949 | 22 | 53/57 | 0.086 | 11–12 | 11–12 |
| Grok 4.5 (high) | 0.978 | 28 | 79/80 | 0.065 | 13–14 | 13–14 |
| Claude Opus 4.7 (max) · DeepSWE 1.0 | 0.997 | 27 | 63/68 | 0.061 | 13–15 | 13–16 |
| Grok 4.6 (medium) | 1.006 | 28 | 89/92 | 0.058 | 14–16 | 14–16 |
| GPT-5.4 (xhigh) | 1.032 | 25 | 59/63 | 0.066 | 16–19 | 15–19 |
| Gemini 3.7 Flash (medium) | 1.040 | 27 | 80/82 | 0.067 | 15–20 | 14–20 |
| GLM-5.3 Flash (max) | 1.048 | 29 | 93/95 | 0.062 | 16–19 | 16–19 |
| GPT-5.6 Sol (max) | 1.061 | 29 | 98/101 | 0.062 | 18–21 | 18–21 |
| GPT-5.6 Terra (max) | 1.067 | 29 | 90/93 | 0.061 | 18–22 | 18–22 |
| GPT-5.5 (xhigh) | 1.074 | 28 | 87/91 | 0.062 | 20–23 | 20–23 |
| DeepSeek V4 Pro (max) | 1.075 | 29 | 77/81 | 0.060 | 18–23 | 18–23 |
| GLM-5.3 (max) | 1.077 | 29 | 87/90 | 0.062 | 17–23 | 17–23 |
| GPT-5.6 Luna (max) | 1.143 | 30 | 85/89 | 0.058 | 24–25 | 24–25 |
| Claude Opus 5 (max) | 1.145 | 28 | 97/101 | 0.064 | 24–25 | 24–25 |
| Muse Spark 1.2 (xhigh) | 1.308 | 27 | 66/69 | 0.064 | 26–26 | 26–26 |
| Muse Spark 1.1 (xhigh) | 1.350 | 24 | 68/72 | 0.071 | 27–27 | 27–27 |
| Claude Haiku 4.5 · DeepSWE 1.0 | — | 0 | 0/0 | — | — | — |
| Gemini 3 Flash Preview · DeepSWE 1.0 | 0.487 | 2 | 2/4 | 0.554 | — | — |
| GLM-5.1 · DeepSWE 1.0 | 1.188 | 8 | 11/13 | 0.195 | — | — |
| GPT-5.4 mini (xhigh) · DeepSWE 1.0 | 1.047 | 14 | 27/29 | 0.119 | — | — |
| Grok Build 0.1 · DeepSWE 1.0 | 0.948 | 8 | 15/15 | 0.192 | — | — |
| Kimi K2.6 · DeepSWE 1.0 | 0.805 | 14 | 23/25 | 0.126 | — | — |
| MiMo V2.5 Pro · DeepSWE 1.0 | 0.875 | 12 | 20/21 | 0.165 | — | — |
| MiniMax M2.7 · DeepSWE 1.0 | — | 0 | 0/0 | — | — | — |
| MiniMax M3 · DeepSWE 1.0 | 1.025 | 12 | 22/24 | 0.130 | — | — |
| Qwen3.6 Plus · DeepSWE 1.0 | 0.810 | 1 | 1/1 | 1.000 | — | — |
| Gemini 3.1 Pro Preview (high) | 0.670 | 8 | 11/11 | 0.182 | — | — |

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
