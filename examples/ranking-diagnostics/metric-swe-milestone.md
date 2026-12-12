# Metric robustness for swe-milestone

6 of 10 setups rank with all language boards represented and at least 15 shared tasks. Lower ratios rank first.

Each setup keeps the same solved tasks across metrics. Different setups can solve different tasks. Successful full-file, in-scope attempts are averaged per task. Each language divides the sum of these means by the sum of human changes, then task counts weight the language ratios.

A missing scalar drops the whole task. A nonpositive human total drops that language for the setup across all metrics. Missing or unmeasured solutions never count as zero. Small positive totals can amplify signed changes, especially complexity.

## Effect of filtering

- Claude Opus 4.5 · Claude Code loses go because the human total is nonpositive for net_units, net_tokens, complexity_delta.
- Claude Sonnet 4.5 · Claude Code loses go because the human total is nonpositive for net_units, net_tokens, complexity_delta.
- GPT-5.3 Codex · Codex loses go because the human total is nonpositive for complexity_delta.
- Claude Sonnet 4.6 · Claude Code moves from site rank 3 to 4 on net units (30 → 30 tasks).
- GPT-5.3 Codex · Codex moves from site rank 4 to 1 on net units (24 → 16 tasks).
- Gemini 3 Pro · Gemini CLI moves from site rank 1 to 2 on net units (21 → 21 tasks).
- Gemini 3.1 Pro · Gemini CLI moves from site rank 2 to 3 on net units (23 → 23 tasks).

## Comparison on shared tasks

Spearman compares three-decimal ratios with net units using average ranks for ties. A constant or undersized sample has no correlation. Top three and shifts use competition ranks.

The first correlation uses tasks shared across all five metrics. The pairwise columns require only net units and the row metric, so an unavailable third metric cannot change the comparison. Shifts and top-three changes use the five-metric task set.

| Metric | Spearman | Pairwise Spearman | Pairwise setups | Largest shift | Top three (ties included) | Entered | Left |
|---|---:|---:|---:|---:|---|---|---|
| net_units | 1.000 | — | — | 0 | GPT-5.3 Codex · Codex, Gemini 3 Pro · Gemini CLI, Gemini 3.1 Pro · Gemini CLI | — | — |
| units_added | 0.200 | 0.429 | 6 | 4 | Gemini 3 Pro · Gemini CLI, Claude Opus 4.6 · Claude Code, Claude Sonnet 4.6 · Claude Code | Claude Opus 4.6 · Claude Code, Claude Sonnet 4.6 · Claude Code | GPT-5.3 Codex · Codex, Gemini 3.1 Pro · Gemini CLI |
| churn | 0.029 | 0.232 | 6 | 4 | Claude Opus 4.6 · Claude Code, Gemini 3 Pro · Gemini CLI, Claude Sonnet 4.6 · Claude Code | Claude Opus 4.6 · Claude Code, Claude Sonnet 4.6 · Claude Code | GPT-5.3 Codex · Codex, Gemini 3.1 Pro · Gemini CLI |
| net_tokens | 0.943 | 1.000 | 6 | 1 | Gemini 3 Pro · Gemini CLI, GPT-5.3 Codex · Codex, Gemini 3.1 Pro · Gemini CLI | — | — |
| complexity_delta | 0.714 | 0.714 | 6 | 2 | Gemini 3.1 Pro · Gemini CLI, GPT-5.3 Codex · Codex, Claude Sonnet 4.6 · Claude Code | Claude Sonnet 4.6 · Claude Code | Gemini 3 Pro · Gemini CLI |

## Ranks by setup

| Setup | Tasks | net_units | units_added | churn | net_tokens | complexity_delta |
|---|---:|---:|---:|---:|---:|---:|
| GPT-5.3 Codex · Codex | 16 | 1 | 5 | 5 | 2 | 2 |
| Gemini 3 Pro · Gemini CLI | 21 | 2 | 1 | 2 | 1 | 4 |
| Gemini 3.1 Pro · Gemini CLI | 23 | 3 | 4 | 4 | 3 | 1 |
| Claude Sonnet 4.6 · Claude Code | 30 | 4 | 3 | 3 | 4 | 3 |
| Claude Opus 4.6 · Claude Code | 30 | 5 | 2 | 1 | 5 | 5 |
| GPT-5.2 · Codex | 18 | 6 | 6 | 6 | 6 | 6 |
| Claude Opus 4.5 · Claude Code | 14 | — | — | — | — | — |
| Claude Sonnet 4.5 · Claude Code | 10 | — | — | — | — | — |
| GPT-5.2 Codex · Codex | 13 | — | — | — | — | — |
| Gemini 3 Flash · Gemini CLI | 14 | — | — | — | — | — |
