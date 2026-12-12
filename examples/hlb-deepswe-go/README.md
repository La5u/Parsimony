# DeepSWE, harness comparison: Go (33 tasks × 3 attempts, 140 setups)

The Go tasks of the [harness comparison](../hlb-deepswe/README.md): GLM-5.3 Flash and DeepSeek V4.1 Flash at low and high effort, Ripple-65B Preview, Inkling 2 Mini (max) and Qwen4-35B-A3B (high), each in twenty coding-agent harnesses, from Joel Niklaus's Harness Leaderboard (v0.1.16). Method, sources, caveats and reproduction are in that README; this folder is the Go board ([page](../../site/harnesses-go.html)).

- Dataset (items with reference solutions) SHA256 `8f4416a8e8dfea22bfcf9258bb9bcb401f3f7a9bc3f14ca9ce5b79915cf74769`; analyzer `0.11.0-beta`, commit `635dfc1`, Python 3.14.8.
- SHA256: [population.json](population.json) `aa4634db…`, [score-panel.json](score-panel.json.gz) `d755ee3e…`, [scores.json](scores.json.gz) `952d42cd…`, [coverage.json](coverage.json.gz) `aba83aee…`, [sensitivity.json](sensitivity.json.gz) `0e24b1eb…`.

## Archived peer ranking (same tasks)

The table compares setups with peers. The current website ranks against the human fix.

