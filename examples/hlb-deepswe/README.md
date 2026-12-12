# DeepSWE, harness comparison: 5 models at 7 model/effort settings × 20 harnesses (140 setups) × 106 tasks × 3 attempts (analyzer 0.11.0)

**Beta research preview, not an official ranking.** Joel Niklaus's [Harness Leaderboard](https://huggingface.co/spaces/harness-hub/harness-leaderboard) ([article](https://pasqualepillitteri.it/en/news/30849/harness-leaderboard-coding-agent-harness-ranking)) runs the same model in different coding-agent harnesses on the 111 [DeepSWE](https://deepswe.datacurve.ai) v1.1 tasks, at the commit the DeepSWE boards use, three attempts per task, and lists final patch paths and verifier rewards in a public [Hugging Face bucket](https://huggingface.co/buckets/joelniklaus/harness-leaderboard). This board measures those patches: **which harness writes less code for the same model.** It is its own board ([all languages](../../site/index.html), [Python](../../site/harnesses-python.html), [JavaScript](../../site/harnesses-javascript.html), [TypeScript](../../site/harnesses-typescript.html), [Go](../../site/harnesses-go.html)) and is never pooled with the DeepSWE boards, which run every model in mini-SWE-agent with four attempts.

## What is measured

- **Setups:** GLM-5.3 Flash and DeepSeek V4.1 Flash at low and high reasoning effort, Ripple-65B Preview (default), Inkling 2 Mini (max) and Qwen4-35B-A3B (high), each in Antigravity 1.5.6, Claude Code 2.1.300, Codex 0.162.1, pi 1.2.0, oh-my-pi 18.18.3, OpenCode 2.2.6, Hermes v0.22.1, mini-SWE-agent 2.4.6, Kimi Code 2.2.0, Qwen Code 0.25.2, OpenClaw 2026.11.1, Grok Build 1.0.77, fx 0.0.16, DeepSeek Harness 0.2.2-rc.1, Mistral Vibe 3.1.2, Reasonix 2.60.0, ZCode 3.17.2, Cline 3.0.74, Copilot CLI 1.0.109 and OpenHands SDK 1.62.0: the 140 full-stage setups of the leaderboard's public board at version 0.1.16 (Space commit 420135ef, 2026-12-09). Flint is left out: it solves 1 to 36 of 333 attempts per harness.
- **Trials and outcomes:** exactly the trials the public board scores, with its pass/fail, as the leaderboard publishes them in `results/trials.csv.gz` (sha256-listed in `results/index.json`): the earliest three scored attempts per task, after its exclusions (infrastructure failures, cancelled trials, other harness versions, providers outside the model's pool) and its answer-key rules (a trial whose model got access to the task's answer is a fail). [trials.json](trials.json.gz) freezes them with each patch's bucket path; [hlb-results-trials.py](../benchmark-discovery/hlb-results-trials.py) builds it. Our own oracle scan of trajectories was not run on these trials; the leaderboard's answer-key detection and trajectory scan apply instead.
- **Languages:** 33 Python, 5 JavaScript, 35 TypeScript and 33 Go tasks are measured, each on its own board; the frozen cohort excludes the 5 Rust tasks.
- **Human comparison.** The current ranking compares in-scope successful patches with DeepSWE’s reference solution for the same task.

## Coverage across the four supported languages

[Regenerate these counts](../../scripts/hlb-readme-tables.py) with `python scripts/hlb-readme-tables.py --coverage-only`. A missing patch means the analyzer could not retrieve it. The frozen trials include a patch path even in those cases.

<!-- coverage -->
| Analysis result | All attempts | Successful attempts |
|---|---:|---:|
| Measured in scope | 42,995 | 21,746 |
| All touched files excluded | 1,193 | 743 |
| Missing patch | 318 | 134 |
| Analysis error | 14 | 7 |
| Total | 44,520 | 22,630 |

Analysis succeeded for 44,188 attempts. The ranking tables count only in-scope successes in the numerator of **Measured** and all upstream successes in the denominator.

Ripple-65B Preview with ZCode accounts for 315 missing patches, including 133 of the 134 missing successful patches. Only 1 of its 134 successes contributed a measurement. GLM-5.3 Flash (high) with OpenCode had 1 missing successful patch. Inkling 2 Mini with Mistral Vibe had 0 successes in 318 attempts and 0 missing patches.
<!-- /coverage -->

