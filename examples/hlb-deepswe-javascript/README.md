# DeepSWE, harness comparison: JavaScript (5 tasks × 3 attempts, 140 setups)

The JavaScript tasks of the [harness comparison](../hlb-deepswe/README.md): GLM-5.3 Flash and DeepSeek V4.1 Flash at low and high effort, Ripple-65B Preview, Inkling 2 Mini (max) and Qwen4-35B-A3B (high), each in twenty coding-agent harnesses, from Joel Niklaus's Harness Leaderboard (v0.1.16). Method, sources, caveats and reproduction are in that README; this folder is the JavaScript board ([page](../../site/harnesses-javascript.html)). Only 5 tasks, so the order is rough and there are few 95% ranges.

- Dataset (items with reference solutions) SHA256 `0d7e1fbbef85f316e0a2b398833fd5f63fd8f17a281c8856b6e8e439afcdd80f`; analyzer `0.11.0-beta`, commit `635dfc1`, Python 3.14.8.
- SHA256: [population.json](population.json) `a9cf1968…`, [score-panel.json](score-panel.json.gz) `14ec4b75…`, [scores.json](scores.json.gz) `bb74154d…`, [coverage.json](coverage.json.gz) `8ae10805…`, [sensitivity.json](sensitivity.json.gz) `e3c33a18…`.

## Archived peer ranking (same tasks)

The table compares setups with peers. The current website ranks against the human fix.

