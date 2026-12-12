# DeepSWE, harness comparison: Python (33 tasks × 3 attempts, 140 setups)

The Python tasks of the [harness comparison](../hlb-deepswe/README.md): GLM-5.3 Flash and DeepSeek V4.1 Flash at low and high effort, Ripple-65B Preview, Inkling 2 Mini (max) and Qwen4-35B-A3B (high), each in twenty coding-agent harnesses, from Joel Niklaus's Harness Leaderboard (v0.1.16). Method, sources, caveats and reproduction are in that README; this folder is the Python board ([page](../../site/harnesses-python.html)).

- Dataset (items with reference solutions) SHA256 `faa57641002ef71ea2fb114a8e31b877cea62cf27b268c63845cb0f52791cc2d`; analyzer `0.11.0-beta`, commit `635dfc1`, Python 3.14.8.
- SHA256: [population.json](population.json) `d1af3170…`, [score-panel.json](score-panel.json.gz) `580c7fb4…`, [scores.json](scores.json.gz) `723cb319…`, [coverage.json](coverage.json.gz) `3cba2455…`, [sensitivity.json](sensitivity.json.gz) `d8b76b47…`.

## Archived peer ranking (same tasks)

The table compares setups with peers. The current website ranks against the human fix.

| Rank | Model | Vs. others, same tasks | 95% range | Tasks | Net units, solved (mean) | Net units, all measured (mean) | Solved | Measured |
|---:|---|---:|---|---:|---:|---:|---:|---:|
| 1 | GLM-5.3 Flash (low) · Codex | 0.84× | 0.78–0.89× | 19 | +1,416.6 | +1,337.2 | 30.3% | 29/30 |
| 2 | GLM-5.3 Flash (low) · Qwen Code | 0.86× | 0.82–0.90× | 26 | +1,423.6 | +1,382.5 | 45.5% | 45/45 |
| 3 | GLM-5.3 Flash (high) · Codex | 0.87× | 0.81–0.92× | 18 | +1,409.9 | +1,438.7 | 32.3% | 30/32 |
| 4 | GLM-5.3 Flash (low) · Grok Build | 0.87× | 0.82–0.91× | 29 | +1,472.2 | +1,439.6 | 52.5% | 52/52 |
| 5 | GLM-5.3 Flash (low) · OpenHands SDK | 0.88× | 0.83–0.93× | 24 | +1,431.8 | +1,383.6 | 50.5% | 49/50 |
| 6 | DeepSeek V4.1 Flash (low) · Cline | 0.88× | 0.84–0.93× | 26 | +1,491.9 | +1,471.8 | 57.6% | 55/57 |
| 6 | GLM-5.3 Flash (low) · Copilot CLI | 0.88× | 0.84–0.92× | 27 | +1,386.5 | +1,454.2 | 51.5% | 50/51 |
| 8 | GLM-5.3 Flash (low) · Mistral Vibe | 0.89× | 0.84–0.93× | 25 | +1,423.2 | +1,458.4 | 50.5% | 48/50 |
| 9 | GLM-5.3 Flash (low) · pi | 0.89× | 0.85–0.93× | 29 | +1,428.1 | +1,459.4 | 56.6% | 55/56 |
| 10 | GLM-5.3 Flash (low) · Cline | 0.89× | 0.87–0.93× | 25 | +1,542.0 | +1,282.4 | 43.4% | 42/43 |
| 11 | GLM-5.3 Flash (low) · fx | 0.90× | 0.86–0.94× | 25 | +1,436.9 | +1,477.1 | 51.5% | 51/51 |
| 12 | GLM-5.3 Flash (low) · Kimi Code | 0.90× | 0.86–0.94× | 27 | +1,543.1 | +1,436.6 | 54.5% | 52/54 |
| 12 | Qwen4-35B-A3B (high) · Mistral Vibe | 0.90× | 0.86–0.95× | 23 | +1,467.2 | +1,265.8 | 47.5% | 45/47 |
| 14 | GLM-5.3 Flash (low) · Hermes | 0.90× | 0.85–0.95× | 24 | +1,462.7 | +1,502.6 | 50.5% | 48/50 |
| 15 | GLM-5.3 Flash (low) · Reasonix | 0.90× | 0.84–0.98× | 25 | +1,512.3 | +1,469.4 | 42.4% | 42/42 |
| 16 | DeepSeek V4.1 Flash (low) · Mistral Vibe | 0.91× | 0.87–0.95× | 27 | +1,433.8 | +1,490.7 | 60.6% | 59/60 |
| 17 | DeepSeek V4.1 Flash (low) · Qwen Code | 0.91× | 0.87–0.95× | 28 | +1,470.3 | +1,456.5 | 61.6% | 59/61 |
| 17 | GLM-5.3 Flash (low) · Claude Code | 0.91× | 0.86–0.96× | 25 | +1,591.6 | +1,491.2 | 55.6% | 55/55 |
| 19 | GLM-5.3 Flash (low) · OpenClaw | 0.91× | 0.88–0.94× | 25 | +1,459.0 | +1,482.6 | 52.5% | 51/52 |
| 19 | GLM-5.3 Flash (low) · oh-my-pi | 0.91× | 0.85–0.98× | 23 | +1,401.4 | +1,439.8 | 43.4% | 42/43 |
| 21 | GLM-5.3 Flash (low) · ZCode | 0.92× | 0.87–0.95× | 26 | +1,415.7 | +1,490.4 | 55.6% | 54/55 |
| 22 | Qwen4-35B-A3B (high) · Cline | 0.92× | 0.88–0.96× | 25 | +1,526.1 | +1,537.5 | 48.5% | 45/48 |
| 23 | DeepSeek V4.1 Flash (low) · Reasonix | 0.92× | 0.86–0.98× | 25 | +1,445.1 | +1,492.5 | 49.5% | 46/49 |
| 24 | DeepSeek V4.1 Flash (high) · Kimi Code | 0.93× | 0.88–0.97× | 29 | +1,471.2 | +1,548.6 | 61.6% | 59/61 |
| 24 | GLM-5.3 Flash (low) · Antigravity | 0.93× | 0.89–0.97× | 24 | +1,618.6 | +1,491.3 | 44.4% | 43/44 |
| 26 | DeepSeek V4.1 Flash (high) · Qwen Code | 0.93× | 0.89–0.96× | 27 | +1,481.2 | +1,527.1 | 58.6% | 55/58 |
| 27 | GLM-5.3 Flash (low) · OpenCode | 0.93× | 0.89–0.97× | 25 | +1,476.3 | +1,431.4 | 53.5% | 51/53 |
| 28 | Qwen4-35B-A3B (high) · mini-SWE-agent | 0.93× | 0.89–0.97× | 24 | +1,471.2 | +1,547.6 | 45.5% | 43/45 |
| 29 | DeepSeek V4.1 Flash (low) · OpenHands SDK | 0.93× | 0.90–0.97× | 27 | +1,575.0 | +1,406.8 | 50.5% | 49/50 |
| 30 | DeepSeek V4.1 Flash (high) · Cline | 0.94× | 0.90–0.98× | 25 | +1,554.2 | +1,459.6 | 61.6% | 60/61 |
| 31 | DeepSeek V4.1 Flash (high) · Reasonix | 0.94× | 0.90–0.97× | 25 | +1,468.0 | +1,534.2 | 52.5% | 49/52 |
| 31 | DeepSeek V4.1 Flash (low) · Hermes | 0.94× | 0.90–0.97× | 26 | +1,604.7 | +1,547.4 | 57.6% | 54/57 |
| 33 | DeepSeek V4.1 Flash (low) · Copilot CLI | 0.94× | 0.90–0.99× | 23 | +1,523.7 | +1,518.9 | 56.6% | 53/56 |
| 34 | DeepSeek V4.1 Flash (high) · Mistral Vibe | 0.94× | 0.91–0.97× | 26 | +1,553.3 | +1,526.6 | 61.6% | 59/61 |
| 34 | DeepSeek V4.1 Flash (high) · oh-my-pi | 0.94× | 0.90–1.00× | 28 | +1,448.4 | +1,542.3 | 51.5% | 50/51 |
| 36 | GLM-5.3 Flash (high) · oh-my-pi | 0.95× | 0.91–0.98× | 27 | +1,500.0 | +1,533.9 | 59.6% | 58/59 |
| 37 | DeepSeek V4.1 Flash (high) · Codex | 0.95× | 0.90–0.99× | 28 | +1,530.4 | +1,548.1 | 65.7% | 61/65 |
| 37 | DeepSeek V4.1 Flash (high) · Grok Build | 0.95× | 0.91–0.99× | 29 | +1,603.1 | +1,598.1 | 60.6% | 58/60 |
| 39 | GLM-5.3 Flash (high) · Qwen Code | 0.95× | 0.92–0.97× | 28 | +1,527.5 | +1,533.9 | 60.6% | 59/60 |
| 40 | GLM-5.3 Flash (high) · ZCode | 0.95× | 0.91–1.00× | 28 | +1,552.0 | +1,578.4 | 58.6% | 58/58 |
| 41 | DeepSeek V4.1 Flash (high) · OpenHands SDK | 0.95× | 0.91–0.99× | 26 | +1,583.4 | +1,542.6 | 63.6% | 60/63 |
| 42 | Qwen4-35B-A3B (high) · pi | 0.95× | 0.92–0.99× | 20 | +1,625.9 | +1,491.0 | 37.4% | 34/37 |
| 43 | DeepSeek V4.1 Flash (low) · fx | 0.96× | 0.91–0.99× | 26 | +1,632.1 | +1,580.0 | 58.6% | 57/58 |
| 44 | GLM-5.3 Flash (high) · Hermes | 0.96× | 0.92–1.00× | 26 | +1,608.0 | +1,604.0 | 53.5% | 53/53 |
| 45 | DeepSeek V4.1 Flash (high) · Antigravity | 0.96× | 0.92–0.99× | 26 | +1,589.8 | +1,626.2 | 63.6% | 62/63 |
| 46 | DeepSeek V4.1 Flash (high) · Copilot CLI | 0.96× | 0.93–0.98× | 28 | +1,690.6 | +1,575.1 | 64.6% | 62/64 |
| 47 | DeepSeek V4.1 Flash (high) · OpenCode | 0.96× | 0.91–1.01× | 27 | +1,548.6 | +1,646.7 | 55.6% | 53/55 |
| 47 | DeepSeek V4.1 Flash (low) · Claude Code | 0.96× | 0.92–1.02× | 27 | +1,599.2 | +1,565.3 | 66.7% | 64/66 |
| 47 | DeepSeek V4.1 Flash (low) · Kimi Code | 0.96× | 0.92–1.01× | 26 | +1,619.8 | +1,547.3 | 62.6% | 60/62 |
| 47 | GLM-5.3 Flash (high) · Kimi Code | 0.96× | 0.92–1.01× | 29 | +1,482.1 | +1,587.0 | 63.6% | 61/63 |
| 51 | GLM-5.3 Flash (high) · Mistral Vibe | 0.97× | 0.91–1.03× | 27 | +1,511.7 | +1,614.9 | 57.6% | 57/57 |
| 52 | DeepSeek V4.1 Flash (high) · Claude Code | 0.97× | 0.94–1.00× | 28 | +1,635.6 | +1,590.2 | 68.7% | 67/68 |
| 52 | GLM-5.3 Flash (high) · Grok Build | 0.97× | 0.93–1.01× | 29 | +1,552.5 | +1,613.1 | 69.7% | 68/69 |
| 54 | DeepSeek V4.1 Flash (high) · OpenClaw | 0.97× | 0.93–1.01× | 27 | +1,623.0 | +1,606.4 | 61.6% | 58/61 |
| 55 | DeepSeek V4.1 Flash (low) · oh-my-pi | 0.97× | 0.91–1.03× | 26 | +1,554.1 | +1,549.0 | 54.5% | 52/54 |
| 56 | DeepSeek V4.1 Flash (high) · ZCode | 0.97× | 0.93–1.02× | 30 | +1,618.2 | +1,592.2 | 67.7% | 64/67 |
| 57 | Qwen4-35B-A3B (high) · Copilot CLI | 0.97× | 0.94–1.02× | 23 | +1,560.4 | +1,381.7 | 43.4% | 41/43 |
| 58 | Qwen4-35B-A3B (high) · Qwen Code | 0.97× | 0.93–1.02× | 25 | +1,553.1 | +1,541.1 | 55.6% | 52/55 |
| 59 | DeepSeek V4.1 Flash (low) · Grok Build | 0.98× | 0.95–1.01× | 27 | +1,631.1 | +1,655.2 | 64.6% | 63/64 |
| 60 | GLM-5.3 Flash (high) · Antigravity | 0.98× | 0.93–1.03× | 28 | +1,603.9 | +1,613.9 | 64.6% | 63/64 |
| 61 | DeepSeek V4.1 Flash (low) · OpenClaw | 0.98× | 0.92–1.05× | 25 | +1,503.1 | +1,566.5 | 51.5% | 48/51 |
| 62 | DeepSeek V4.1 Flash (low) · Antigravity | 0.98× | 0.95–1.02× | 30 | +1,586.8 | +1,559.5 | 70.7% | 68/70 |
| 62 | GLM-5.3 Flash (high) · Copilot CLI | 0.98× | 0.93–1.05× | 28 | +1,597.1 | +1,608.6 | 60.6% | 60/60 |
| 64 | GLM-5.3 Flash (high) · Reasonix | 0.98× | 0.94–1.02× | 29 | +1,562.5 | +1,558.8 | 54.5% | 54/54 |
| 65 | GLM-5.3 Flash (high) · fx | 0.98× | 0.95–1.01× | 29 | +1,595.7 | +1,561.1 | 67.7% | 66/67 |
| 65 | Qwen4-35B-A3B (high) · ZCode | 0.98× | 0.94–1.03× | 25 | +1,638.0 | +1,487.4 | 58.6% | 55/58 |
| 67 | DeepSeek V4.1 Flash (high) · Hermes | 0.98× | 0.94–1.03× | 27 | +1,675.5 | +1,606.9 | 58.6% | 55/58 |
| 67 | DeepSeek V4.1 Flash (low) · ZCode | 0.98× | 0.95–1.03× | 27 | +1,606.4 | +1,651.7 | 62.6% | 60/62 |
| 69 | GLM-5.3 Flash (high) · OpenCode | 0.99× | 0.94–1.04× | 28 | +1,582.4 | +1,630.5 | 62.6% | 61/62 |
| 70 | DeepSeek V4.1 Flash (high) · fx | 0.99× | 0.96–1.01× | 26 | +1,664.9 | +1,671.2 | 60.6% | 57/60 |
| 71 | Qwen4-35B-A3B (high) · Reasonix | 0.99× | 0.96–1.03× | 22 | +1,678.6 | +1,602.1 | 44.4% | 41/44 |
| 72 | Qwen4-35B-A3B (high) · Kimi Code | 1.00× | 0.94–1.05× | 27 | +1,707.9 | +1,539.4 | 53.5% | 50/53 |
| 73 | DeepSeek V4.1 Flash (low) · Codex | 1.00× | 0.96–1.03× | 27 | +1,547.3 | +1,590.8 | 55.6% | 53/55 |
| 73 | DeepSeek V4.1 Flash (low) · OpenCode | 1.00× | 0.96–1.03× | 27 | +1,586.9 | +1,589.8 | 62.6% | 60/62 |
| 75 | DeepSeek V4.1 Flash (low) · pi | 1.00× | 0.94–1.06× | 23 | +1,646.7 | +1,489.9 | 52.5% | 51/52 |
| 75 | GLM-5.3 Flash (high) · Claude Code | 1.00× | 0.95–1.05× | 27 | +1,563.7 | +1,609.1 | 65.7% | 64/65 |
| 75 | GLM-5.3 Flash (high) · OpenHands SDK | 1.00× | 0.94–1.08× | 23 | +1,655.2 | +1,381.2 | 53.5% | 52/53 |
| 78 | Qwen4-35B-A3B (high) · Codex | 1.00× | 0.95–1.05× | 21 | +1,625.2 | +1,564.9 | 43.4% | 42/43 |
| 79 | GLM-5.3 Flash (high) · pi | 1.00× | 0.95–1.06× | 27 | +1,589.9 | +1,581.4 | 62.6% | 62/62 |
| 80 | DeepSeek V4.1 Flash (low) · DeepSeek Harness | 1.01× | 0.97–1.05× | 25 | +1,669.4 | +1,672.0 | 53.5% | 52/53 |
| 80 | GLM-5.3 Flash (high) · OpenClaw | 1.01× | 0.95–1.07× | 28 | +1,598.8 | +1,657.3 | 62.6% | 61/62 |
| 82 | GLM-5.3 Flash (high) · Cline | 1.01× | 0.98–1.04× | 29 | +1,628.7 | +1,484.9 | 57.6% | 56/57 |
| 83 | Inkling 2 Mini (max) · ZCode | 1.01× | 0.97–1.04× | 16 | +1,697.2 | +1,512.5 | 26.3% | 25/26 |
| 84 | Qwen4-35B-A3B (high) · fx | 1.01× | 0.95–1.08× | 27 | +1,622.5 | +1,435.6 | 55.6% | 52/55 |
| 84 | Qwen4-35B-A3B (high) · oh-my-pi | 1.01× | 0.96–1.07× | 24 | +1,705.3 | +1,606.2 | 59.6% | 57/59 |
| 86 | GLM-5.3 Flash (low) · DeepSeek Harness | 1.01× | 0.98–1.05× | 27 | +1,713.3 | +1,635.0 | 55.6% | 55/55 |
| 87 | DeepSeek V4.1 Flash (high) · pi | 1.01× | 0.97–1.07× | 23 | +1,709.4 | +1,565.7 | 54.5% | 52/54 |
| 88 | Qwen4-35B-A3B (high) · OpenClaw | 1.02× | 0.97–1.07× | 27 | +1,733.2 | +1,687.3 | 61.6% | 58/61 |
| 89 | Qwen4-35B-A3B (high) · OpenHands SDK | 1.02× | 0.97–1.08× | 28 | +1,687.3 | +1,696.7 | 63.6% | 61/63 |
| 90 | DeepSeek V4.1 Flash (high) · DeepSeek Harness | 1.03× | 0.98–1.07× | 28 | +1,696.0 | +1,726.5 | 66.7% | 63/66 |
| 91 | Qwen4-35B-A3B (high) · Grok Build | 1.03× | 1.00–1.06× | 27 | +1,733.9 | +1,707.1 | 58.6% | 54/58 |
| 92 | Qwen4-35B-A3B (high) · Hermes | 1.03× | 0.99–1.07× | 23 | +1,661.7 | +1,625.2 | 50.5% | 47/50 |
| 93 | Qwen4-35B-A3B (high) · Antigravity | 1.04× | 1.00–1.09× | 25 | +1,723.8 | +1,675.2 | 53.5% | 50/53 |
| 94 | Qwen4-35B-A3B (high) · Claude Code | 1.05× | 1.01–1.08× | 26 | +1,714.4 | +1,697.8 | 56.6% | 53/56 |
| 95 | Ripple-65B Preview · oh-my-pi | 1.05× | 0.97–1.14× | 19 | +1,787.4 | +1,701.6 | 37.4% | 35/37 |
| 96 | Ripple-65B Preview · Mistral Vibe | 1.05× | 0.97–1.14× | 16 | +1,824.4 | +1,141.3 | 27.3% | 26/27 |
| 97 | Qwen4-35B-A3B (high) · OpenCode | 1.05× | 1.02–1.10× | 23 | +1,654.8 | +1,480.8 | 58.6% | 56/58 |
| 98 | Inkling 2 Mini (max) · Codex | 1.06× | 1.00–1.14× | 18 | +1,534.2 | +1,727.6 | 30.3% | 29/30 |
| 99 | Inkling 2 Mini (max) · Copilot CLI | 1.06× | 0.99–1.13× | 20 | +1,811.0 | +1,793.6 | 38.4% | 35/38 |
| 100 | Inkling 2 Mini (max) · Claude Code | 1.06× | 1.00–1.12× | 17 | +1,761.3 | +1,588.0 | 33.3% | 31/33 |
| 101 | GLM-5.3 Flash (high) · DeepSeek Harness | 1.07× | 1.02–1.13× | 29 | +1,726.1 | +1,783.6 | 71.7% | 71/71 |
| 101 | GLM-5.3 Flash (low) · mini-SWE-agent | 1.07× | 1.01–1.13× | 27 | +1,763.5 | +1,771.0 | 62.6% | 62/62 |
| 103 | DeepSeek V4.1 Flash (high) · mini-SWE-agent | 1.07× | 1.01–1.13× | 25 | +1,769.8 | +1,813.5 | 67.7% | 65/67 |
| 103 | Inkling 2 Mini (max) · Hermes | 1.07× | 1.00–1.19× | 17 | +1,764.8 | +1,727.4 | 30.3% | 28/30 |
| 105 | DeepSeek V4.1 Flash (low) · mini-SWE-agent | 1.08× | 1.02–1.15× | 26 | +1,809.6 | +1,790.7 | 55.6% | 54/55 |
| 105 | Inkling 2 Mini (max) · oh-my-pi | 1.08× | 1.01–1.16× | 17 | +1,593.9 | +1,594.7 | 34.3% | 32/34 |
| 107 | Inkling 2 Mini (max) · Grok Build | 1.09× | 1.04–1.14× | 17 | +1,710.4 | +1,784.6 | 33.3% | 32/33 |
| 107 | Inkling 2 Mini (max) · mini-SWE-agent | 1.09× | 1.05–1.13× | 16 | +1,692.0 | +1,853.8 | 27.3% | 26/27 |
| 109 | Ripple-65B Preview · OpenCode | 1.09× | 1.04–1.16× | 24 | +1,884.8 | +1,823.0 | 45.5% | 43/45 |
| 110 | Ripple-65B Preview · OpenClaw | 1.09× | 1.02–1.18× | 22 | +1,821.1 | +1,136.5 | 28.3% | 27/28 |
| 111 | Ripple-65B Preview · fx | 1.10× | 1.05–1.16× | 20 | +1,759.6 | +1,603.9 | 40.4% | 37/40 |
| 112 | Inkling 2 Mini (max) · Kimi Code | 1.10× | 1.03–1.17× | 16 | +1,862.9 | +1,635.5 | 30.3% | 28/30 |
| 113 | Inkling 2 Mini (max) · pi | 1.10× | 1.06–1.14× | 18 | +1,587.9 | +1,611.6 | 35.4% | 34/35 |
| 114 | Ripple-65B Preview · Qwen Code | 1.11× | 1.04–1.20× | 20 | +1,823.4 | +1,533.6 | 31.3% | 28/31 |
| 115 | Qwen4-35B-A3B (high) · DeepSeek Harness | 1.11× | 1.05–1.16× | 27 | +1,885.1 | +1,760.3 | 62.6% | 59/62 |
| 116 | Inkling 2 Mini (max) · OpenCode | 1.12× | 1.05–1.21× | 19 | +1,665.1 | +1,810.6 | 37.4% | 34/37 |
| 116 | Ripple-65B Preview · Reasonix | 1.12× | 1.05–1.20× | 19 | +2,032.1 | +1,489.6 | 31.3% | 29/31 |
| 118 | Inkling 2 Mini (max) · OpenClaw | 1.12× | 1.06–1.20× | 18 | +1,561.4 | +1,740.9 | 30.3% | 28/30 |
| 119 | Ripple-65B Preview · Grok Build | 1.12× | 1.08–1.17× | 21 | +2,000.1 | +1,852.5 | 45.5% | 42/45 |
| 120 | Ripple-65B Preview · Antigravity | 1.13× | 1.06–1.19× | 19 | +1,917.1 | +1,914.1 | 43.4% | 41/43 |
| 121 | Ripple-65B Preview · DeepSeek Harness | 1.13× | 1.06–1.21× | 18 | +1,996.8 | +1,240.3 | 36.4% | 34/36 |
| 122 | Ripple-65B Preview · Kimi Code | 1.14× | 1.08–1.20× | 23 | +1,827.1 | +1,777.6 | 49.5% | 47/49 |
| 123 | Ripple-65B Preview · pi | 1.14× | 1.07–1.22× | 22 | +1,817.1 | +1,610.8 | 46.5% | 43/46 |
| 124 | Inkling 2 Mini (max) · DeepSeek Harness | 1.15× | 1.07–1.26× | 20 | +1,804.1 | +1,789.6 | 41.4% | 39/41 |
| 125 | Ripple-65B Preview · OpenHands SDK | 1.16× | 1.09–1.23× | 19 | +1,885.6 | +983.5 | 28.3% | 26/28 |
| 126 | Inkling 2 Mini (max) · Cline | 1.16× | 1.08–1.25× | 17 | +1,690.5 | +1,788.1 | 33.3% | 32/33 |
| 127 | Inkling 2 Mini (max) · Antigravity | 1.16× | 1.07–1.26× | 17 | +1,938.8 | +1,794.6 | 27.3% | 26/27 |
| 127 | Ripple-65B Preview · Cline | 1.16× | 1.08–1.25× | 19 | +1,984.7 | +1,505.4 | 34.3% | 32/34 |
| 129 | Ripple-65B Preview · Hermes | 1.18× | 1.12–1.26× | 23 | +1,873.5 | +1,977.4 | 51.5% | 49/51 |
| 130 | GLM-5.3 Flash (high) · mini-SWE-agent | 1.20× | 1.14–1.25× | 27 | +1,943.0 | +1,938.9 | 64.6% | 61/64 |
| 131 | Ripple-65B Preview · Claude Code | 1.21× | 1.12–1.33× | 21 | +1,964.2 | +1,898.1 | 44.4% | 42/44 |
| 132 | Ripple-65B Preview · Codex | 1.22× | 1.16–1.29× | 24 | +2,041.3 | +1,908.2 | 48.5% | 46/48 |
| 132 | Ripple-65B Preview · Copilot CLI | 1.22× | 1.15–1.30× | 24 | +2,168.6 | +1,966.0 | 50.5% | 47/50 |
| 134 | Ripple-65B Preview · mini-SWE-agent | 1.50× | 1.33–1.70× | 19 | +2,684.3 | +1,547.8 | 31.3% | 29/31 |
| — | Inkling 2 Mini (max) · Mistral Vibe | — | — | — | — | +0.0 | 0.0% | 0/0 |
| — | Inkling 2 Mini (max) · OpenHands SDK | 1.11× | — | 14 | +1,514.1 | +1,383.5 | 25.3% | 24/25 |
| — | Inkling 2 Mini (max) · Qwen Code | 1.13× | — | 9 | +1,857.2 | +743.5 | 10.1% | 10/10 |
| — | Inkling 2 Mini (max) · Reasonix | 1.09× | — | 9 | +1,426.1 | +1,155.6 | 16.2% | 14/16 |
| — | Inkling 2 Mini (max) · fx | 0.96× | — | 3 | +1,745.0 | +259.7 | 3.0% | 3/3 |
| — | Ripple-65B Preview · ZCode | — | — | — | — | +1,747.0 | 32.3% | 0/32 |