## Archived peer ranking, all languages

The [current website](../../site/index.html) ranks against the [human fix](../../docs/method.md). This table and the language README tables compare each setup with peers on shared solved tasks. A ratio of 0.8× means 20% less code than peers. The combined ratio weights each language by its shared task count. A task needs at least three other eligible setups and a setup needs 15 shared tasks for a combined rank.

| Rank | Model | Vs. others, same tasks | 95% range | Tasks | Net units, solved (mean) | Net units, all measured (mean) | Solved | Measured |
|---:|---|---:|---|---:|---:|---:|---:|---:|
| 1 | GLM-5.3 Flash (low) · Codex | 0.85× | 0.81–0.90× | 54 | — | — | 27.4% | 82/87 |
| 2 | GLM-5.3 Flash (low) · OpenHands SDK | 0.88× | 0.85–0.92× | 72 | — | — | 45.0% | 140/143 |
| 3 | GLM-5.3 Flash (high) · Codex | 0.89× | 0.86–0.92× | 66 | — | — | 35.8% | 111/114 |
| 4 | GLM-5.3 Flash (low) · Grok Build | 0.89× | 0.87–0.91× | 84 | — | — | 56.0% | 175/178 |
| 4 | GLM-5.3 Flash (low) · Qwen Code | 0.89× | 0.86–0.92× | 80 | — | — | 46.9% | 146/149 |
| 6 | DeepSeek V4.1 Flash (low) · Cline | 0.90× | 0.87–0.92× | 81 | — | — | 58.8% | 181/187 |
| 7 | GLM-5.3 Flash (low) · Cline | 0.90× | 0.88–0.92× | 77 | — | — | 45.3% | 141/144 |
| 7 | GLM-5.3 Flash (low) · pi | 0.90× | 0.88–0.92× | 81 | — | — | 51.3% | 157/163 |
| 9 | DeepSeek V4.1 Flash (low) · Mistral Vibe | 0.90× | 0.88–0.93× | 85 | — | — | 57.9% | 180/184 |
| 10 | GLM-5.3 Flash (low) · ZCode | 0.91× | 0.88–0.93× | 82 | — | — | 50.9% | 157/162 |
| 10 | Qwen4-35B-A3B (high) · Mistral Vibe | 0.91× | 0.88–0.93× | 74 | — | — | 53.5% | 162/170 |
| 12 | GLM-5.3 Flash (low) · Copilot CLI | 0.91× | 0.88–0.93× | 76 | — | — | 46.9% | 146/149 |
| 13 | GLM-5.3 Flash (low) · Hermes | 0.91× | 0.88–0.94× | 79 | — | — | 52.8% | 162/168 |
| 13 | GLM-5.3 Flash (low) · oh-my-pi | 0.91× | 0.88–0.94× | 76 | — | — | 44.7% | 138/142 |
| 15 | GLM-5.3 Flash (low) · Kimi Code | 0.91× | 0.88–0.94× | 80 | — | — | 51.6% | 161/164 |
| 16 | DeepSeek V4.1 Flash (low) · Reasonix | 0.91× | 0.89–0.94× | 77 | — | — | 53.1% | 161/169 |
| 16 | GLM-5.3 Flash (low) · Mistral Vibe | 0.91× | 0.89–0.94× | 77 | — | — | 50.3% | 155/160 |
| 16 | GLM-5.3 Flash (low) · Reasonix | 0.91× | 0.88–0.95× | 75 | — | — | 43.7% | 137/139 |
| 19 | GLM-5.3 Flash (low) · fx | 0.92× | 0.90–0.94× | 83 | — | — | 54.1% | 168/172 |
| 20 | GLM-5.3 Flash (low) · OpenCode | 0.92× | 0.90–0.94× | 84 | — | — | 55.7% | 172/177 |
| 21 | DeepSeek V4.1 Flash (low) · Qwen Code | 0.92× | 0.90–0.94× | 84 | — | — | 60.4% | 188/192 |
| 21 | GLM-5.3 Flash (low) · OpenClaw | 0.92× | 0.90–0.94× | 81 | — | — | 52.2% | 163/166 |
| 23 | GLM-5.3 Flash (low) · Antigravity | 0.93× | 0.90–0.95× | 81 | — | — | 49.1% | 151/156 |
| 24 | GLM-5.3 Flash (low) · Claude Code | 0.93× | 0.90–0.95× | 80 | — | — | 54.7% | 171/174 |
| 25 | DeepSeek V4.1 Flash (low) · Hermes | 0.93× | 0.90–0.96× | 77 | — | — | 53.8% | 165/171 |
| 26 | DeepSeek V4.1 Flash (low) · oh-my-pi | 0.94× | 0.91–0.96× | 82 | — | — | 57.2% | 175/182 |
| 27 | DeepSeek V4.1 Flash (high) · Cline | 0.94× | 0.91–0.96× | 83 | — | — | 61.0% | 188/194 |
| 28 | DeepSeek V4.1 Flash (high) · Qwen Code | 0.94× | 0.91–0.96× | 87 | — | — | 58.8% | 180/187 |
| 29 | DeepSeek V4.1 Flash (high) · Copilot CLI | 0.94× | 0.92–0.96× | 85 | — | — | 62.9% | 193/200 |
| 29 | DeepSeek V4.1 Flash (high) · Mistral Vibe | 0.94× | 0.92–0.96× | 82 | — | — | 60.1% | 186/191 |
| 29 | DeepSeek V4.1 Flash (low) · OpenHands SDK | 0.94× | 0.92–0.96× | 91 | — | — | 58.8% | 182/187 |
| 32 | DeepSeek V4.1 Flash (low) · Kimi Code | 0.94× | 0.92–0.96× | 88 | — | — | 62.3% | 192/198 |
| 32 | GLM-5.3 Flash (high) · oh-my-pi | 0.94× | 0.92–0.96× | 81 | — | — | 57.2% | 176/182 |
| 34 | DeepSeek V4.1 Flash (low) · fx | 0.94× | 0.92–0.97× | 85 | — | — | 60.1% | 186/191 |
| 35 | DeepSeek V4.1 Flash (high) · Reasonix | 0.94× | 0.92–0.97× | 80 | — | — | 54.1% | 166/172 |
| 35 | Qwen4-35B-A3B (high) · Cline | 0.94× | 0.92–0.97× | 79 | — | — | 50.3% | 153/160 |
| 37 | DeepSeek V4.1 Flash (high) · OpenHands SDK | 0.95× | 0.93–0.97× | 87 | — | — | 65.4% | 201/208 |
| 38 | DeepSeek V4.1 Flash (low) · Claude Code | 0.95× | 0.92–0.98× | 87 | — | — | 65.1% | 201/207 |
| 39 | DeepSeek V4.1 Flash (high) · Claude Code | 0.95× | 0.93–0.98× | 88 | — | — | 63.8% | 196/203 |
| 39 | GLM-5.3 Flash (high) · Qwen Code | 0.95× | 0.93–0.97× | 82 | — | — | 55.0% | 171/175 |
| 41 | Qwen4-35B-A3B (high) · mini-SWE-agent | 0.95× | 0.93–0.98× | 82 | — | — | 53.1% | 163/169 |
| 42 | DeepSeek V4.1 Flash (low) · Copilot CLI | 0.95× | 0.93–0.98× | 80 | — | — | 56.9% | 175/181 |
| 43 | DeepSeek V4.1 Flash (high) · Codex | 0.96× | 0.93–0.99× | 90 | — | — | 65.4% | 201/208 |
| 44 | DeepSeek V4.1 Flash (high) · Kimi Code | 0.96× | 0.94–0.98× | 93 | — | — | 60.1% | 187/191 |
| 45 | GLM-5.3 Flash (high) · ZCode | 0.96× | 0.94–0.98× | 81 | — | — | 57.9% | 180/184 |
| 46 | DeepSeek V4.1 Flash (high) · oh-my-pi | 0.96× | 0.94–0.99× | 84 | — | — | 56.0% | 175/178 |
| 47 | DeepSeek V4.1 Flash (low) · Antigravity | 0.96× | 0.94–0.98× | 88 | — | — | 64.5% | 198/205 |
| 47 | DeepSeek V4.1 Flash (low) · Grok Build | 0.96× | 0.94–0.98× | 89 | — | — | 64.8% | 202/206 |
| 49 | Qwen4-35B-A3B (high) · pi | 0.96× | 0.94–0.99× | 69 | — | — | 45.6% | 137/145 |
| 50 | DeepSeek V4.1 Flash (low) · OpenClaw | 0.97× | 0.93–1.00× | 86 | — | — | 56.0% | 172/178 |
| 51 | DeepSeek V4.1 Flash (high) · Grok Build | 0.97× | 0.94–1.00× | 89 | — | — | 65.7% | 202/209 |
| 51 | Qwen4-35B-A3B (high) · Codex | 0.97× | 0.94–0.99× | 73 | — | — | 45.3% | 139/144 |
| 53 | DeepSeek V4.1 Flash (low) · Codex | 0.97× | 0.95–1.00× | 89 | — | — | 61.9% | 190/197 |
| 54 | DeepSeek V4.1 Flash (high) · OpenClaw | 0.97× | 0.95–0.99× | 90 | — | — | 63.5% | 197/202 |
| 54 | DeepSeek V4.1 Flash (low) · ZCode | 0.97× | 0.95–1.00× | 87 | — | — | 64.5% | 198/205 |
| 54 | GLM-5.3 Flash (high) · Grok Build | 0.97× | 0.95–0.99× | 85 | — | — | 63.8% | 198/203 |
| 54 | GLM-5.3 Flash (high) · Mistral Vibe | 0.97× | 0.94–1.00× | 84 | — | — | 59.1% | 185/188 |
| 58 | DeepSeek V4.1 Flash (high) · ZCode | 0.97× | 0.95–1.00× | 90 | — | — | 65.1% | 201/207 |
| 59 | GLM-5.3 Flash (high) · OpenHands SDK | 0.97× | 0.94–1.01× | 82 | — | — | 55.7% | 172/177 |
| 60 | DeepSeek V4.1 Flash (high) · OpenCode | 0.98× | 0.96–1.00× | 90 | — | — | 65.1% | 202/207 |
| 60 | GLM-5.3 Flash (high) · Antigravity | 0.98× | 0.95–1.00× | 84 | — | — | 59.1% | 183/188 |
| 62 | GLM-5.3 Flash (high) · Reasonix | 0.98× | 0.96–1.00× | 79 | — | — | 54.1% | 168/172 |
| 63 | DeepSeek V4.1 Flash (high) · Hermes | 0.98× | 0.96–1.00× | 84 | — | — | 61.9% | 190/197 |
| 63 | Qwen4-35B-A3B (high) · Copilot CLI | 0.98× | 0.95–1.01× | 79 | — | — | 47.2% | 145/150 |
| 65 | DeepSeek V4.1 Flash (low) · pi | 0.98× | 0.95–1.01× | 85 | — | — | 61.6% | 190/196 |
| 65 | GLM-5.3 Flash (high) · Cline | 0.98× | 0.96–1.00× | 85 | — | — | 55.7% | 173/177 |
| 67 | DeepSeek V4.1 Flash (high) · Antigravity | 0.98× | 0.95–1.02× | 88 | — | — | 65.7% | 204/209 |
| 68 | GLM-5.3 Flash (high) · Kimi Code | 0.98× | 0.95–1.01× | 87 | — | — | 61.6% | 191/196 |
| 69 | DeepSeek V4.1 Flash (high) · fx | 0.98× | 0.96–1.01× | 85 | — | — | 61.0% | 187/194 |
| 70 | DeepSeek V4.1 Flash (low) · OpenCode | 0.99× | 0.96–1.02× | 85 | — | — | 67.9% | 210/216 |
| 70 | GLM-5.3 Flash (high) · Claude Code | 0.99× | 0.96–1.01× | 82 | — | — | 58.2% | 181/185 |
| 70 | Qwen4-35B-A3B (high) · Qwen Code | 0.99× | 0.96–1.01× | 83 | — | — | 58.2% | 177/185 |
| 73 | GLM-5.3 Flash (high) · Copilot CLI | 0.99× | 0.96–1.02× | 86 | — | — | 59.1% | 182/188 |
| 73 | GLM-5.3 Flash (high) · pi | 0.99× | 0.96–1.02× | 81 | — | — | 59.4% | 187/189 |
| 75 | GLM-5.3 Flash (high) · OpenCode | 0.99× | 0.96–1.01× | 89 | — | — | 60.7% | 187/193 |
| 75 | GLM-5.3 Flash (low) · DeepSeek Harness | 0.99× | 0.97–1.01× | 82 | — | — | 57.5% | 179/183 |
| 77 | Qwen4-35B-A3B (high) · ZCode | 0.99× | 0.96–1.02× | 83 | — | — | 58.2% | 177/185 |
| 78 | Qwen4-35B-A3B (high) · oh-my-pi | 0.99× | 0.97–1.02× | 84 | — | — | 57.5% | 178/183 |
| 79 | Qwen4-35B-A3B (high) · Kimi Code | 0.99× | 0.97–1.02× | 80 | — | — | 51.9% | 156/165 |
| 80 | GLM-5.3 Flash (high) · fx | 1.00× | 0.98–1.02× | 88 | — | — | 61.3% | 188/195 |
| 80 | Qwen4-35B-A3B (high) · OpenClaw | 1.00× | 0.97–1.03× | 84 | — | — | 59.1% | 179/188 |
| 82 | Qwen4-35B-A3B (high) · Hermes | 1.00× | 0.97–1.03× | 81 | — | — | 55.3% | 169/176 |
| 83 | Ripple-65B Preview · Mistral Vibe | 1.01× | 0.96–1.05× | 54 | — | — | 25.5% | 78/81 |
| 84 | DeepSeek V4.1 Flash (high) · DeepSeek Harness | 1.01× | 0.99–1.03× | 90 | — | — | 69.8% | 215/222 |
| 85 | GLM-5.3 Flash (high) · OpenClaw | 1.01× | 0.98–1.04× | 81 | — | — | 58.5% | 181/186 |
| 86 | DeepSeek V4.1 Flash (low) · DeepSeek Harness | 1.01× | 0.97–1.06× | 88 | — | — | 66.0% | 205/210 |
| 86 | GLM-5.3 Flash (high) · Hermes | 1.01× | 0.98–1.05× | 88 | — | — | 58.8% | 184/187 |
| 86 | Qwen4-35B-A3B (high) · Reasonix | 1.01× | 0.99–1.04× | 77 | — | — | 49.7% | 151/158 |
| 86 | Qwen4-35B-A3B (high) · fx | 1.01× | 0.98–1.05× | 83 | — | — | 50.9% | 155/162 |
| 90 | Qwen4-35B-A3B (high) · OpenHands SDK | 1.01× | 0.97–1.06× | 86 | — | — | 58.8% | 182/187 |
| 91 | DeepSeek V4.1 Flash (high) · pi | 1.02× | 0.99–1.05× | 83 | — | — | 63.5% | 194/202 |
| 92 | Qwen4-35B-A3B (high) · Grok Build | 1.03× | 1.00–1.05× | 87 | — | — | 61.0% | 185/194 |
| 93 | Qwen4-35B-A3B (high) · Antigravity | 1.03× | 1.00–1.06× | 79 | — | — | 52.2% | 158/166 |
| 94 | Qwen4-35B-A3B (high) · Claude Code | 1.04× | 1.01–1.07× | 84 | — | — | 61.6% | 188/196 |
| 95 | Qwen4-35B-A3B (high) · OpenCode | 1.04× | 1.00–1.08× | 78 | — | — | 54.1% | 166/172 |
| 96 | GLM-5.3 Flash (low) · mini-SWE-agent | 1.05× | 1.01–1.07× | 83 | — | — | 56.3% | 175/179 |
| 97 | GLM-5.3 Flash (high) · DeepSeek Harness | 1.06× | 1.03–1.09× | 85 | — | — | 63.8% | 200/203 |
| 98 | DeepSeek V4.1 Flash (high) · mini-SWE-agent | 1.06× | 1.03–1.10× | 84 | — | — | 66.7% | 204/212 |
| 99 | DeepSeek V4.1 Flash (low) · mini-SWE-agent | 1.07× | 1.03–1.10× | 87 | — | — | 61.0% | 188/194 |
| 99 | Ripple-65B Preview · Qwen Code | 1.07× | 1.02–1.12× | 62 | — | — | 30.5% | 92/97 |
| 101 | Ripple-65B Preview · fx | 1.07× | 1.04–1.10× | 66 | — | — | 38.4% | 115/122 |
| 102 | Inkling 2 Mini (max) · Codex | 1.07× | 1.03–1.11× | 62 | — | — | 36.2% | 110/115 |
| 103 | Ripple-65B Preview · oh-my-pi | 1.07× | 1.03–1.12× | 67 | — | — | 36.8% | 114/117 |
| 104 | Inkling 2 Mini (max) · Qwen Code | 1.09× | 1.04–1.15× | 31 | — | — | 12.9% | 41/41 |
| 104 | Inkling 2 Mini (max) · ZCode | 1.09× | 1.05–1.13× | 60 | — | — | 33.0% | 101/105 |
| 106 | Inkling 2 Mini (max) · OpenCode | 1.10× | 1.06–1.14× | 66 | — | — | 42.5% | 127/135 |
| 106 | Inkling 2 Mini (max) · Reasonix | 1.10× | 1.05–1.15× | 40 | — | — | 20.1% | 62/64 |
| 106 | Inkling 2 Mini (max) · oh-my-pi | 1.10× | 1.05–1.15× | 62 | — | — | 39.3% | 120/125 |
| 106 | Ripple-65B Preview · Grok Build | 1.10× | 1.07–1.13× | 71 | — | — | 45.6% | 139/145 |
| 110 | Inkling 2 Mini (max) · Claude Code | 1.10× | 1.05–1.15× | 62 | — | — | 33.6% | 101/107 |
| 111 | Inkling 2 Mini (max) · Copilot CLI | 1.10× | 1.07–1.13× | 63 | — | — | 39.9% | 119/127 |
| 111 | Inkling 2 Mini (max) · Kimi Code | 1.10× | 1.07–1.13× | 64 | — | — | 39.6% | 119/126 |
| 113 | Inkling 2 Mini (max) · pi | 1.10× | 1.06–1.14× | 64 | — | — | 38.4% | 117/122 |
| 114 | Inkling 2 Mini (max) · OpenClaw | 1.10× | 1.06–1.15× | 64 | — | — | 39.6% | 121/126 |
| 115 | Inkling 2 Mini (max) · OpenHands SDK | 1.11× | 1.07–1.15× | 49 | — | — | 25.5% | 78/81 |
| 116 | Inkling 2 Mini (max) · Antigravity | 1.11× | 1.07–1.16× | 61 | — | — | 36.2% | 110/115 |
| 117 | Qwen4-35B-A3B (high) · DeepSeek Harness | 1.11× | 1.08–1.15× | 85 | — | — | 61.9% | 190/197 |
| 118 | Inkling 2 Mini (max) · Hermes | 1.11× | 1.07–1.17× | 63 | — | — | 37.1% | 111/118 |
| 119 | Inkling 2 Mini (max) · Grok Build | 1.12× | 1.07–1.16× | 58 | — | — | 37.1% | 115/118 |
| 120 | Ripple-65B Preview · OpenClaw | 1.12× | 1.07–1.17× | 52 | — | — | 24.8% | 76/79 |
| 121 | Ripple-65B Preview · Kimi Code | 1.13× | 1.08–1.18× | 75 | — | — | 49.1% | 149/156 |
| 122 | Inkling 2 Mini (max) · DeepSeek Harness | 1.13× | 1.08–1.19× | 70 | — | — | 45.0% | 136/143 |
| 122 | Ripple-65B Preview · Antigravity | 1.13× | 1.09–1.18× | 74 | — | — | 45.6% | 140/145 |
| 124 | Inkling 2 Mini (max) · mini-SWE-agent | 1.13× | 1.10–1.17× | 62 | — | — | 38.7% | 117/123 |
| 125 | Ripple-65B Preview · Reasonix | 1.14× | 1.09–1.18× | 57 | — | — | 30.5% | 92/97 |
| 126 | Inkling 2 Mini (max) · Cline | 1.14× | 1.10–1.18× | 65 | — | — | 39.6% | 120/126 |
| 126 | Ripple-65B Preview · OpenHands SDK | 1.14× | 1.08–1.19× | 61 | — | — | 26.1% | 79/83 |
| 128 | GLM-5.3 Flash (high) · mini-SWE-agent | 1.14× | 1.11–1.17× | 88 | — | — | 62.6% | 193/199 |
| 129 | Ripple-65B Preview · Cline | 1.14× | 1.10–1.19× | 66 | — | — | 36.8% | 110/117 |
| 130 | Ripple-65B Preview · pi | 1.14× | 1.09–1.20× | 73 | — | — | 44.3% | 133/141 |
| 131 | Ripple-65B Preview · DeepSeek Harness | 1.16× | 1.12–1.20× | 59 | — | — | 37.4% | 114/119 |
| 132 | Ripple-65B Preview · Hermes | 1.16× | 1.11–1.20× | 79 | — | — | 48.1% | 147/153 |
| 133 | Ripple-65B Preview · OpenCode | 1.16× | 1.10–1.23× | 76 | — | — | 46.5% | 141/148 |
| 134 | Ripple-65B Preview · Claude Code | 1.17× | 1.10–1.24× | 64 | — | — | 38.7% | 117/123 |
| 135 | Ripple-65B Preview · Codex | 1.21× | 1.17–1.26× | 77 | — | — | 47.8% | 145/152 |
| 136 | Ripple-65B Preview · Copilot CLI | 1.22× | 1.16–1.29× | 76 | — | — | 48.1% | 147/153 |
| 137 | Ripple-65B Preview · mini-SWE-agent | 1.41× | 1.32–1.49× | 55 | — | — | 32.1% | 95/102 |
| — | Inkling 2 Mini (max) · Mistral Vibe | — | — | — | — | — | 0.0% | 0/0 |
| — | Inkling 2 Mini (max) · fx | 1.01× | — | 11 | — | — | 3.8% | 12/12 |
| — | Ripple-65B Preview · ZCode | 0.90× | — | 1 | — | — | 42.1% | 1/134 |

