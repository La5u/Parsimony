# Same-task net ratio diagnostics

Panel: `deepswe-v1.1-javascript-26-pooled-80-20-v0.7` · `same-task-net-diagnostics-v1`

These diagnostics do not change the website ranking. Lower footprint is not better coding quality.

## Coverage and influence

| Configuration | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range |
|---|---:|---:|---:|---:|---:|---:|
| Gemini 3.5 Flash (high) | 0.785 | 4 | 10/10 | 0.449 | 1–4 | 1–4 |
| Claude Fable 5 (xhigh) | 0.791 | 4 | 14/14 | 0.308 | 1–4 | 1–3 |
| Claude Opus 4.8 (max) | 0.815 | 3 | 8/8 | 0.420 | 2–4 | 4–4 |
| Gemini 3.6 Flash (high) | 0.848 | 4 | 11/11 | 0.309 | 2–5 | 2–5 |
| GPT-5.5 (xhigh) | 0.878 | 4 | 10/10 | 0.455 | 1–13 | 4–13 |
| Kimi K3 (max) | 0.904 | 5 | 13/13 | 0.395 | 3–9 | 3–8 |
| Qwen3.8 Max (xhigh) | 0.919 | 4 | 13/13 | 0.487 | 5–10 | 2–10 |
| GPT-5.6 Terra (max) | 0.923 | 4 | 14/14 | 0.487 | 6–9 | 3–9 |
| Claude Opus 4.7 (max) · DeepSWE 1.0 | 0.924 | 3 | 10/10 | 0.421 | 8–8 | 8–8 |
| Claude Sonnet 5 (max) | 0.935 | 5 | 11/11 | 0.391 | 2–14 | 2–13 |
| GLM-5.3 (max) | 0.951 | 5 | 18/18 | 0.397 | 7–12 | 1–12 |
| DeepSeek V4 Flash (max) | 0.955 | 3 | 7/7 | 0.420 | 11–12 | 12–12 |
| Claude Opus 4.6 (max) · DeepSWE 1.0 | 1.001 | 3 | 4/4 | 0.421 | 13–14 | 14–14 |
| Gemini 3.7 Flash (medium) | 1.010 | 5 | 11/11 | 0.394 | 7–17 | 6–17 |
| GPT-5.4 (xhigh) | 1.017 | 4 | 7/7 | 0.494 | 5–21 | 5–21 |
| GPT-5.6 Luna (max) | 1.017 | 5 | 12/12 | 0.401 | 8–19 | 5–19 |
| GPT-5.6 Sol (max) | 1.017 | 4 | 15/15 | 0.489 | 10–18 | 9–18 |
| Grok 4.5 (high) | 1.039 | 3 | 8/8 | 0.567 | 12–18 | 12–12 |
| GLM-5.3 Flash (max) | 1.050 | 4 | 12/12 | 0.306 | 9–21 | 9–17 |
| DeepSeek V4 Pro (max) | 1.056 | 4 | 13/13 | 0.486 | 14–19 | 10–16 |
| Claude Sonnet 4.6 (high) | 1.061 | 3 | 8/8 | 0.565 | 15–20 | 15–15 |
| Grok 4.6 (medium) | 1.117 | 5 | 16/16 | 0.394 | 15–22 | 13–20 |
| Claude Opus 5 (max) | 1.164 | 4 | 13/13 | 0.305 | 16–23 | 16–21 |
| Muse Spark 1.2 (xhigh) | 1.289 | 5 | 11/11 | 0.406 | 18–24 | 11–23 |
| Muse Spark 1.1 (xhigh) | 1.294 | 5 | 9/9 | 0.405 | 18–25 | 12–22 |
| Claude Haiku 4.5 · DeepSWE 1.0 | — | 0 | 0/0 | — | — | — |
| Gemini 3 Flash Preview · DeepSWE 1.0 | — | 0 | 0/0 | — | — | — |
| GLM-5.1 · DeepSWE 1.0 | 0.783 | 2 | 3/3 | 0.589 | — | — |
| GPT-5.4 mini (xhigh) · DeepSWE 1.0 | 0.872 | 2 | 5/5 | 0.589 | — | — |
| Grok Build 0.1 · DeepSWE 1.0 | 0.706 | 2 | 4/4 | 0.589 | — | — |
| Kimi K2.6 · DeepSWE 1.0 | 0.581 | 1 | 3/3 | 1.000 | — | — |
| MiMo V2.5 Pro · DeepSWE 1.0 | 0.785 | 1 | 1/1 | 1.000 | — | — |
| MiniMax M2.7 · DeepSWE 1.0 | — | 0 | 0/0 | — | — | — |
| MiniMax M3 · DeepSWE 1.0 | 1.072 | 2 | 5/6 | 0.589 | — | — |
| Qwen3.6 Plus · DeepSWE 1.0 | — | 0 | 0/0 | — | — | — |
| Gemini 3.1 Pro Preview (high) | 0.543 | 2 | 2/2 | 0.589 | — | — |
| GLM-5.2 (max) | 0.912 | 2 | 6/6 | 0.589 | — | — |
| Kimi K2.7 Code | 0.827 | 2 | 5/5 | 0.589 | — | — |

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