| Rank | Model | Vs. others, same tasks | 95% range | Tasks | Net units, solved (mean) | Net units, all measured (mean) | Solved | Measured |
|---:|---|---:|---|---:|---:|---:|---:|---:|
| 1 | GLM-5.3 Flash (low) · Codex | 0.86× | 0.80–0.95× | 19 | +2,721.4 | +2,772.3 | 28.3% | 28/28 |
| 2 | GLM-5.3 Flash (low) · oh-my-pi | 0.89× | 0.84–0.93× | 25 | +2,990.4 | +2,778.9 | 45.5% | 45/45 |
| 3 | GLM-5.3 Flash (low) · ZCode | 0.89× | 0.85–0.93× | 27 | +2,782.7 | +2,835.4 | 53.5% | 53/53 |
| 4 | Qwen4-35B-A3B (high) · Mistral Vibe | 0.89× | 0.86–0.92× | 24 | +2,884.8 | +2,299.6 | 60.6% | 60/60 |
| 5 | DeepSeek V4.1 Flash (low) · Mistral Vibe | 0.90× | 0.86–0.93× | 28 | +2,834.6 | +2,815.0 | 58.6% | 58/58 |
| 6 | GLM-5.3 Flash (low) · OpenHands SDK | 0.90× | 0.86–0.94× | 27 | +3,134.2 | +2,759.0 | 48.5% | 48/48 |
| 7 | DeepSeek V4.1 Flash (low) · Cline | 0.91× | 0.87–0.95× | 27 | +3,023.8 | +2,817.3 | 64.6% | 64/64 |
| 7 | GLM-5.3 Flash (high) · oh-my-pi | 0.91× | 0.87–0.93× | 29 | +3,098.6 | +2,865.6 | 63.6% | 63/63 |
| 9 | GLM-5.3 Flash (low) · Cline | 0.91× | 0.87–0.95× | 26 | +3,048.2 | +2,491.9 | 47.5% | 47/47 |
| 10 | GLM-5.3 Flash (low) · Hermes | 0.91× | 0.87–0.95× | 29 | +3,147.4 | +2,842.4 | 58.6% | 58/58 |
| 11 | GLM-5.3 Flash (low) · Grok Build | 0.91× | 0.88–0.94× | 28 | +3,133.4 | +2,858.8 | 59.6% | 59/59 |
| 11 | GLM-5.3 Flash (low) · Kimi Code | 0.91× | 0.88–0.94× | 27 | +2,933.7 | +2,869.6 | 56.6% | 56/56 |
| 11 | GLM-5.3 Flash (low) · OpenCode | 0.91× | 0.88–0.95× | 28 | +3,172.2 | +2,797.4 | 60.6% | 60/60 |
| 11 | GLM-5.3 Flash (low) · pi | 0.91× | 0.87–0.95× | 25 | +3,120.7 | +2,734.6 | 50.5% | 50/50 |
| 15 | GLM-5.3 Flash (low) · Copilot CLI | 0.92× | 0.88–0.95× | 28 | +3,161.7 | +2,877.7 | 52.5% | 52/52 |
| 16 | DeepSeek V4.1 Flash (high) · Copilot CLI | 0.92× | 0.88–0.95× | 28 | +2,854.4 | +2,869.8 | 64.6% | 64/64 |
| 17 | GLM-5.3 Flash (low) · OpenClaw | 0.92× | 0.89–0.94× | 29 | +3,087.5 | +2,911.9 | 57.6% | 57/57 |
| 18 | DeepSeek V4.1 Flash (high) · Mistral Vibe | 0.92× | 0.87–0.96× | 27 | +2,979.3 | +2,883.3 | 62.6% | 62/62 |
| 18 | DeepSeek V4.1 Flash (low) · Hermes | 0.92× | 0.88–0.96× | 27 | +3,067.8 | +2,857.0 | 60.6% | 60/60 |
| 18 | DeepSeek V4.1 Flash (low) · Qwen Code | 0.92× | 0.89–0.96× | 29 | +2,987.5 | +2,875.5 | 66.7% | 66/66 |
| 21 | DeepSeek V4.1 Flash (high) · Codex | 0.92× | 0.87–0.97× | 29 | +3,044.2 | +2,891.3 | 69.7% | 69/69 |
| 21 | GLM-5.3 Flash (low) · Antigravity | 0.92× | 0.89–0.95× | 29 | +3,085.9 | +2,841.1 | 55.6% | 55/55 |
| 23 | GLM-5.3 Flash (low) · Qwen Code | 0.92× | 0.87–0.97× | 26 | +2,916.6 | +2,750.6 | 52.5% | 52/52 |
| 24 | DeepSeek V4.1 Flash (low) · OpenClaw | 0.92× | 0.89–0.96× | 29 | +2,946.1 | +2,799.7 | 62.6% | 62/62 |
| 24 | DeepSeek V4.1 Flash (low) · oh-my-pi | 0.92× | 0.88–0.96× | 29 | +3,028.5 | +2,877.9 | 65.7% | 65/65 |
| 26 | GLM-5.3 Flash (low) · Mistral Vibe | 0.93× | 0.90–0.96× | 29 | +2,992.0 | +2,812.8 | 60.6% | 60/60 |
| 27 | DeepSeek V4.1 Flash (low) · Reasonix | 0.93× | 0.89–0.97× | 25 | +3,035.4 | +2,825.5 | 54.5% | 54/54 |
| 27 | GLM-5.3 Flash (low) · Reasonix | 0.93× | 0.89–0.96× | 23 | +3,114.2 | +2,839.3 | 43.4% | 43/43 |
| 29 | GLM-5.3 Flash (high) · Qwen Code | 0.93× | 0.89–0.97× | 27 | +2,900.8 | +2,813.3 | 55.6% | 55/55 |
| 30 | DeepSeek V4.1 Flash (high) · Cline | 0.93× | 0.89–0.96× | 29 | +2,947.3 | +2,955.3 | 59.6% | 59/59 |
| 30 | DeepSeek V4.1 Flash (low) · OpenHands SDK | 0.93× | 0.91–0.95× | 32 | +2,972.5 | +2,723.8 | 71.7% | 71/71 |
| 30 | GLM-5.3 Flash (low) · fx | 0.93× | 0.90–0.96× | 28 | +3,024.9 | +2,790.4 | 57.6% | 57/57 |
| 33 | DeepSeek V4.1 Flash (high) · Reasonix | 0.93× | 0.90–0.97× | 27 | +2,974.5 | +2,895.1 | 62.6% | 62/62 |
| 34 | GLM-5.3 Flash (low) · Claude Code | 0.94× | 0.91–0.97× | 27 | +3,060.7 | +2,766.2 | 57.6% | 57/57 |
| 35 | DeepSeek V4.1 Flash (high) · Claude Code | 0.94× | 0.88–0.99× | 32 | +2,910.6 | +2,914.9 | 69.7% | 69/69 |
| 35 | Qwen4-35B-A3B (high) · Copilot CLI | 0.94× | 0.90–0.97× | 26 | +2,908.0 | +2,362.2 | 52.5% | 52/52 |
| 37 | DeepSeek V4.1 Flash (low) · Grok Build | 0.94× | 0.91–0.97× | 31 | +2,945.0 | +2,920.2 | 72.7% | 72/72 |
| 38 | Qwen4-35B-A3B (high) · Qwen Code | 0.94× | 0.91–0.98× | 27 | +3,028.8 | +2,784.9 | 58.6% | 58/58 |
| 39 | GLM-5.3 Flash (high) · Codex | 0.94× | 0.91–0.98× | 22 | +3,072.5 | +2,831.1 | 40.4% | 40/40 |
| 40 | Ripple-65B Preview · Mistral Vibe | 0.94× | 0.84–1.02× | 20 | +3,000.2 | +1,856.2 | 27.3% | 27/27 |
| 41 | DeepSeek V4.1 Flash (low) · Kimi Code | 0.94× | 0.91–0.98× | 28 | +2,937.8 | +2,925.3 | 67.7% | 67/67 |
| 41 | DeepSeek V4.1 Flash (low) · ZCode | 0.94× | 0.91–0.97× | 31 | +2,994.9 | +2,970.3 | 73.7% | 73/73 |
| 43 | DeepSeek V4.1 Flash (low) · Codex | 0.94× | 0.92–0.97× | 29 | +3,121.1 | +2,941.1 | 70.7% | 70/70 |
| 43 | GLM-5.3 Flash (high) · pi | 0.94× | 0.91–0.98× | 30 | +3,118.7 | +2,984.4 | 68.7% | 68/68 |
| 45 | DeepSeek V4.1 Flash (low) · Claude Code | 0.95× | 0.90–0.98× | 30 | +3,151.6 | +2,889.5 | 72.7% | 72/72 |
| 46 | DeepSeek V4.1 Flash (high) · Qwen Code | 0.95× | 0.92–0.98× | 30 | +2,846.0 | +2,902.8 | 61.6% | 61/61 |
| 47 | DeepSeek V4.1 Flash (low) · Copilot CLI | 0.95× | 0.91–0.99× | 29 | +2,984.7 | +2,932.6 | 63.6% | 63/63 |
| 47 | GLM-5.3 Flash (high) · OpenHands SDK | 0.95× | 0.91–0.99× | 29 | +3,212.2 | +2,813.9 | 62.6% | 62/62 |
| 47 | Qwen4-35B-A3B (high) · pi | 0.95× | 0.90–0.99× | 25 | +3,289.9 | +2,904.0 | 47.5% | 47/47 |
| 50 | Qwen4-35B-A3B (high) · Cline | 0.95× | 0.91–0.99× | 28 | +3,270.9 | +2,923.9 | 54.5% | 54/54 |
| 51 | DeepSeek V4.1 Flash (high) · OpenHands SDK | 0.95× | 0.91–1.00× | 29 | +2,982.6 | +2,802.0 | 68.7% | 68/68 |
| 52 | DeepSeek V4.1 Flash (low) · Antigravity | 0.96× | 0.92–0.99× | 29 | +2,840.8 | +3,011.6 | 63.6% | 63/63 |
| 53 | GLM-5.3 Flash (high) · Antigravity | 0.96× | 0.92–0.99× | 30 | +3,004.7 | +3,055.6 | 61.6% | 61/61 |
| 54 | Qwen4-35B-A3B (high) · ZCode | 0.96× | 0.91–1.01× | 28 | +3,096.2 | +2,889.1 | 61.6% | 61/61 |
| 55 | DeepSeek V4.1 Flash (low) · fx | 0.96× | 0.91–1.01× | 29 | +3,059.2 | +2,942.6 | 65.7% | 65/65 |
| 56 | GLM-5.3 Flash (high) · OpenCode | 0.96× | 0.92–1.02× | 31 | +3,261.4 | +3,021.1 | 65.7% | 65/65 |
| 57 | DeepSeek V4.1 Flash (high) · Hermes | 0.96× | 0.93–1.00× | 30 | +3,097.2 | +2,985.9 | 71.7% | 71/71 |
| 58 | DeepSeek V4.1 Flash (high) · Kimi Code | 0.96× | 0.93–1.00× | 31 | +2,959.3 | +2,892.9 | 62.6% | 62/62 |
| 59 | DeepSeek V4.1 Flash (high) · ZCode | 0.97× | 0.93–1.00× | 29 | +3,168.2 | +2,983.3 | 67.7% | 67/67 |
| 60 | GLM-5.3 Flash (high) · Grok Build | 0.97× | 0.93–1.01× | 27 | +3,136.7 | +3,027.9 | 60.6% | 60/60 |
| 61 | DeepSeek V4.1 Flash (high) · OpenClaw | 0.97× | 0.93–1.00× | 32 | +3,094.8 | +3,042.5 | 75.8% | 75/75 |
| 61 | GLM-5.3 Flash (high) · Cline | 0.97× | 0.94–1.00× | 28 | +3,166.4 | +2,720.9 | 59.6% | 59/59 |
| 63 | DeepSeek V4.1 Flash (high) · fx | 0.97× | 0.93–1.02× | 29 | +2,972.0 | +3,001.4 | 66.7% | 66/66 |
| 63 | GLM-5.3 Flash (high) · ZCode | 0.97× | 0.94–1.00× | 28 | +3,145.5 | +3,047.0 | 65.7% | 65/65 |
| 65 | GLM-5.3 Flash (high) · Mistral Vibe | 0.97× | 0.94–1.01× | 29 | +3,361.8 | +3,009.3 | 62.6% | 62/62 |
| 66 | DeepSeek V4.1 Flash (high) · oh-my-pi | 0.98× | 0.95–1.02× | 29 | +3,170.1 | +2,967.3 | 69.7% | 69/69 |
| 66 | DeepSeek V4.1 Flash (low) · pi | 0.98× | 0.94–1.03× | 31 | +3,047.3 | +2,936.1 | 73.7% | 73/73 |
| 66 | Qwen4-35B-A3B (high) · mini-SWE-agent | 0.98× | 0.94–1.03× | 28 | +3,277.5 | +3,030.7 | 61.6% | 61/61 |
| 69 | Qwen4-35B-A3B (high) · oh-my-pi | 0.98× | 0.95–1.02× | 31 | +3,211.8 | +2,980.1 | 64.6% | 64/64 |
| 70 | GLM-5.3 Flash (high) · Copilot CLI | 0.98× | 0.95–1.01× | 30 | +3,082.1 | +2,990.6 | 61.6% | 61/61 |
| 70 | GLM-5.3 Flash (high) · Kimi Code | 0.98× | 0.93–1.04× | 30 | +3,084.0 | +3,102.8 | 69.7% | 69/69 |
| 72 | DeepSeek V4.1 Flash (high) · OpenCode | 0.98× | 0.95–1.01× | 31 | +3,143.7 | +3,033.4 | 75.8% | 75/75 |
| 73 | Qwen4-35B-A3B (high) · Kimi Code | 0.98× | 0.94–1.03× | 28 | +3,259.6 | +3,011.5 | 53.5% | 53/53 |
| 74 | DeepSeek V4.1 Flash (high) · Antigravity | 0.99× | 0.92–1.07× | 32 | +3,198.5 | +3,087.8 | 77.8% | 77/77 |
| 75 | GLM-5.3 Flash (high) · Reasonix | 0.99× | 0.95–1.02× | 28 | +3,142.8 | +3,059.5 | 65.7% | 65/65 |
| 76 | GLM-5.3 Flash (low) · DeepSeek Harness | 0.99× | 0.95–1.03× | 28 | +3,258.0 | +3,081.9 | 65.7% | 65/65 |
| 76 | Qwen4-35B-A3B (high) · Hermes | 0.99× | 0.95–1.03× | 30 | +3,194.4 | +2,980.0 | 64.6% | 64/64 |
| 78 | Qwen4-35B-A3B (high) · Codex | 0.99× | 0.95–1.03× | 28 | +3,271.5 | +2,873.1 | 51.5% | 51/51 |
| 79 | DeepSeek V4.1 Flash (high) · Grok Build | 0.99× | 0.92–1.08× | 29 | +3,385.9 | +3,179.4 | 74.7% | 74/74 |
| 80 | GLM-5.3 Flash (high) · OpenClaw | 0.99× | 0.95–1.04× | 26 | +3,282.9 | +3,145.0 | 58.6% | 58/58 |
| 81 | GLM-5.3 Flash (high) · Claude Code | 1.00× | 0.95–1.05× | 29 | +3,153.2 | +2,849.6 | 61.6% | 61/61 |
| 82 | GLM-5.3 Flash (high) · fx | 1.00× | 0.96–1.04× | 31 | +3,348.7 | +3,125.6 | 66.7% | 66/66 |
| 82 | Qwen4-35B-A3B (high) · OpenClaw | 1.00× | 0.93–1.07× | 29 | +3,092.9 | +2,841.2 | 62.6% | 61/62 |
| 82 | Qwen4-35B-A3B (high) · Reasonix | 1.00× | 0.96–1.04× | 30 | +3,287.3 | +2,829.1 | 63.6% | 63/63 |
| 85 | DeepSeek V4.1 Flash (low) · OpenCode | 1.00× | 0.94–1.10× | 29 | +3,202.7 | +3,082.6 | 76.8% | 76/76 |
| 85 | Qwen4-35B-A3B (high) · fx | 1.00× | 0.96–1.04× | 30 | +3,145.7 | +2,658.7 | 56.6% | 56/56 |
| 87 | Qwen4-35B-A3B (high) · Antigravity | 1.01× | 0.96–1.07× | 29 | +3,341.2 | +3,087.4 | 58.6% | 58/58 |
| 88 | Qwen4-35B-A3B (high) · OpenCode | 1.01× | 0.95–1.07× | 26 | +3,041.6 | +2,277.1 | 53.5% | 53/53 |
| 89 | Qwen4-35B-A3B (high) · Claude Code | 1.01× | 0.98–1.05× | 30 | +3,230.5 | +2,848.2 | 68.7% | 68/68 |
| 90 | DeepSeek V4.1 Flash (high) · pi | 1.01× | 0.97–1.07× | 28 | +3,232.8 | +3,124.2 | 68.7% | 68/68 |
| 91 | DeepSeek V4.1 Flash (high) · DeepSeek Harness | 1.01× | 0.99–1.04× | 30 | +3,154.2 | +3,163.1 | 73.7% | 73/73 |
| 91 | GLM-5.3 Flash (low) · mini-SWE-agent | 1.01× | 0.98–1.05× | 30 | +3,480.3 | +3,112.1 | 61.6% | 61/61 |
| 91 | Qwen4-35B-A3B (high) · OpenHands SDK | 1.01× | 0.93–1.14× | 29 | +3,219.9 | +2,732.3 | 59.6% | 59/59 |
| 94 | Ripple-65B Preview · Qwen Code | 1.02× | 0.95–1.09× | 25 | +3,148.9 | +2,696.1 | 38.4% | 38/38 |
| 95 | Qwen4-35B-A3B (high) · Grok Build | 1.02× | 0.98–1.07× | 32 | +3,351.4 | +3,173.2 | 71.7% | 71/71 |
| 96 | GLM-5.3 Flash (high) · Hermes | 1.04× | 0.96–1.12× | 29 | +3,367.0 | +3,183.8 | 66.7% | 66/66 |
| 97 | DeepSeek V4.1 Flash (low) · DeepSeek Harness | 1.05× | 0.97–1.18× | 31 | +3,237.4 | +3,194.6 | 82.8% | 82/82 |
| 98 | DeepSeek V4.1 Flash (high) · mini-SWE-agent | 1.05× | 1.00–1.10× | 29 | +3,486.6 | +3,318.4 | 69.7% | 69/69 |
| 99 | Ripple-65B Preview · fx | 1.05× | 1.00–1.10× | 24 | +3,044.4 | +2,647.5 | 42.4% | 42/42 |
| 100 | GLM-5.3 Flash (high) · DeepSeek Harness | 1.06× | 1.00–1.12× | 28 | +3,307.7 | +3,262.8 | 61.6% | 61/61 |
| 101 | DeepSeek V4.1 Flash (low) · mini-SWE-agent | 1.08× | 1.03–1.12× | 28 | +3,530.8 | +3,349.8 | 62.6% | 62/62 |
| 101 | Ripple-65B Preview · Grok Build | 1.08× | 1.02–1.13× | 27 | +3,281.8 | +3,346.8 | 51.5% | 51/51 |
| 103 | Inkling 2 Mini (max) · Antigravity | 1.09× | 1.04–1.13× | 23 | +3,355.8 | +3,192.3 | 45.5% | 45/45 |
| 104 | Inkling 2 Mini (max) · pi | 1.09× | 1.01–1.15× | 22 | +3,679.3 | +2,977.4 | 37.4% | 37/37 |
| 105 | GLM-5.3 Flash (high) · mini-SWE-agent | 1.09× | 1.04–1.15× | 30 | +3,661.4 | +3,404.9 | 65.7% | 65/65 |
| 106 | Qwen4-35B-A3B (high) · DeepSeek Harness | 1.10× | 1.03–1.18× | 31 | +3,485.3 | +3,135.7 | 68.7% | 68/68 |
| 107 | Ripple-65B Preview · Hermes | 1.10× | 1.02–1.18× | 29 | +3,567.8 | +3,871.2 | 49.5% | 49/49 |
| 108 | Ripple-65B Preview · pi | 1.10× | 1.03–1.17× | 26 | +3,257.9 | +3,306.6 | 45.5% | 45/45 |
| 109 | Inkling 2 Mini (max) · Claude Code | 1.10× | 1.00–1.21× | 20 | +3,188.6 | +2,778.4 | 32.3% | 32/32 |
| 110 | Ripple-65B Preview · Kimi Code | 1.10× | 1.03–1.16× | 25 | +3,289.6 | +3,474.4 | 47.5% | 47/47 |
| 111 | Ripple-65B Preview · OpenCode | 1.11× | 1.04–1.18× | 26 | +3,643.4 | +3,377.2 | 52.5% | 52/52 |
| 112 | Inkling 2 Mini (max) · Codex | 1.11× | 1.03–1.19× | 21 | +3,651.8 | +2,896.8 | 39.4% | 39/39 |
| 113 | Inkling 2 Mini (max) · OpenHands SDK | 1.11× | 1.06–1.17× | 20 | +3,770.3 | +2,397.2 | 30.3% | 30/30 |
| 114 | Inkling 2 Mini (max) · OpenCode | 1.12× | 1.04–1.19× | 24 | +3,568.5 | +3,067.5 | 46.5% | 46/46 |
| 115 | Ripple-65B Preview · Cline | 1.12× | 1.05–1.19× | 26 | +3,238.6 | +2,309.8 | 44.4% | 44/44 |
| 116 | Inkling 2 Mini (max) · OpenClaw | 1.12× | 1.04–1.20× | 24 | +3,644.3 | +3,130.8 | 46.5% | 46/46 |
| 117 | Inkling 2 Mini (max) · ZCode | 1.12× | 1.06–1.18× | 20 | +3,632.3 | +2,597.4 | 36.4% | 36/36 |
| 118 | Ripple-65B Preview · OpenHands SDK | 1.13× | 1.04–1.22× | 22 | +3,516.7 | +1,665.2 | 28.3% | 28/28 |
| 118 | Ripple-65B Preview · oh-my-pi | 1.13× | 1.05–1.20× | 28 | +3,450.7 | +3,094.2 | 45.5% | 45/45 |
| 120 | Inkling 2 Mini (max) · Reasonix | 1.13× | 1.06–1.21× | 16 | +3,749.2 | +2,266.8 | 26.3% | 26/26 |
| 121 | Ripple-65B Preview · Claude Code | 1.14× | 1.03–1.23× | 23 | +3,334.1 | +3,362.0 | 42.4% | 42/42 |
| 122 | Ripple-65B Preview · Reasonix | 1.14× | 1.09–1.20× | 19 | +3,253.9 | +2,134.3 | 29.3% | 29/29 |
| 123 | Ripple-65B Preview · Copilot CLI | 1.14× | 1.07–1.23× | 27 | +3,313.2 | +3,242.0 | 51.5% | 51/51 |
| 123 | Ripple-65B Preview · DeepSeek Harness | 1.14× | 1.09–1.19× | 24 | +3,550.6 | +2,608.8 | 45.5% | 45/45 |
| 125 | Inkling 2 Mini (max) · DeepSeek Harness | 1.15× | 1.05–1.25× | 25 | +3,575.0 | +3,293.8 | 49.5% | 49/49 |
| 126 | Inkling 2 Mini (max) · Kimi Code | 1.15× | 1.09–1.20× | 23 | +3,578.2 | +3,061.3 | 44.4% | 44/44 |
| 127 | Inkling 2 Mini (max) · Copilot CLI | 1.15× | 1.10–1.21× | 24 | +3,915.8 | +3,122.5 | 45.5% | 45/45 |
| 128 | Ripple-65B Preview · OpenClaw | 1.16× | 1.07–1.25× | 19 | +3,108.2 | +1,997.0 | 34.3% | 34/34 |
| 129 | Inkling 2 Mini (max) · oh-my-pi | 1.17× | 1.06–1.29× | 23 | +3,634.3 | +3,147.2 | 40.4% | 40/40 |
| 130 | Ripple-65B Preview · Antigravity | 1.17× | 1.09–1.26× | 26 | +3,104.7 | +3,358.2 | 50.5% | 50/50 |
| 131 | Inkling 2 Mini (max) · Hermes | 1.19× | 1.10–1.29× | 24 | +3,947.2 | +3,196.1 | 42.4% | 42/42 |
| 132 | Inkling 2 Mini (max) · Cline | 1.19× | 1.12–1.26× | 25 | +3,642.7 | +3,189.4 | 45.5% | 45/45 |
| 133 | Inkling 2 Mini (max) · Grok Build | 1.20× | 1.10–1.32× | 21 | +3,673.9 | +3,072.2 | 42.4% | 42/42 |
| 134 | Inkling 2 Mini (max) · mini-SWE-agent | 1.21× | 1.15–1.28× | 24 | +3,515.1 | +3,148.4 | 46.5% | 46/46 |
| 135 | Ripple-65B Preview · Codex | 1.23× | 1.16–1.30× | 26 | +3,659.5 | +3,148.2 | 51.5% | 51/51 |
| 136 | Ripple-65B Preview · mini-SWE-agent | 1.31× | 1.23–1.39× | 20 | +3,794.1 | +2,350.5 | 40.4% | 40/40 |
| — | Inkling 2 Mini (max) · Mistral Vibe | — | — | — | — | +0.0 | 0.0% | 0/0 |
| — | Inkling 2 Mini (max) · Qwen Code | 1.10× | — | 12 | +3,073.5 | +1,008.5 | 16.2% | 16/16 |
| — | Inkling 2 Mini (max) · fx | 1.07× | — | 1 | +2,076.0 | +162.0 | 1.0% | 1/1 |
| — | Ripple-65B Preview · ZCode | 0.90× | — | 1 | +2,859.0 | +1,429.5 | 43.4% | 1/43 |
