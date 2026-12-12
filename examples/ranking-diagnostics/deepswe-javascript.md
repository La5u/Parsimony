# Same-task net ratio diagnostics

Panel: `deepswe-v1.1-javascript-26-pooled-80-20-v0.7` · `same-task-net-diagnostics-v2`

Ratios compare net units against the human fix on the same solved tasks. Ranking requires at least 3 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Claude Opus 4.8 (max) | 1 | 0.699 | 3 | 8/8 | 0.403 | 1–2 | 2–2 | 3/4 |
| Claude Fable 5 (xhigh) | 2 | 0.742 | 4 | 14/14 | 0.305 | 1–4 | 1–4 | 1/4 |
| Claude Opus 4.7 (max) · DeepSWE 1.0 | 3 | 0.788 | 3 | 10/10 | 0.403 | 4–5 | 5–5 | 3/4 |
| Gemini 3.6 Flash (high) | 4 | 0.793 | 4 | 11/11 | 0.305 | 2–8 | 2–8 | 1/4 |
| DeepSeek V4 Flash (max) | 5 | 0.813 | 3 | 7/7 | 0.403 | 5–10 | 10–10 | 3/4 |
| Claude Opus 4.6 (max) · DeepSWE 1.0 | 6 | 0.851 | 3 | 4/4 | 0.403 | 6–12 | 12–12 | 3/4 |
| GLM-5.3 Flash (max) | 7 | 0.971 | 4 | 12/12 | 0.305 | 3–18 | 3–18 | 1/4 |
| Gemini 3.5 Flash (high) | 8 | 1.024 | 4 | 10/10 | 0.291 | 1–10 | 1–10 | 1/4 |
| Claude Opus 5 (max) | 9 | 1.071 | 4 | 13/13 | 0.305 | 4–20 | 4–20 | 1/4 |
| Kimi K3 (max) | 10 | 1.088 | 5 | 13/13 | 0.237 | 5–13 | 4–8 | 0/4 |
| Qwen3.8 Max (xhigh) | 11 | 1.111 | 4 | 13/13 | 0.292 | 6–11 | 2–11 | 0/4 |
| GPT-5.6 Terra (max) | 12 | 1.115 | 4 | 14/14 | 0.292 | 6–12 | 3–10 | 0/4 |
| Claude Sonnet 5 (max) | 13 | 1.123 | 5 | 11/11 | 0.237 | 3–16 | 3–13 | 0/4 |
| GPT-5.5 (xhigh) | 14 | 1.139 | 4 | 10/10 | 0.291 | 5–16 | 5–16 | 1/4 |
| GLM-5.3 (max) | 15 | 1.141 | 5 | 18/18 | 0.237 | 7–13 | 1–13 | 0/4 |
| Gemini 3.7 Flash (medium) | 16 | 1.207 | 5 | 11/11 | 0.237 | 11–17 | 6–17 | 0/4 |
| GPT-5.6 Luna (max) | 17 | 1.216 | 5 | 12/12 | 0.237 | 8–19 | 5–19 | 0/4 |
| GPT-5.6 Sol (max) | 18 | 1.223 | 4 | 15/15 | 0.292 | 11–18 | 9–15 | 0/4 |
| GPT-5.4 (xhigh) | 19 | 1.225 | 4 | 7/7 | 0.292 | 8–21 | 8–21 | 0/4 |
| DeepSeek V4 Pro (max) | 20 | 1.268 | 4 | 13/13 | 0.292 | 14–20 | 10–18 | 0/4 |
| Grok 4.6 (medium) | 21 | 1.329 | 5 | 16/16 | 0.237 | 14–23 | 13–21 | 0/4 |
| Grok 4.5 (high) | 22 | 1.375 | 3 | 8/8 | 0.378 | 16–21 | 16–16 | 3/4 |
| Claude Sonnet 4.6 (high) | 23 | 1.402 | 3 | 8/8 | 0.378 | 17–22 | 17–17 | 3/4 |
| Muse Spark 1.2 (xhigh) | 24 | 1.518 | 5 | 11/11 | 0.237 | 18–24 | 11–23 | 0/4 |
| Muse Spark 1.1 (xhigh) | 25 | 1.523 | 5 | 9/9 | 0.237 | 18–25 | 12–22 | 0/4 |
| Claude Haiku 4.5 · DeepSWE 1.0 | — | — | 0 | 0/0 | — | — | — | 4/4 |
| Gemini 3 Flash Preview · DeepSWE 1.0 | — | — | 0 | 0/0 | — | — | — | 4/4 |
| GLM-5.1 · DeepSWE 1.0 | — | 0.690 | 2 | 3/3 | 0.586 | — | — | 4/4 |
| GPT-5.4 mini (xhigh) · DeepSWE 1.0 | — | 0.769 | 2 | 5/5 | 0.586 | — | — | 4/4 |
| Grok Build 0.1 · DeepSWE 1.0 | — | 0.622 | 2 | 4/4 | 0.586 | — | — | 4/4 |
| Kimi K2.6 · DeepSWE 1.0 | — | 0.514 | 1 | 3/3 | 1.000 | — | — | 4/4 |
| MiMo V2.5 Pro · DeepSWE 1.0 | — | 0.695 | 1 | 1/1 | 1.000 | — | — | 4/4 |
| MiniMax M2.7 · DeepSWE 1.0 | — | — | 0 | 0/0 | — | — | — | 4/4 |
| MiniMax M3 · DeepSWE 1.0 | — | 0.945 | 2 | 5/6 | 0.586 | — | — | 4/4 |
| Qwen3.6 Plus · DeepSWE 1.0 | — | — | 0 | 0/0 | — | — | — | 4/4 |
| Gemini 3.1 Pro Preview (high) | — | 0.478 | 2 | 2/2 | 0.586 | — | — | 4/4 |
| GLM-5.2 (max) | — | 0.803 | 2 | 6/6 | 0.586 | — | — | 4/4 |
| Kimi K2.7 Code | — | 0.729 | 2 | 5/5 | 0.586 | — | — | 4/4 |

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
