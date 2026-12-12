# Same-task net ratio diagnostics

Panel: `mini-swe-agent-33-448-solved-80-20-v0.5` · `same-task-net-diagnostics-v2`

Ratios compare net units against the human fix on the same solved tasks. Ranking requires at least 15 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder 32B | 1 | 0.867 | 43 | 43/45 | 0.159 | 1–6 | 1–4 | 0/12 |
| Gemini 2.5 Pro | 2 | 1.107 | 264 | 264/268 | 0.052 | 1–2 | 1–2 | 0/12 |
| Claude Opus 4.5 (high) | 3 | 1.291 | 384 | 384/384 | 0.101 | 2–3 | 3–4 | 0/12 |
| Claude Sonnet 4 | 4 | 1.404 | 324 | 324/324 | 0.123 | 3–17 | 2–19 | 0/12 |
| Gemini 3 Pro (preview) | 5 | 1.482 | 370 | 370/371 | 0.057 | 4–6 | 4–6 | 0/12 |
| Claude Opus 4.6 | 6 | 1.503 | 378 | 378/378 | 0.099 | 5–7 | 5–9 | 0/12 |
| Gemini 3 Flash (high) | 7 | 1.540 | 379 | 379/379 | 0.095 | 6–8 | 6–9 | 0/12 |
| GLM-5.1 · EvalScope | 8 | 1.620 | 363 | 363/363 | 0.100 | 7–10 | 7–11 | 0/12 |
| MiniMax M2.5 (high) | 9 | 1.639 | 379 | 379/379 | 0.091 | 8–10 | 8–11 | 0/12 |
| Kimi K2.5 (high) | 10 | 1.650 | 354 | 354/354 | 0.111 | 8–11 | 7–13 | 0/12 |
| Claude Haiku 4.5 (high) | 11 | 1.792 | 333 | 333/333 | 0.125 | 10–15 | 11–14 | 0/12 |
| o3 | 12 | 1.801 | 292 | 292/292 | 0.154 | 11–20 | 10–19 | 0/12 |
| o4-mini | 13 | 1.821 | 223 | 223/225 | 0.065 | 11–17 | 10–17 | 0/12 |
| Claude Sonnet 4.5 (high) | 13 | 1.821 | 357 | 357/357 | 0.113 | 11–17 | 10–17 | 0/12 |
| Devstral 2512 | 15 | 1.848 | 269 | 269/269 | 0.045 | 11–18 | 12–18 | 0/12 |
| GLM-5 (high) | 16 | 1.851 | 364 | 364/364 | 0.029 | 12–17 | 10–19 | 0/12 |
| Kimi K2 Instruct | 17 | 1.880 | 216 | 216/219 | 0.066 | 11–19 | 14–19 | 0/12 |
| Qwen3-Coder 480B | 18 | 1.914 | 273 | 273/277 | 0.057 | 13–20 | 12–22 | 0/12 |
| GPT-5 nano | 19 | 1.941 | 173 | 173/174 | 0.083 | 17–20 | 13–24 | 0/12 |
| GPT-5.1 | 20 | 1.982 | 329 | 329/330 | 0.037 | 18–21 | 16–22 | 0/12 |
| GPT-5.1 Codex | 21 | 2.067 | 330 | 330/330 | 0.037 | 21–22 | 20–25 | 0/12 |
| Claude Opus 4 | 22 | 2.090 | 337 | 337/338 | 0.124 | 21–24 | 19–25 | 0/12 |
| GLM-4.6 | 23 | 2.147 | 273 | 273/277 | 0.049 | 22–27 | 15–29 | 0/12 |
| GPT-5 mini | 24 | 2.170 | 281 | 281/281 | 0.164 | 23–29 | 22–27 | 0/12 |
| DeepSeek V3.2 (high) | 25 | 2.174 | 350 | 350/350 | 0.105 | 23–26 | 23–29 | 0/12 |
| GPT-5 | 26 | 2.175 | 319 | 319/325 | 0.040 | 23–27 | 23–28 | 0/12 |
| Gemini 3.5 Flash | 27 | 2.213 | 359 | 359/359 | 0.100 | 25–28 | 23–28 | 0/12 |
| gpt-oss-120b | 28 | 2.405 | 123 | 123/130 | 0.137 | 24–33 | 23–34 | 0/12 |
| GLM-4.5 | 29 | 2.433 | 267 | 267/271 | 0.053 | 12–31 | 11–33 | 0/12 |
| Devstral Small 2512 | 30 | 2.510 | 280 | 280/282 | 0.050 | 4–34 | 4–34 | 0/12 |
| MiniMax M2 | 31 | 2.613 | 302 | 302/305 | 0.136 | 28–34 | 28–33 | 0/12 |
| Llama 4 Maverick | 32 | 2.628 | 104 | 104/105 | 0.266 | 19–34 | 20–34 | 0/12 |
| Kimi K2 Thinking | 33 | 2.630 | 314 | 314/317 | 0.121 | 28–34 | 28–35 | 0/12 |
| GPT-5.2 | 34 | 2.694 | 345 | 345/345 | 0.128 | 31–34 | 29–34 | 0/12 |
| GPT-5.2 (high) | 35 | 3.310 | 364 | 364/364 | 0.032 | 35–35 | 33–35 | 0/12 |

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
