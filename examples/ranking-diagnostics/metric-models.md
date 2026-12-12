# Metric robustness for models

34 of 38 setups rank with all language boards represented and at least 15 shared tasks. Lower ratios rank first.

Each setup keeps the same solved tasks across metrics. Different setups can solve different tasks. Successful full-file, in-scope attempts are averaged per task. Each language divides the sum of these means by the sum of human changes, then task counts weight the language ratios.

A missing scalar drops the whole task. A nonpositive human total drops that language for the setup across all metrics. Missing or unmeasured solutions never count as zero. Small positive totals can amplify signed changes, especially complexity.

## Effect of filtering

Net ratios, task counts and ranks match the site baseline.

## Comparison on shared tasks

Spearman compares three-decimal ratios with net units using average ranks for ties. A constant or undersized sample has no correlation. Top three and shifts use competition ranks.

The first correlation uses tasks shared across all five metrics. The pairwise columns require only net units and the row metric, so an unavailable third metric cannot change the comparison. Shifts and top-three changes use the five-metric task set.

| Metric | Spearman | Pairwise Spearman | Pairwise setups | Largest shift | Top three (ties included) | Entered | Left |
|---|---:|---:|---:|---:|---|---|---|
| net_units | 1.000 | — | — | 0 | Gemini 3.1 Pro Preview (high), MiMo V2.5 Pro · DeepSWE 1.0, Claude Fable 5 (xhigh) | — | — |
| units_added | 0.998 | 0.998 | 34 | 2 | Gemini 3.1 Pro Preview (high), MiMo V2.5 Pro · DeepSWE 1.0, Claude Fable 5 (xhigh) | — | — |
| churn | 0.994 | 0.994 | 34 | 3 | Gemini 3.1 Pro Preview (high), MiMo V2.5 Pro · DeepSWE 1.0, Claude Fable 5 (xhigh) | — | — |
| net_tokens | 0.994 | 0.994 | 34 | 3 | Gemini 3.1 Pro Preview (high), MiMo V2.5 Pro · DeepSWE 1.0, Claude Fable 5 (xhigh) | — | — |
| complexity_delta | 0.970 | 0.970 | 34 | 8 | Gemini 3.1 Pro Preview (high), MiMo V2.5 Pro · DeepSWE 1.0, Claude Fable 5 (xhigh) | — | — |

## Ranks by setup

| Setup | Tasks | net_units | units_added | churn | net_tokens | complexity_delta |
|---|---:|---:|---:|---:|---:|---:|
| Gemini 3.1 Pro Preview (high) | 29 | 1 | 1 | 1 | 1 | 1 |
| MiMo V2.5 Pro · DeepSWE 1.0 | 44 | 2 | 2 | 2 | 2 | 2 |
| Claude Fable 5 (xhigh) | 92 | 3 | 3 | 3 | 3 | 3 |
| Kimi K2.6 · DeepSWE 1.0 | 49 | 4 | 4 | 4 | 4 | 5 |
| Claude Opus 4.8 (max) | 83 | 5 | 5 | 6 | 7 | 4 |
| Kimi K2.7 Code | 65 | 5 | 6 | 7 | 6 | 6 |
| Grok Build 0.1 · DeepSWE 1.0 | 29 | 7 | 7 | 5 | 5 | 14 |
| Gemini 3.5 Flash (high) | 65 | 8 | 9 | 9 | 8 | 12 |
| GLM-5.1 · DeepSWE 1.0 | 38 | 9 | 8 | 8 | 9 | 8 |
| Claude Sonnet 5 (max) | 82 | 10 | 10 | 11 | 13 | 7 |
| GLM-5.2 (max) | 81 | 11 | 12 | 11 | 11 | 10 |
| Claude Opus 4.6 (max) · DeepSWE 1.0 | 52 | 12 | 10 | 10 | 12 | 8 |
| Claude Sonnet 4.6 (high) | 59 | 13 | 13 | 13 | 10 | 11 |
| Kimi K3 (max) | 94 | 14 | 14 | 14 | 14 | 13 |
| Gemini 3.6 Flash (high) | 79 | 15 | 15 | 15 | 15 | 17 |
| DeepSeek V4 Flash (max) | 83 | 16 | 16 | 16 | 16 | 15 |
| Qwen3.8 Max (xhigh) | 86 | 17 | 17 | 17 | 17 | 15 |
| Grok 4.6 (medium) | 87 | 18 | 19 | 21 | 18 | 26 |
| MiniMax M3 · DeepSWE 1.0 | 49 | 18 | 18 | 18 | 20 | 19 |
| Grok 4.5 (high) | 81 | 20 | 19 | 20 | 19 | 20 |
| Claude Opus 4.7 (max) · DeepSWE 1.0 | 88 | 21 | 21 | 19 | 21 | 21 |
| GLM-5.3 Flash (max) | 90 | 21 | 22 | 22 | 23 | 18 |
| GPT-5.4 mini (xhigh) · DeepSWE 1.0 | 46 | 23 | 24 | 24 | 22 | 25 |
| GLM-5.3 (max) | 92 | 24 | 23 | 23 | 25 | 22 |
| Gemini 3.7 Flash (medium) | 87 | 25 | 25 | 25 | 24 | 23 |
| GPT-5.6 Sol (max) | 92 | 26 | 27 | 28 | 26 | 24 |
| Claude Opus 5 (max) | 92 | 27 | 26 | 26 | 29 | 28 |
| GPT-5.6 Terra (max) | 94 | 28 | 29 | 29 | 27 | 29 |
| DeepSeek V4 Pro (max) | 92 | 29 | 28 | 27 | 28 | 27 |
| GPT-5.5 (xhigh) | 92 | 30 | 30 | 30 | 30 | 30 |
| GPT-5.4 (xhigh) | 82 | 31 | 31 | 32 | 31 | 31 |
| GPT-5.6 Luna (max) | 95 | 32 | 32 | 31 | 32 | 32 |
| Muse Spark 1.2 (xhigh) | 85 | 33 | 33 | 33 | 33 | 33 |
| Muse Spark 1.1 (xhigh) | 82 | 34 | 34 | 34 | 34 | 34 |
| Claude Haiku 4.5 · DeepSWE 1.0 | 0 | — | — | — | — | — |
| Gemini 3 Flash Preview · DeepSWE 1.0 | 13 | — | — | — | — | — |
| MiniMax M2.7 · DeepSWE 1.0 | 0 | — | — | — | — | — |
| Qwen3.6 Plus · DeepSWE 1.0 | 10 | — | — | — | — | — |
