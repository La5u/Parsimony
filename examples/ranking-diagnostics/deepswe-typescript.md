# Same-task net ratio diagnostics

Panel: `deepswe-v1.1-typescript-38-pooled-80-20-v0.11` · `same-task-net-diagnostics-v1`

These diagnostics do not change the website ranking. Lower footprint is not better coding quality.

## Coverage and influence

| Configuration | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range |
|---|---:|---:|---:|---:|---:|---:|
| Kimi K2.7 Code | 0.818 | 19 | 38/39 | 0.100 | 1–2 | 1–2 |
| Gemini 3.5 Flash (high) | 0.830 | 20 | 47/51 | 0.114 | 1–4 | 1–4 |
| Claude Fable 5 (xhigh) | 0.845 | 29 | 83/89 | 0.069 | 2–4 | 2–4 |
| Claude Opus 4.8 (max) | 0.849 | 22 | 61/64 | 0.092 | 3–4 | 3–4 |
| MiMo V2.5 Pro · DeepSWE 1.0 | 0.882 | 15 | 32/36 | 0.128 | 5–6 | 5–6 |
| GLM-5.2 (max) | 0.888 | 27 | 58/61 | 0.073 | 5–7 | 5–7 |
| Claude Sonnet 4.6 (high) | 0.904 | 16 | 40/44 | 0.120 | 5–8 | 5–8 |
| Claude Sonnet 5 (max) | 0.904 | 25 | 62/69 | 0.086 | 5–10 | 5–9 |
| Claude Opus 4.6 (max) · DeepSWE 1.0 | 0.909 | 16 | 40/44 | 0.115 | 6–10 | 6–10 |
| Kimi K3 (max) | 0.928 | 27 | 77/84 | 0.071 | 9–10 | 8–10 |
| Gemini 3.6 Flash (high) | 0.954 | 23 | 55/57 | 0.085 | 9–14 | 9–14 |
| Grok 4.6 (medium) | 0.959 | 24 | 73/81 | 0.090 | 10–14 | 10–13 |
| Qwen3.8 Max (xhigh) | 0.962 | 27 | 68/75 | 0.080 | 11–14 | 10–14 |
| DeepSeek V4 Flash (max) | 0.972 | 24 | 66/73 | 0.091 | 12–16 | 12–16 |
| GLM-5.3 (max) | 0.979 | 26 | 80/85 | 0.081 | 13–18 | 13–20 |
| Grok 4.5 (high) | 0.984 | 25 | 61/68 | 0.072 | 11–18 | 11–18 |
| GLM-5.3 Flash (max) | 0.989 | 26 | 68/72 | 0.073 | 15–18 | 13–17 |
| Claude Opus 4.7 (max) · DeepSWE 1.0 | 1.000 | 27 | 70/73 | 0.079 | 16–20 | 15–20 |
| MiniMax M3 · DeepSWE 1.0 | 1.020 | 18 | 28/32 | 0.107 | 16–23 | 16–23 |
| GPT-5.6 Terra (max) | 1.028 | 29 | 84/91 | 0.074 | 18–22 | 18–22 |
| DeepSeek V4 Pro (max) | 1.033 | 27 | 81/86 | 0.081 | 18–22 | 18–22 |
| GPT-5.6 Sol (max) | 1.043 | 29 | 88/92 | 0.074 | 19–24 | 18–24 |
| Claude Opus 5 (max) | 1.046 | 28 | 82/88 | 0.077 | 20–24 | 20–24 |
| GPT-5.6 Luna (max) | 1.052 | 27 | 77/81 | 0.080 | 21–24 | 21–24 |
| Gemini 3.7 Flash (medium) | 1.089 | 26 | 82/86 | 0.084 | 24–26 | 21–26 |
| GPT-5.5 (xhigh) | 1.103 | 28 | 82/87 | 0.076 | 24–27 | 24–26 |
| GPT-5.4 (xhigh) | 1.123 | 25 | 66/70 | 0.081 | 26–27 | 26–27 |
| Muse Spark 1.2 (xhigh) | 1.304 | 24 | 67/71 | 0.083 | 27–29 | 27–28 |
| Muse Spark 1.1 (xhigh) | 1.368 | 25 | 63/68 | 0.086 | 28–29 | 27–29 |
| Claude Haiku 4.5 · DeepSWE 1.0 | — | 0 | 0/0 | — | — | — |
| Gemini 3 Flash Preview · DeepSWE 1.0 | 0.759 | 4 | 5/5 | 0.477 | — | — |
| GLM-5.1 · DeepSWE 1.0 | 0.908 | 13 | 30/32 | 0.164 | — | — |
| GPT-5.4 mini (xhigh) · DeepSWE 1.0 | 1.019 | 9 | 14/17 | 0.241 | — | — |
| Grok Build 0.1 · DeepSWE 1.0 | 0.950 | 6 | 14/16 | 0.263 | — | — |
| Kimi K2.6 · DeepSWE 1.0 | 0.908 | 12 | 28/28 | 0.165 | — | — |
| MiniMax M2.7 · DeepSWE 1.0 | — | 0 | 0/0 | — | — | — |
| Qwen3.6 Plus · DeepSWE 1.0 | 1.253 | 2 | 2/2 | 0.878 | — | — |
| Gemini 3.1 Pro Preview (high) | 0.805 | 8 | 16/17 | 0.226 | — | — |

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