| Rank | Model | Vs. others, same tasks | 95% range | Tasks | Net units, solved (mean) | Net units, all measured (mean) | Solved | Measured |
|---:|---|---:|---|---:|---:|---:|---:|---:|
| 1 | GLM-5.3 Flash (low) · OpenClaw | 0.77× | — | 3 | +1,399.2 | +2,227.7 | 33.3% | 5/5 |
| 2 | GLM-5.3 Flash (low) · OpenCode | 0.79× | — | 3 | +1,445.7 | +2,163.1 | 46.7% | 7/7 |
| 3 | GLM-5.3 Flash (high) · Codex | 0.80× | — | 4 | +1,357.8 | +1,910.7 | 40.0% | 6/6 |
| 4 | GLM-5.3 Flash (low) · Kimi Code | 0.81× | — | 3 | +1,340.4 | +2,213.7 | 46.7% | 7/7 |
| 5 | GLM-5.3 Flash (high) · OpenHands SDK | 0.82× | — | 4 | +1,437.6 | +2,202.9 | 53.3% | 8/8 |
| 6 | DeepSeek V4.1 Flash (low) · Reasonix | 0.83× | 0.76–0.96× | 5 | +1,785.8 | +2,123.7 | 60.0% | 9/9 |
| 7 | GLM-5.3 Flash (low) · Hermes | 0.83× | — | 3 | +1,472.0 | +2,193.2 | 46.7% | 7/7 |
| 8 | DeepSeek V4.1 Flash (high) · OpenHands SDK | 0.84× | — | 4 | +2,527.3 | +2,129.3 | 60.0% | 9/9 |
| 9 | GLM-5.3 Flash (low) · pi | 0.84× | — | 4 | +1,493.6 | +2,186.1 | 46.7% | 7/7 |
| 10 | DeepSeek V4.1 Flash (low) · Hermes | 0.84× | — | 4 | +2,010.7 | +2,252.0 | 40.0% | 6/6 |
| 10 | Qwen4-35B-A3B (high) · mini-SWE-agent | 0.84× | — | 4 | +1,450.5 | +2,182.8 | 53.3% | 8/8 |
| 12 | GLM-5.3 Flash (low) · DeepSeek Harness | 0.86× | — | 4 | +1,476.9 | +2,285.9 | 46.7% | 7/7 |
| 13 | DeepSeek V4.1 Flash (low) · Cline | 0.86× | 0.76–1.05× | 5 | +2,056.6 | +2,141.5 | 73.3% | 11/11 |
| 14 | GLM-5.3 Flash (low) · Qwen Code | 0.86× | — | 3 | +1,486.6 | +2,274.2 | 33.3% | 5/5 |
| 15 | DeepSeek V4.1 Flash (high) · Claude Code | 0.86× | — | 4 | +2,237.1 | +2,182.2 | 53.3% | 8/8 |
| 15 | DeepSeek V4.1 Flash (low) · oh-my-pi | 0.86× | — | 4 | +2,179.0 | +1,949.1 | 60.0% | 9/9 |
| 17 | GLM-5.3 Flash (low) · Antigravity | 0.87× | — | 3 | +1,476.7 | +2,068.3 | 40.0% | 6/6 |
| 18 | DeepSeek V4.1 Flash (low) · OpenHands SDK | 0.87× | — | 4 | +2,404.5 | +1,945.0 | 66.7% | 10/10 |
| 19 | DeepSeek V4.1 Flash (high) · DeepSeek Harness | 0.88× | 0.81–0.95× | 5 | +2,161.5 | +2,161.5 | 100.0% | 15/15 |
| 20 | DeepSeek V4.1 Flash (high) · Qwen Code | 0.88× | — | 4 | +2,379.9 | +2,297.5 | 53.3% | 8/8 |
| 21 | DeepSeek V4.1 Flash (high) · Codex | 0.88× | 0.83–0.98× | 5 | +2,355.8 | +2,253.1 | 73.3% | 11/11 |
| 22 | DeepSeek V4.1 Flash (low) · Mistral Vibe | 0.88× | 0.79–0.96× | 5 | +1,875.0 | +2,127.1 | 60.0% | 9/9 |
| 22 | Qwen4-35B-A3B (high) · pi | 0.88× | — | 3 | +1,486.3 | +2,411.9 | 60.0% | 9/9 |
| 24 | Qwen4-35B-A3B (high) · Mistral Vibe | 0.89× | — | 4 | +1,580.0 | +2,296.9 | 46.7% | 7/7 |
| 25 | DeepSeek V4.1 Flash (high) · Cline | 0.89× | — | 4 | +2,350.1 | +2,152.6 | 73.3% | 11/11 |
| 26 | DeepSeek V4.1 Flash (low) · Antigravity | 0.89× | 0.83–0.96× | 5 | +2,287.9 | +2,193.7 | 86.7% | 13/13 |
| 27 | DeepSeek V4.1 Flash (low) · Grok Build | 0.90× | 0.86–0.99× | 5 | +2,428.7 | +2,220.7 | 73.3% | 11/11 |
| 28 | DeepSeek V4.1 Flash (high) · Copilot CLI | 0.90× | — | 4 | +2,620.4 | +2,298.0 | 60.0% | 9/9 |
| 28 | DeepSeek V4.1 Flash (low) · Copilot CLI | 0.90× | 0.85–1.00× | 5 | +1,854.9 | +2,250.3 | 73.3% | 11/11 |
| 30 | DeepSeek V4.1 Flash (high) · Grok Build | 0.90× | 0.83–1.04× | 5 | +2,285.4 | +2,208.8 | 66.7% | 10/10 |
| 30 | GLM-5.3 Flash (high) · Copilot CLI | 0.90× | — | 3 | +1,520.3 | +2,387.7 | 53.3% | 7/8 |
| 32 | DeepSeek V4.1 Flash (low) · ZCode | 0.91× | — | 4 | +2,428.4 | +2,262.6 | 73.3% | 11/11 |
| 33 | DeepSeek V4.1 Flash (low) · DeepSeek Harness | 0.91× | 0.86–1.02× | 5 | +2,163.8 | +2,283.5 | 73.3% | 11/11 |
| 34 | DeepSeek V4.1 Flash (high) · Hermes | 0.92× | — | 4 | +2,234.5 | +2,270.0 | 66.7% | 10/10 |
| 34 | DeepSeek V4.1 Flash (high) · fx | 0.92× | 0.86–0.95× | 5 | +2,500.6 | +2,253.3 | 73.3% | 11/11 |
| 36 | GLM-5.3 Flash (high) · Cline | 0.92× | — | 4 | +1,566.8 | +2,033.2 | 66.7% | 10/10 |
| 36 | Qwen4-35B-A3B (high) · Codex | 0.92× | — | 4 | +2,026.1 | +2,020.1 | 46.7% | 7/7 |
| 38 | DeepSeek V4.1 Flash (low) · fx | 0.92× | — | 4 | +2,466.8 | +2,282.1 | 73.3% | 11/11 |
| 39 | DeepSeek V4.1 Flash (low) · pi | 0.93× | 0.84–1.10× | 5 | +2,266.7 | +2,465.9 | 66.7% | 10/10 |
| 39 | Qwen4-35B-A3B (high) · OpenClaw | 0.93× | — | 4 | +1,585.0 | +2,681.9 | 46.7% | 7/7 |
| 41 | DeepSeek V4.1 Flash (high) · OpenClaw | 0.93× | 0.91–0.97× | 5 | +2,140.2 | +2,307.4 | 80.0% | 12/12 |
| 41 | Qwen4-35B-A3B (high) · oh-my-pi | 0.93× | — | 3 | +1,591.0 | +2,736.9 | 46.7% | 7/7 |
| 43 | GLM-5.3 Flash (low) · Claude Code | 0.94× | — | 4 | +1,687.6 | +2,321.7 | 46.7% | 7/7 |
| 43 | GLM-5.3 Flash (low) · Cline | 0.94× | — | 4 | +1,638.4 | +2,177.9 | 46.7% | 7/7 |
| 45 | Qwen4-35B-A3B (high) · Reasonix | 0.94× | — | 3 | +1,661.9 | +2,546.9 | 53.3% | 8/8 |
| 46 | DeepSeek V4.1 Flash (high) · OpenCode | 0.95× | 0.88–1.05× | 5 | +2,267.3 | +2,346.5 | 73.3% | 11/11 |
| 46 | GLM-5.3 Flash (low) · Codex | 0.95× | — | 3 | +1,578.0 | +1,892.3 | 26.7% | 4/4 |
| 48 | DeepSeek V4.1 Flash (low) · Codex | 0.95× | — | 4 | +2,434.0 | +2,349.3 | 60.0% | 9/9 |
| 49 | GLM-5.3 Flash (high) · Mistral Vibe | 0.95× | — | 4 | +2,045.0 | +2,422.3 | 53.3% | 8/8 |
| 50 | GLM-5.3 Flash (low) · fx | 0.95× | — | 4 | +1,821.7 | +2,439.3 | 46.7% | 7/7 |
| 51 | GLM-5.3 Flash (high) · fx | 0.96× | — | 3 | +1,799.5 | +2,472.7 | 40.0% | 6/6 |
| 52 | DeepSeek V4.1 Flash (high) · ZCode | 0.96× | — | 4 | +2,463.0 | +2,390.4 | 60.0% | 9/9 |
| 53 | DeepSeek V4.1 Flash (high) · Mistral Vibe | 0.97× | 0.86–1.05× | 5 | +2,422.3 | +2,401.7 | 66.7% | 10/10 |
| 54 | DeepSeek V4.1 Flash (low) · Claude Code | 0.97× | 0.83–1.25× | 5 | +2,116.3 | +2,321.7 | 60.0% | 9/9 |
| 55 | DeepSeek V4.1 Flash (low) · Kimi Code | 0.97× | 0.90–1.01× | 5 | +2,633.8 | +2,434.3 | 53.3% | 8/8 |
| 56 | DeepSeek V4.1 Flash (high) · Kimi Code | 0.98× | — | 4 | +1,855.7 | +2,383.5 | 46.7% | 7/7 |
| 57 | GLM-5.3 Flash (high) · Qwen Code | 0.98× | — | 4 | +2,248.7 | +2,300.9 | 46.7% | 7/7 |
| 58 | GLM-5.3 Flash (low) · ZCode | 0.98× | — | 3 | +1,769.3 | +2,343.7 | 40.0% | 6/6 |
| 59 | DeepSeek V4.1 Flash (low) · mini-SWE-agent | 0.98× | 0.87–1.16× | 5 | +2,594.9 | +2,426.5 | 80.0% | 12/12 |
| 60 | DeepSeek V4.1 Flash (low) · OpenClaw | 0.99× | 0.91–1.22× | 5 | +2,444.6 | +2,419.7 | 66.7% | 10/10 |
| 61 | GLM-5.3 Flash (high) · Reasonix | 0.99× | — | 3 | +1,781.5 | +2,559.2 | 40.0% | 6/6 |
| 62 | Ripple-65B Preview · Codex | 0.99× | — | 4 | +2,430.1 | +2,690.3 | 46.7% | 7/7 |
| 63 | GLM-5.3 Flash (high) · OpenCode | 1.00× | — | 4 | +2,017.4 | +2,415.3 | 60.0% | 9/9 |
| 64 | DeepSeek V4.1 Flash (low) · Qwen Code | 1.00× | — | 4 | +2,577.8 | +2,463.0 | 80.0% | 12/12 |
| 65 | DeepSeek V4.1 Flash (low) · OpenCode | 1.00× | 0.93–1.10× | 5 | +2,259.2 | +2,408.1 | 86.7% | 13/13 |
| 66 | GLM-5.3 Flash (high) · Claude Code | 1.00× | — | 4 | +2,375.1 | +2,516.9 | 66.7% | 10/10 |
| 67 | DeepSeek V4.1 Flash (high) · oh-my-pi | 1.00× | — | 4 | +1,819.0 | +2,397.3 | 60.0% | 9/9 |
| 68 | GLM-5.3 Flash (high) · Grok Build | 1.01× | 0.91–1.07× | 5 | +2,005.8 | +2,498.7 | 73.3% | 11/11 |
| 69 | Inkling 2 Mini (max) · Cline | 1.02× | — | 3 | +2,815.1 | +2,751.3 | 53.3% | 8/8 |
| 70 | DeepSeek V4.1 Flash (high) · Antigravity | 1.03× | 0.91–1.23× | 5 | +2,610.4 | +2,499.6 | 66.7% | 10/10 |
| 71 | GLM-5.3 Flash (high) · OpenClaw | 1.03× | — | 3 | +1,655.5 | +2,517.7 | 53.3% | 8/8 |
| 72 | Qwen4-35B-A3B (high) · ZCode | 1.03× | 0.80–1.18× | 5 | +1,938.4 | +2,430.7 | 73.3% | 11/11 |
| 73 | Inkling 2 Mini (max) · oh-my-pi | 1.03× | — | 4 | +2,570.7 | +2,481.6 | 60.0% | 9/9 |
| 74 | Inkling 2 Mini (max) · DeepSeek Harness | 1.04× | — | 4 | +2,620.0 | +2,583.3 | 60.0% | 9/9 |
| 75 | Ripple-65B Preview · DeepSeek Harness | 1.04× | — | 3 | +2,970.8 | +2,064.1 | 26.7% | 4/4 |
| 76 | Qwen4-35B-A3B (high) · Cline | 1.05× | 0.85–1.15× | 5 | +2,060.6 | +2,476.7 | 66.7% | 10/10 |
| 77 | GLM-5.3 Flash (high) · Hermes | 1.05× | — | 4 | +2,285.6 | +2,609.0 | 53.3% | 8/8 |
| 78 | Inkling 2 Mini (max) · Antigravity | 1.06× | 0.97–1.11× | 5 | +2,434.6 | +2,539.9 | 46.7% | 7/7 |
| 79 | Qwen4-35B-A3B (high) · Kimi Code | 1.06× | — | 4 | +2,333.0 | +2,574.2 | 46.7% | 7/7 |
| 79 | Ripple-65B Preview · OpenHands SDK | 1.06× | — | 3 | +3,032.5 | +1,931.3 | 26.7% | 4/4 |
| 81 | Inkling 2 Mini (max) · Grok Build | 1.06× | — | 3 | +1,974.4 | +2,649.7 | 46.7% | 7/7 |
| 82 | Ripple-65B Preview · Kimi Code | 1.07× | — | 4 | +3,080.5 | +2,599.9 | 53.3% | 8/8 |
| 83 | Inkling 2 Mini (max) · Reasonix | 1.07× | — | 3 | +1,929.7 | +1,826.7 | 40.0% | 6/6 |
| 84 | Inkling 2 Mini (max) · mini-SWE-agent | 1.07× | — | 4 | +3,131.8 | +2,662.1 | 60.0% | 9/9 |
| 85 | Qwen4-35B-A3B (high) · Grok Build | 1.08× | — | 3 | +1,881.5 | +2,912.9 | 53.3% | 8/8 |
| 86 | Qwen4-35B-A3B (high) · Hermes | 1.08× | 0.94–1.19× | 5 | +2,586.3 | +2,716.1 | 73.3% | 11/11 |
| 87 | DeepSeek V4.1 Flash (high) · Reasonix | 1.09× | — | 4 | +2,410.4 | +2,337.1 | 46.7% | 7/7 |
| 88 | DeepSeek V4.1 Flash (high) · pi | 1.09× | 0.93–1.40× | 5 | +2,777.7 | +2,448.1 | 73.3% | 11/11 |
| 88 | Inkling 2 Mini (max) · OpenHands SDK | 1.09× | — | 3 | +2,996.0 | +2,014.3 | 26.7% | 4/4 |
| 88 | Inkling 2 Mini (max) · ZCode | 1.09× | — | 3 | +3,450.1 | +2,524.2 | 53.3% | 8/8 |
| 91 | GLM-5.3 Flash (high) · Kimi Code | 1.09× | — | 4 | +2,245.9 | +2,636.7 | 53.3% | 8/8 |
| 92 | Inkling 2 Mini (max) · Copilot CLI | 1.10× | — | 4 | +3,065.4 | +2,674.5 | 53.3% | 8/8 |
| 92 | Inkling 2 Mini (max) · Kimi Code | 1.10× | 0.98–1.19× | 5 | +2,950.6 | +2,719.1 | 80.0% | 12/12 |
| 94 | GLM-5.3 Flash (low) · mini-SWE-agent | 1.11× | — | 4 | +1,921.3 | +2,538.5 | 60.0% | 9/9 |
| 95 | GLM-5.3 Flash (high) · mini-SWE-agent | 1.11× | — | 4 | +2,007.5 | +2,594.8 | 73.3% | 11/11 |
| 96 | DeepSeek V4.1 Flash (high) · mini-SWE-agent | 1.11× | 0.94–1.40× | 5 | +2,692.3 | +2,714.6 | 86.7% | 13/13 |
| 97 | GLM-5.3 Flash (high) · DeepSeek Harness | 1.11× | 0.98–1.23× | 5 | +2,864.3 | +2,836.1 | 66.7% | 10/10 |
| 97 | Inkling 2 Mini (max) · Codex | 1.11× | — | 4 | +2,744.8 | +2,475.8 | 40.0% | 6/6 |
| 99 | Qwen4-35B-A3B (high) · Antigravity | 1.11× | — | 3 | +1,916.0 | +2,680.4 | 53.3% | 8/8 |
| 100 | Qwen4-35B-A3B (high) · Copilot CLI | 1.11× | — | 4 | +2,145.7 | +2,415.7 | 60.0% | 9/9 |
| 101 | Ripple-65B Preview · Grok Build | 1.11× | — | 4 | +2,365.1 | +2,731.7 | 60.0% | 9/9 |
| 102 | Inkling 2 Mini (max) · OpenCode | 1.12× | — | 4 | +2,708.4 | +2,727.8 | 46.7% | 7/7 |
| 103 | Ripple-65B Preview · Antigravity | 1.12× | — | 3 | +1,961.3 | +2,699.4 | 46.7% | 7/7 |
| 104 | Inkling 2 Mini (max) · OpenClaw | 1.12× | — | 4 | +2,898.5 | +2,485.1 | 53.3% | 8/8 |
| 105 | Inkling 2 Mini (max) · Claude Code | 1.13× | — | 4 | +2,476.7 | +2,437.9 | 46.7% | 7/7 |
| 106 | GLM-5.3 Flash (high) · pi | 1.14× | — | 4 | +2,305.3 | +2,569.5 | 60.0% | 9/9 |
| 107 | GLM-5.3 Flash (high) · Antigravity | 1.14× | — | 3 | +2,062.7 | +2,738.3 | 46.7% | 7/7 |
| 108 | Ripple-65B Preview · OpenCode | 1.15× | — | 3 | +2,058.8 | +2,576.2 | 40.0% | 6/6 |
| 109 | Ripple-65B Preview · oh-my-pi | 1.15× | — | 4 | +2,560.9 | +2,634.9 | 53.3% | 8/8 |
| 110 | Qwen4-35B-A3B (high) · OpenHands SDK | 1.15× | — | 4 | +2,534.7 | +2,886.9 | 46.7% | 7/7 |
| 111 | Qwen4-35B-A3B (high) · Qwen Code | 1.16× | — | 4 | +2,610.0 | +2,760.5 | 73.3% | 11/11 |
| 112 | Inkling 2 Mini (max) · pi | 1.19× | — | 4 | +2,891.6 | +3,000.9 | 46.7% | 7/7 |
| 113 | Qwen4-35B-A3B (high) · Claude Code | 1.22× | — | 4 | +2,810.6 | +2,916.7 | 73.3% | 11/11 |
| 114 | Qwen4-35B-A3B (high) · fx | 1.25× | — | 3 | +2,358.4 | +2,197.7 | 33.3% | 5/5 |
| 115 | Ripple-65B Preview · Hermes | 1.28× | — | 3 | +2,138.0 | +2,363.1 | 40.0% | 6/6 |
| 116 | Qwen4-35B-A3B (high) · OpenCode | 1.31× | 0.98–1.57× | 5 | +2,737.4 | +2,632.3 | 53.3% | 8/8 |
| 117 | Qwen4-35B-A3B (high) · DeepSeek Harness | 1.36× | — | 4 | +3,278.4 | +3,031.2 | 60.0% | 9/9 |
| 118 | Ripple-65B Preview · pi | 1.37× | — | 3 | +2,503.2 | +2,788.6 | 40.0% | 6/6 |
| — | GLM-5.3 Flash (high) · ZCode | 0.85× | — | 2 | +1,566.8 | +2,397.4 | 33.3% | 5/5 |
| — | GLM-5.3 Flash (high) · oh-my-pi | 0.99× | — | 2 | +1,808.8 | +2,314.3 | 40.0% | 6/6 |
| — | GLM-5.3 Flash (low) · Copilot CLI | 0.80× | — | 2 | +1,469.5 | +2,184.7 | 26.7% | 4/4 |
| — | GLM-5.3 Flash (low) · Grok Build | 0.80× | — | 2 | +1,469.2 | +2,059.3 | 40.0% | 6/6 |
| — | GLM-5.3 Flash (low) · Mistral Vibe | 0.92× | — | 2 | +1,737.3 | +1,790.2 | 20.0% | 3/3 |
| — | GLM-5.3 Flash (low) · OpenHands SDK | 0.80× | — | 2 | +1,457.3 | +1,954.9 | 40.0% | 6/6 |
| — | GLM-5.3 Flash (low) · Reasonix | 0.88× | — | 2 | +1,601.2 | +2,269.5 | 40.0% | 6/6 |
| — | GLM-5.3 Flash (low) · oh-my-pi | 0.97× | — | 2 | +1,849.3 | +2,249.7 | 20.0% | 3/3 |
| — | Inkling 2 Mini (max) · Hermes | 1.08× | — | 2 | +2,166.2 | +2,606.6 | 26.7% | 4/4 |
| — | Inkling 2 Mini (max) · Mistral Vibe | — | — | — | — | +0.0 | 0.0% | 0/0 |
| — | Inkling 2 Mini (max) · Qwen Code | 1.22× | — | 1 | +2,573.0 | +538.2 | 6.7% | 1/1 |
| — | Inkling 2 Mini (max) · fx | — | — | — | — | +359.9 | 0.0% | 0/0 |
| — | Ripple-65B Preview · Claude Code | 1.20× | — | 2 | +2,430.5 | +2,380.1 | 26.7% | 4/4 |
| — | Ripple-65B Preview · Cline | 1.15× | — | 2 | +2,290.2 | +2,200.3 | 26.7% | 4/4 |
| — | Ripple-65B Preview · Copilot CLI | 1.35× | — | 1 | +2,862.7 | +2,435.5 | 20.0% | 3/3 |
| — | Ripple-65B Preview · Mistral Vibe | 0.93× | — | 2 | +1,625.0 | +1,098.4 | 13.3% | 2/2 |
| — | Ripple-65B Preview · OpenClaw | 1.26× | — | 1 | +2,675.0 | +831.4 | 13.3% | 2/2 |
| — | Ripple-65B Preview · Qwen Code | 0.92× | — | 2 | +1,731.7 | +2,152.2 | 20.0% | 3/3 |
| — | Ripple-65B Preview · Reasonix | 1.12× | — | 2 | +2,262.5 | +1,611.9 | 26.7% | 4/4 |
| — | Ripple-65B Preview · ZCode | — | — | — | — | — | 60.0% | 0/9 |
| — | Ripple-65B Preview · fx | 1.34× | — | 1 | +2,844.7 | +1,663.3 | 20.0% | 3/3 |
| — | Ripple-65B Preview · mini-SWE-agent | 1.80× | — | 2 | +3,407.0 | +2,327.2 | 20.0% | 3/3 |
