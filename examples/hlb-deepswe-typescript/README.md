# DeepSWE, harness comparison: TypeScript (35 tasks × 3 attempts, 140 setups)

The TypeScript tasks of the [harness comparison](../hlb-deepswe/README.md): GLM-5.3 Flash and DeepSeek V4.1 Flash at low and high effort, Ripple-65B Preview, Inkling 2 Mini (max) and Qwen4-35B-A3B (high), each in twenty coding-agent harnesses, from Joel Niklaus's Harness Leaderboard (v0.1.16). Method, sources, caveats and reproduction are in that README; this folder is the TypeScript board ([page](../../site/harnesses-typescript.html)).

- Dataset (items with reference solutions) SHA256 `2f1b3486539845cc3319dc4ed52353c1c7dab4413825293ab171c71a22ddc189`; analyzer `0.11.0-beta`, commit `635dfc1`, Python 3.14.8.
- SHA256: [population.json](population.json) `d3962d64…`, [score-panel.json](score-panel.json.gz) `f5d603fe…`, [scores.json](scores.json.gz) `85949f76…`, [coverage.json](coverage.json.gz) `77a49778…`, [sensitivity.json](sensitivity.json.gz) `7ef75dff…`.

## Archived peer ranking (same tasks)

The table compares setups with peers. The current website ranks against the human fix.