Averaged over its ranked setups, each harness's ratio: Mistral Vibe 0.94×, Qwen Code 0.98×, ZCode 0.98×, oh-my-pi 0.99×, Codex 0.99×, fx 0.99×, Cline 0.99×, Reasonix 1.00×, OpenHands SDK 1.00×, Kimi Code 1.00×, Grok Build 1.01×, Copilot CLI 1.01×, pi 1.01×, OpenClaw 1.01×, Hermes 1.01×, Antigravity 1.02×, Claude Code 1.02×, OpenCode 1.02×, DeepSeek Harness 1.07×, mini-SWE-agent 1.12×. Individual setups move further between low and high effort.

## Caveats

- **Five models, all small or open-weight.** The harness order may differ for frontier models.
- **Solve rates differ across setups.** Ratios compare only shared solved tasks, but a setup that solves few tasks is compared on the easier ones.
- **Outcomes are the leaderboard's,** not rerun here. Its board can change: rebuild trials.json from a newer `results/` release to refresh.

## Reproduce

```sh
B=https://huggingface.co/buckets/harness-hub/harness-leaderboard/resolve/results
curl -LO $B/trials.csv.gz && curl -LO $B/index.json   # release 0.1.16 (later releases replace these files)
python examples/benchmark-discovery/hlb-results-trials.py trials.csv.gz index.json 420135ef7f6c \
  examples/hlb-deepswe/trials.json --skip-model RecursiveSI/flint
git clone https://github.com/datacurve-ai/deep-swe && git -C deep-swe checkout 0b9fabbb63b9104d678fe965e1632f2dd9eaa2ea
for lang in python javascript typescript go; do   # Go needs pip install '.[languages]'; run from a clean checkout
  python -m parsimony.hlb dataset deep-swe --trials examples/hlb-deepswe/trials.json --language $lang --output deepswe-$lang.jsonl
  python -m parsimony.hlb analyze SETUP --trials examples/hlb-deepswe/trials.json --dataset deepswe-$lang.jsonl --output SETUP.jsonl  # per setup
  python -m parsimony.release freeze deepswe-$lang.jsonl --name hlb-deepswe-v1.1-$lang-N --analyzer-commit COMMIT --output population.json
  python -m parsimony.deepswe panel *_*.jsonl* --name hlb-deepswe-v1.1-$lang-140-pooled-80-20 --output score-panel.json
  python -m parsimony.release audit population.json *_*.jsonl* --dataset deepswe-$lang.jsonl --output coverage.json
  python -m parsimony.scoring score score-panel.json *_*.jsonl* --output scores.json
  python -m parsimony.stability score-panel.json *_*.jsonl* --output sensitivity.json --report sensitivity.md
done
```

Pinned inputs: Space commit `420135ef7f6c` (board version 0.1.16, read 2026-12-09), `results/trials.csv.gz` SHA256 `dca5b44b4846599c1954dd9cd61b83a192295c67585b2682f3d70332ccdf7166`, [trials.json](trials.json.gz) SHA256 `f77fee03f6412d2ce2c2d637d6d4d8ab81119f2a8a6f4ee78b6f8665ed87ae32`, DeepSWE tasks at `0b9fabbb63b9104d678fe965e1632f2dd9eaa2ea`, analyzer `0.11.0-beta` at commit `635dfc1`, Python 3.14.7. Raw patches stay in the bucket.