| Rank | Model | Vs. others, same tasks | 95% range | Tasks | Net units, solved (mean) | Net units, all measured (mean) | Solved | Measured |
|---:|---|---:|---|---:|---:|---:|---:|---:|
| 1 | GLM-5.3 Flash (high) · Codex | 0.86× | 0.80–0.93× | 22 | +1,930.2 | +1,896.1 | 34.3% | 35/36 |
| 2 | GLM-5.3 Flash (low) · OpenHands SDK | 0.88× | 0.80–0.94× | 19 | +1,904.3 | +1,756.3 | 37.1% | 37/39 |
| 3 | GLM-5.3 Flash (low) · Qwen Code | 0.89× | 0.83–0.94× | 25 | +2,071.3 | +1,805.9 | 44.8% | 44/47 |
| 4 | GLM-5.3 Flash (low) · Cline | 0.89× | 0.84–0.93× | 22 | +1,711.1 | +1,593.8 | 44.8% | 45/47 |
| 5 | GLM-5.3 Flash (low) · Grok Build | 0.90× | 0.86–0.93× | 25 | +1,854.8 | +1,928.6 | 58.1% | 58/61 |
| 6 | GLM-5.3 Flash (low) · ZCode | 0.90× | 0.86–0.94× | 26 | +2,046.5 | +1,987.8 | 45.7% | 44/48 |
| 7 | DeepSeek V4.1 Flash (low) · Reasonix | 0.90× | 0.86–0.94× | 22 | +1,866.6 | +1,939.2 | 54.3% | 52/57 |
| 8 | DeepSeek V4.1 Flash (low) · Mistral Vibe | 0.90× | 0.85–0.95× | 25 | +1,857.7 | +1,929.5 | 54.3% | 54/57 |
| 9 | DeepSeek V4.1 Flash (low) · Cline | 0.91× | 0.87–0.95× | 23 | +1,847.5 | +1,934.5 | 52.4% | 51/55 |
| 9 | DeepSeek V4.1 Flash (low) · fx | 0.91× | 0.86–0.95× | 26 | +1,850.2 | +1,907.6 | 54.3% | 53/57 |
| 11 | DeepSeek V4.1 Flash (low) · Kimi Code | 0.91× | 0.87–0.95× | 29 | +1,933.8 | +2,026.7 | 58.1% | 57/61 |
| 11 | Qwen4-35B-A3B (high) · Codex | 0.91× | 0.87–0.95× | 20 | +1,972.2 | +1,865.2 | 41.0% | 39/43 |
| 13 | GLM-5.3 Flash (low) · Reasonix | 0.91× | 0.85–0.97× | 25 | +1,877.0 | +1,954.8 | 45.7% | 46/48 |
| 14 | GLM-5.3 Flash (low) · pi | 0.91× | 0.86–0.95× | 23 | +1,922.4 | +1,935.3 | 47.6% | 45/50 |
| 15 | GLM-5.3 Flash (low) · fx | 0.92× | 0.88–0.96× | 26 | +1,873.3 | +1,901.0 | 54.3% | 53/57 |
| 16 | DeepSeek V4.1 Flash (low) · oh-my-pi | 0.92× | 0.88–0.97× | 23 | +1,825.6 | +1,985.8 | 51.4% | 49/54 |
| 16 | GLM-5.3 Flash (low) · oh-my-pi | 0.92× | 0.87–0.96× | 26 | +1,948.0 | +1,980.8 | 48.6% | 48/51 |
| 18 | GLM-5.3 Flash (low) · Hermes | 0.92× | 0.88–0.96× | 23 | +2,008.6 | +1,859.6 | 50.5% | 49/53 |
| 19 | GLM-5.3 Flash (low) · Mistral Vibe | 0.92× | 0.87–0.97× | 21 | +1,824.4 | +1,916.0 | 44.8% | 44/47 |
| 20 | Qwen4-35B-A3B (high) · Mistral Vibe | 0.93× | 0.88–0.96× | 23 | +1,964.9 | +1,575.6 | 53.3% | 50/56 |
| 21 | DeepSeek V4.1 Flash (low) · Qwen Code | 0.93× | 0.89–0.97× | 23 | +1,904.4 | +1,973.3 | 50.5% | 51/53 |
| 22 | GLM-5.3 Flash (low) · Copilot CLI | 0.93× | 0.89–0.99× | 19 | +1,973.5 | +1,964.4 | 40.0% | 40/42 |
| 23 | DeepSeek V4.1 Flash (low) · Claude Code | 0.94× | 0.89–0.97× | 25 | +1,869.5 | +2,075.5 | 57.1% | 56/60 |
| 24 | GLM-5.3 Flash (low) · Claude Code | 0.94× | 0.88–0.98× | 24 | +1,928.6 | +2,039.6 | 52.4% | 52/55 |
| 24 | GLM-5.3 Flash (low) · OpenCode | 0.94× | 0.89–0.98× | 28 | +1,944.4 | +1,982.7 | 54.3% | 54/57 |
| 26 | DeepSeek V4.1 Flash (high) · Reasonix | 0.94× | 0.89–0.99× | 24 | +1,933.5 | +2,004.0 | 48.6% | 48/51 |
| 26 | GLM-5.3 Flash (low) · Kimi Code | 0.94× | 0.87–1.02× | 23 | +1,966.3 | +1,998.5 | 44.8% | 46/47 |
| 26 | Qwen4-35B-A3B (high) · Cline | 0.94× | 0.90–0.98× | 21 | +1,859.6 | +1,992.3 | 45.7% | 44/48 |
| 29 | DeepSeek V4.1 Flash (high) · Copilot CLI | 0.94× | 0.90–0.99× | 25 | +1,993.7 | +2,043.8 | 60.0% | 58/63 |
| 29 | GLM-5.3 Flash (low) · Antigravity | 0.94× | 0.88–0.99× | 25 | +1,933.9 | +1,965.0 | 48.6% | 47/51 |
| 31 | DeepSeek V4.1 Flash (high) · Qwen Code | 0.94× | 0.90–1.00× | 26 | +1,856.6 | +1,978.3 | 57.1% | 56/60 |
| 32 | DeepSeek V4.1 Flash (high) · Cline | 0.94× | 0.90–0.99× | 25 | +1,934.2 | +2,038.7 | 60.0% | 58/63 |
| 33 | DeepSeek V4.1 Flash (high) · Mistral Vibe | 0.95× | 0.92–0.98× | 24 | +2,016.0 | +2,044.5 | 55.2% | 55/58 |
| 34 | DeepSeek V4.1 Flash (high) · oh-my-pi | 0.95× | 0.89–1.00× | 23 | +1,902.8 | +2,015.8 | 46.7% | 47/49 |
| 35 | DeepSeek V4.1 Flash (high) · OpenHands SDK | 0.95× | 0.91–0.99× | 28 | +2,084.8 | +2,015.9 | 64.8% | 64/68 |
| 36 | GLM-5.3 Flash (high) · Claude Code | 0.95× | 0.90–0.99× | 22 | +1,967.2 | +1,708.7 | 46.7% | 46/49 |
| 37 | DeepSeek V4.1 Flash (low) · OpenCode | 0.95× | 0.91–1.00× | 24 | +1,889.9 | +2,078.7 | 61.9% | 61/65 |
| 38 | GLM-5.3 Flash (high) · Reasonix | 0.95× | 0.90–1.00× | 19 | +1,950.0 | +2,047.5 | 44.8% | 43/47 |
| 39 | DeepSeek V4.1 Flash (low) · Hermes | 0.96× | 0.89–1.06× | 20 | +1,787.8 | +2,022.4 | 45.7% | 45/48 |
| 40 | DeepSeek V4.1 Flash (low) · Antigravity | 0.96× | 0.94–0.98× | 24 | +1,995.8 | +2,066.1 | 56.2% | 54/59 |
| 40 | GLM-5.3 Flash (low) · OpenClaw | 0.96× | 0.92–1.01× | 24 | +1,939.7 | +1,949.7 | 49.5% | 50/52 |
| 42 | DeepSeek V4.1 Flash (low) · OpenHands SDK | 0.96× | 0.93–1.00× | 28 | +1,802.2 | +1,862.6 | 53.3% | 52/56 |
| 42 | Qwen4-35B-A3B (high) · mini-SWE-agent | 0.96× | 0.91–1.01× | 26 | +1,815.9 | +2,034.3 | 52.4% | 51/55 |
| 44 | GLM-5.3 Flash (high) · ZCode | 0.97× | 0.92–1.01× | 23 | +1,927.4 | +2,061.8 | 53.3% | 52/56 |
| 45 | GLM-5.3 Flash (high) · Cline | 0.97× | 0.93–1.01× | 24 | +1,992.5 | +1,817.7 | 48.6% | 48/51 |
| 45 | GLM-5.3 Flash (high) · Grok Build | 0.97× | 0.93–1.01× | 24 | +2,247.9 | +2,113.3 | 60.0% | 59/63 |
| 45 | Qwen4-35B-A3B (high) · Hermes | 0.97× | 0.91–1.02× | 23 | +2,006.1 | +2,143.7 | 48.6% | 47/51 |
| 48 | DeepSeek V4.1 Flash (high) · Claude Code | 0.97× | 0.94–1.00× | 24 | +2,004.9 | +2,088.0 | 55.2% | 52/58 |
| 48 | DeepSeek V4.1 Flash (low) · pi | 0.97× | 0.94–1.01× | 26 | +2,034.7 | +2,170.7 | 58.1% | 56/61 |
| 50 | DeepSeek V4.1 Flash (high) · Grok Build | 0.97× | 0.94–1.01× | 26 | +2,078.7 | +2,100.1 | 61.9% | 60/65 |
| 50 | GLM-5.3 Flash (high) · oh-my-pi | 0.97× | 0.92–1.03× | 23 | +2,140.2 | +2,040.0 | 51.4% | 49/54 |
| 52 | DeepSeek V4.1 Flash (low) · Codex | 0.97× | 0.92–1.03× | 29 | +1,988.2 | +2,031.8 | 60.0% | 58/63 |
| 53 | GLM-5.3 Flash (high) · Antigravity | 0.98× | 0.92–1.03× | 23 | +2,111.3 | +2,129.1 | 53.3% | 52/56 |
| 54 | GLM-5.3 Flash (high) · Qwen Code | 0.98× | 0.94–1.01× | 23 | +2,171.8 | +2,041.5 | 50.5% | 50/53 |
| 55 | DeepSeek V4.1 Flash (high) · ZCode | 0.98× | 0.94–1.03× | 27 | +2,081.4 | +2,139.9 | 61.0% | 61/64 |
| 55 | GLM-5.3 Flash (low) · DeepSeek Harness | 0.98× | 0.96–1.00× | 23 | +2,093.3 | +2,109.6 | 53.3% | 52/56 |
| 57 | GLM-5.3 Flash (high) · Mistral Vibe | 0.98× | 0.94–1.02× | 24 | +2,045.1 | +2,185.9 | 58.1% | 58/61 |
| 58 | DeepSeek V4.1 Flash (high) · Kimi Code | 0.98× | 0.95–1.02× | 29 | +2,002.7 | +2,057.5 | 58.1% | 59/61 |
| 58 | DeepSeek V4.1 Flash (high) · OpenClaw | 0.98× | 0.94–1.03× | 26 | +2,015.5 | +2,028.0 | 51.4% | 52/54 |
| 60 | DeepSeek V4.1 Flash (low) · Copilot CLI | 0.98× | 0.93–1.04× | 23 | +1,919.0 | +2,000.0 | 48.6% | 48/51 |
| 61 | DeepSeek V4.1 Flash (high) · OpenCode | 0.99× | 0.95–1.02× | 27 | +2,074.9 | +2,096.4 | 62.9% | 63/66 |
| 62 | DeepSeek V4.1 Flash (low) · Grok Build | 0.99× | 0.95–1.03× | 26 | +2,155.5 | +2,122.7 | 56.2% | 56/59 |
| 63 | Qwen4-35B-A3B (high) · OpenHands SDK | 0.99× | 0.94–1.02× | 25 | +2,016.6 | +2,097.6 | 55.2% | 55/58 |
| 64 | DeepSeek V4.1 Flash (high) · Antigravity | 0.99× | 0.95–1.03× | 25 | +2,162.2 | +2,090.4 | 56.2% | 55/59 |
| 64 | Qwen4-35B-A3B (high) · OpenClaw | 0.99× | 0.96–1.02× | 24 | +1,927.2 | +2,138.8 | 55.2% | 53/58 |
| 66 | GLM-5.3 Flash (high) · Kimi Code | 0.99× | 0.92–1.06× | 24 | +1,939.5 | +2,158.6 | 53.3% | 53/56 |
| 67 | DeepSeek V4.1 Flash (low) · DeepSeek Harness | 0.99× | 0.93–1.05× | 27 | +2,078.7 | +2,164.6 | 61.0% | 60/64 |
| 68 | DeepSeek V4.1 Flash (low) · OpenClaw | 0.99× | 0.93–1.07× | 27 | +1,995.1 | +2,061.0 | 52.4% | 52/55 |
| 68 | Qwen4-35B-A3B (high) · oh-my-pi | 0.99× | 0.95–1.03× | 26 | +1,992.6 | +2,015.2 | 50.5% | 50/53 |
| 68 | Ripple-65B Preview · oh-my-pi | 0.99× | 0.93–1.06× | 16 | +1,806.9 | +1,934.2 | 25.7% | 26/27 |
| 71 | Qwen4-35B-A3B (high) · Kimi Code | 1.00× | 0.95–1.04× | 21 | +2,094.3 | +2,039.0 | 49.5% | 46/52 |
| 72 | GLM-5.3 Flash (high) · pi | 1.00× | 0.92–1.07× | 20 | +2,149.0 | +2,143.0 | 47.6% | 48/50 |
| 73 | Qwen4-35B-A3B (high) · pi | 1.00× | 0.95–1.04× | 21 | +2,055.3 | +2,085.0 | 49.5% | 47/52 |
| 74 | DeepSeek V4.1 Flash (low) · ZCode | 1.00× | 0.95–1.05× | 25 | +2,077.2 | +2,076.4 | 56.2% | 54/59 |
| 74 | Qwen4-35B-A3B (high) · fx | 1.00× | 0.95–1.07× | 23 | +2,189.7 | +1,914.2 | 43.8% | 42/46 |
| 76 | GLM-5.3 Flash (high) · OpenHands SDK | 1.00× | 0.95–1.08× | 26 | +2,060.3 | +1,801.5 | 51.4% | 50/54 |
| 77 | DeepSeek V4.1 Flash (high) · Hermes | 1.00× | 0.95–1.05× | 23 | +2,150.1 | +2,141.8 | 55.2% | 54/58 |
| 78 | Qwen4-35B-A3B (high) · Copilot CLI | 1.00× | 0.94–1.08× | 26 | +2,207.8 | +1,858.8 | 43.8% | 43/46 |
| 79 | DeepSeek V4.1 Flash (high) · fx | 1.01× | 0.93–1.09× | 25 | +2,043.0 | +1,992.9 | 54.3% | 53/57 |
| 80 | GLM-5.3 Flash (high) · Copilot CLI | 1.01× | 0.96–1.05× | 25 | +2,006.5 | +2,171.3 | 56.2% | 54/59 |
| 81 | DeepSeek V4.1 Flash (high) · pi | 1.01× | 0.96–1.05× | 27 | +2,136.7 | +2,085.0 | 65.7% | 63/69 |
| 82 | Qwen4-35B-A3B (high) · OpenCode | 1.01× | 0.94–1.08× | 24 | +2,104.9 | +1,801.3 | 50.5% | 49/53 |
| 83 | DeepSeek V4.1 Flash (high) · DeepSeek Harness | 1.01× | 0.98–1.05× | 27 | +2,105.6 | +2,212.4 | 64.8% | 64/68 |
| 83 | Qwen4-35B-A3B (high) · Qwen Code | 1.01× | 0.96–1.06× | 27 | +2,096.0 | +2,115.2 | 58.1% | 56/61 |
| 85 | DeepSeek V4.1 Flash (high) · Codex | 1.01× | 0.95–1.08× | 28 | +2,112.8 | +2,139.4 | 60.0% | 60/63 |
| 85 | GLM-5.3 Flash (high) · OpenCode | 1.01× | 0.97–1.06× | 26 | +2,205.7 | +2,132.3 | 54.3% | 52/57 |
| 87 | GLM-5.3 Flash (high) · fx | 1.02× | 0.98–1.07× | 25 | +2,350.4 | +2,133.8 | 53.3% | 50/56 |
| 88 | Qwen4-35B-A3B (high) · Grok Build | 1.02× | 0.96–1.08× | 25 | +2,103.7 | +2,154.1 | 54.3% | 52/57 |
| 88 | Qwen4-35B-A3B (high) · ZCode | 1.02× | 0.97–1.09× | 25 | +2,082.7 | +2,131.0 | 52.4% | 50/55 |
| 90 | Inkling 2 Mini (max) · Codex | 1.03× | 0.98–1.07× | 19 | +2,150.8 | +1,899.7 | 38.1% | 36/40 |
| 91 | GLM-5.3 Flash (high) · OpenClaw | 1.03× | 0.97–1.09× | 24 | +2,275.6 | +2,124.9 | 55.2% | 54/58 |
| 92 | Qwen4-35B-A3B (high) · Antigravity | 1.03× | 0.97–1.10× | 22 | +2,198.9 | +2,154.7 | 44.8% | 42/47 |
| 93 | GLM-5.3 Flash (high) · Hermes | 1.03× | 0.96–1.11× | 29 | +2,266.6 | +2,191.0 | 57.1% | 57/60 |
| 94 | Inkling 2 Mini (max) · oh-my-pi | 1.04× | 0.99–1.08× | 18 | +1,825.9 | +2,018.8 | 40.0% | 39/42 |
| 95 | GLM-5.3 Flash (high) · DeepSeek Harness | 1.04× | 0.98–1.09× | 23 | +2,243.2 | +2,293.3 | 58.1% | 58/61 |
| 96 | Qwen4-35B-A3B (high) · Claude Code | 1.04× | 0.99–1.09× | 24 | +2,117.8 | +2,233.4 | 58.1% | 56/61 |
| 97 | GLM-5.3 Flash (low) · mini-SWE-agent | 1.05× | 0.99–1.10× | 22 | +1,957.8 | +2,280.3 | 44.8% | 43/47 |
| 98 | Inkling 2 Mini (max) · OpenCode | 1.05× | 1.01–1.09× | 19 | +1,955.9 | +1,729.8 | 42.9% | 40/45 |
| 99 | Inkling 2 Mini (max) · Grok Build | 1.05× | 1.00–1.09× | 17 | +2,106.7 | +2,051.0 | 34.3% | 34/36 |
| 99 | Ripple-65B Preview · fx | 1.05× | 0.98–1.13× | 21 | +2,090.6 | +1,725.8 | 35.2% | 33/37 |
| 101 | Inkling 2 Mini (max) · Kimi Code | 1.05× | 1.01–1.09× | 20 | +2,068.4 | +1,751.1 | 38.1% | 35/40 |
| 102 | Ripple-65B Preview · Mistral Vibe | 1.05× | 0.97–1.14× | 16 | +1,700.3 | +972.7 | 23.8% | 23/25 |
| 103 | DeepSeek V4.1 Flash (low) · mini-SWE-agent | 1.06× | 0.99–1.14× | 28 | +2,209.1 | +2,590.5 | 61.9% | 60/65 |
| 103 | Inkling 2 Mini (max) · OpenClaw | 1.06× | 1.00–1.11× | 18 | +2,271.8 | +2,038.4 | 40.0% | 39/42 |
| 105 | Qwen4-35B-A3B (high) · Reasonix | 1.06× | 1.01–1.11× | 22 | +1,946.3 | +2,101.0 | 41.0% | 39/43 |
| 106 | DeepSeek V4.1 Flash (high) · mini-SWE-agent | 1.06× | 0.99–1.15× | 25 | +2,226.5 | +2,448.4 | 60.0% | 57/63 |
| 107 | Inkling 2 Mini (max) · Hermes | 1.07× | 1.00–1.15× | 20 | +2,128.9 | +2,068.6 | 40.0% | 37/42 |
| 108 | Inkling 2 Mini (max) · Copilot CLI | 1.07× | 1.01–1.11× | 15 | +1,771.4 | +1,906.8 | 34.3% | 31/36 |
| 109 | Inkling 2 Mini (max) · Cline | 1.07× | 1.03–1.12× | 20 | +2,209.3 | +2,135.4 | 38.1% | 35/40 |
| 110 | Inkling 2 Mini (max) · mini-SWE-agent | 1.08× | 1.03–1.13× | 18 | +2,026.5 | +2,155.1 | 39.0% | 36/41 |
| 111 | Ripple-65B Preview · Antigravity | 1.09× | 1.00–1.21× | 26 | +2,138.2 | +2,372.2 | 42.9% | 42/45 |
| 111 | Ripple-65B Preview · Grok Build | 1.09× | 1.03–1.17× | 19 | +2,081.6 | +2,405.9 | 38.1% | 37/40 |
| 113 | Inkling 2 Mini (max) · pi | 1.10× | 1.03–1.18× | 20 | +2,021.6 | +2,011.9 | 41.0% | 39/43 |
| 114 | Qwen4-35B-A3B (high) · DeepSeek Harness | 1.10× | 1.04–1.18× | 23 | +2,498.4 | +2,304.0 | 55.2% | 54/58 |
| 115 | Inkling 2 Mini (max) · DeepSeek Harness | 1.11× | 1.05–1.19× | 21 | +2,136.3 | +1,876.1 | 41.9% | 39/44 |
| 116 | Ripple-65B Preview · Qwen Code | 1.11× | 1.01–1.23× | 15 | +1,806.7 | +1,707.2 | 23.8% | 23/25 |
| 117 | Inkling 2 Mini (max) · Antigravity | 1.12× | 1.01–1.23× | 16 | +1,709.9 | +2,135.0 | 34.3% | 32/36 |
| 118 | Inkling 2 Mini (max) · Claude Code | 1.12× | 1.06–1.20× | 21 | +2,152.3 | +1,962.4 | 33.3% | 31/35 |
| 119 | GLM-5.3 Flash (high) · mini-SWE-agent | 1.13× | 1.07–1.19× | 27 | +2,349.4 | +2,430.1 | 56.2% | 56/59 |
| 120 | Inkling 2 Mini (max) · ZCode | 1.13× | 1.05–1.22× | 21 | +2,039.6 | +1,797.1 | 33.3% | 32/35 |
| 121 | Ripple-65B Preview · OpenHands SDK | 1.14× | 1.03–1.28× | 17 | +2,106.6 | +807.6 | 21.9% | 21/23 |
| 122 | Ripple-65B Preview · Reasonix | 1.15× | 1.07–1.23× | 17 | +1,973.7 | +1,632.2 | 31.4% | 30/33 |
| 123 | Ripple-65B Preview · Kimi Code | 1.15× | 1.07–1.25× | 23 | +2,043.0 | +2,548.1 | 49.5% | 47/52 |
| 124 | Ripple-65B Preview · Cline | 1.15× | 1.07–1.26× | 19 | +1,748.8 | +1,561.4 | 33.3% | 30/35 |
| 125 | Ripple-65B Preview · pi | 1.17× | 1.08–1.29× | 22 | +2,308.5 | +2,471.8 | 41.9% | 39/44 |
| 126 | Ripple-65B Preview · Claude Code | 1.18× | 1.02–1.36× | 18 | +1,917.1 | +2,200.7 | 31.4% | 29/33 |
| 127 | Ripple-65B Preview · Hermes | 1.19× | 1.12–1.27× | 24 | +2,273.2 | +2,564.5 | 44.8% | 43/47 |
| 128 | Ripple-65B Preview · Codex | 1.22× | 1.15–1.30× | 23 | +2,333.2 | +2,355.8 | 43.8% | 41/46 |
| 129 | Ripple-65B Preview · OpenCode | 1.29× | 1.12–1.49× | 23 | +2,318.2 | +2,453.9 | 42.9% | 40/45 |
| 130 | Ripple-65B Preview · Copilot CLI | 1.29× | 1.13–1.47× | 24 | +2,440.4 | +2,475.3 | 46.7% | 46/49 |
| — | GLM-5.3 Flash (low) · Codex | 0.82× | — | 13 | +1,314.8 | +1,778.9 | 23.8% | 21/25 |
| — | Inkling 2 Mini (max) · Mistral Vibe | — | — | — | — | +37.7 | 0.0% | 0/0 |
| — | Inkling 2 Mini (max) · OpenHands SDK | 1.11× | — | 12 | +2,189.6 | +1,433.5 | 21.0% | 20/22 |
| — | Inkling 2 Mini (max) · Qwen Code | 1.03× | — | 9 | +1,443.6 | +378.0 | 13.3% | 14/14 |
| — | Inkling 2 Mini (max) · Reasonix | 1.07× | — | 12 | +2,623.3 | +1,163.2 | 15.2% | 16/16 |
| — | Inkling 2 Mini (max) · fx | 1.02× | — | 7 | +2,602.0 | +303.6 | 7.6% | 8/8 |
| — | Ripple-65B Preview · DeepSeek Harness | 1.24× | — | 14 | +1,709.2 | +1,058.5 | 32.4% | 31/34 |
| — | Ripple-65B Preview · OpenClaw | 1.11× | — | 10 | +1,554.0 | +954.1 | 14.3% | 13/15 |
| — | Ripple-65B Preview · ZCode | — | — | — | — | — | 47.6% | 0/50 |
| — | Ripple-65B Preview · mini-SWE-agent | 1.37× | — | 14 | +1,826.4 | +829.7 | 26.7% | 23/28 |
