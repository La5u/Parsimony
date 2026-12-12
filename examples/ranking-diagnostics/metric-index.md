# Metric robustness for index

137 of 140 setups rank with all language boards represented and at least 15 shared tasks. Lower ratios rank first.

Each setup keeps the same solved tasks across metrics. Different setups can solve different tasks. Successful full-file, in-scope attempts are averaged per task. Each language divides the sum of these means by the sum of human changes, then task counts weight the language ratios.

A missing scalar drops the whole task. A nonpositive human total drops that language for the setup across all metrics. Missing or unmeasured solutions never count as zero. Small positive totals can amplify signed changes, especially complexity.

## Effect of filtering

Net ratios, task counts and ranks match the site baseline.

## Comparison on shared tasks

Spearman compares three-decimal ratios with net units using average ranks for ties. A constant or undersized sample has no correlation. Top three and shifts use competition ranks.

The first correlation uses tasks shared across all five metrics. The pairwise columns require only net units and the row metric, so an unavailable third metric cannot change the comparison. Shifts and top-three changes use the five-metric task set.

| Metric | Spearman | Pairwise Spearman | Pairwise setups | Largest shift | Top three (ties included) | Entered | Left |
|---|---:|---:|---:|---:|---|---|---|
| net_units | 1.000 | — | — | 0 | GLM-5.3 Flash (low) · Codex, GLM-5.3 Flash (high) · Codex, GLM-5.3 Flash (low) · Grok Build | — | — |
| units_added | 0.998 | 0.998 | 137 | 8 | GLM-5.3 Flash (low) · Codex, GLM-5.3 Flash (high) · Codex, GLM-5.3 Flash (low) · Mistral Vibe | GLM-5.3 Flash (low) · Mistral Vibe | GLM-5.3 Flash (low) · Grok Build |
| churn | 0.995 | 0.995 | 137 | 16 | GLM-5.3 Flash (low) · Codex, GLM-5.3 Flash (low) · Mistral Vibe, GLM-5.3 Flash (high) · Codex, GLM-5.3 Flash (low) · Grok Build | GLM-5.3 Flash (low) · Mistral Vibe | — |
| net_tokens | 0.999 | 0.999 | 137 | 7 | GLM-5.3 Flash (low) · Codex, GLM-5.3 Flash (high) · Codex, GLM-5.3 Flash (low) · Grok Build, GLM-5.3 Flash (low) · Mistral Vibe | GLM-5.3 Flash (low) · Mistral Vibe | — |
| complexity_delta | 0.983 | 0.983 | 137 | 24 | GLM-5.3 Flash (low) · Codex, GLM-5.3 Flash (low) · Qwen Code, GLM-5.3 Flash (low) · Grok Build | GLM-5.3 Flash (low) · Qwen Code | GLM-5.3 Flash (high) · Codex |

## Ranks by setup

| Setup | Tasks | net_units | units_added | churn | net_tokens | complexity_delta |
|---|---:|---:|---:|---:|---:|---:|
| GLM-5.3 Flash (low) · Codex | 54 | 1 | 1 | 1 | 1 | 1 |
| GLM-5.3 Flash (high) · Codex | 66 | 2 | 2 | 3 | 2 | 4 |
| GLM-5.3 Flash (low) · Grok Build | 84 | 3 | 4 | 3 | 3 | 3 |
| GLM-5.3 Flash (low) · Mistral Vibe | 77 | 4 | 3 | 2 | 3 | 13 |
| Qwen4-35B-A3B (high) · Mistral Vibe | 74 | 5 | 5 | 5 | 5 | 10 |
| GLM-5.3 Flash (low) · Qwen Code | 80 | 6 | 7 | 8 | 6 | 2 |
| GLM-5.3 Flash (low) · Kimi Code | 80 | 7 | 6 | 5 | 6 | 5 |
| GLM-5.3 Flash (low) · pi | 81 | 8 | 8 | 10 | 6 | 8 |
| GLM-5.3 Flash (low) · Hermes | 79 | 9 | 8 | 8 | 9 | 12 |
| GLM-5.3 Flash (low) · Cline | 77 | 10 | 10 | 10 | 10 | 16 |
| GLM-5.3 Flash (low) · ZCode | 82 | 11 | 13 | 13 | 14 | 8 |
| GLM-5.3 Flash (low) · OpenHands SDK | 72 | 12 | 10 | 7 | 11 | 11 |
| GLM-5.3 Flash (low) · Reasonix | 75 | 12 | 12 | 10 | 13 | 7 |
| GLM-5.3 Flash (low) · Copilot CLI | 76 | 14 | 14 | 14 | 11 | 13 |
| GLM-5.3 Flash (low) · oh-my-pi | 76 | 15 | 15 | 15 | 15 | 6 |
| DeepSeek V4.1 Flash (low) · Mistral Vibe | 85 | 16 | 17 | 17 | 16 | 13 |
| GLM-5.3 Flash (low) · fx | 83 | 17 | 16 | 16 | 17 | 17 |
| GLM-5.3 Flash (low) · Claude Code | 80 | 18 | 18 | 19 | 19 | 21 |
| DeepSeek V4.1 Flash (low) · Reasonix | 77 | 19 | 20 | 21 | 18 | 18 |
| GLM-5.3 Flash (low) · OpenCode | 84 | 20 | 19 | 18 | 21 | 20 |
| DeepSeek V4.1 Flash (low) · Cline | 81 | 21 | 22 | 24 | 19 | 23 |
| GLM-5.3 Flash (low) · Antigravity | 81 | 22 | 21 | 20 | 22 | 29 |
| GLM-5.3 Flash (low) · OpenClaw | 81 | 22 | 22 | 21 | 22 | 18 |
| Qwen4-35B-A3B (high) · mini-SWE-agent | 82 | 24 | 24 | 21 | 24 | 28 |
| DeepSeek V4.1 Flash (low) · Qwen Code | 84 | 25 | 25 | 25 | 25 | 24 |
| DeepSeek V4.1 Flash (high) · Cline | 83 | 26 | 26 | 26 | 28 | 31 |
| GLM-5.3 Flash (high) · ZCode | 81 | 26 | 28 | 28 | 29 | 25 |
| DeepSeek V4.1 Flash (low) · Hermes | 77 | 28 | 27 | 27 | 26 | 39 |
| DeepSeek V4.1 Flash (high) · Qwen Code | 87 | 29 | 29 | 29 | 27 | 21 |
| DeepSeek V4.1 Flash (low) · OpenHands SDK | 91 | 30 | 30 | 29 | 30 | 33 |
| DeepSeek V4.1 Flash (high) · Mistral Vibe | 82 | 31 | 30 | 29 | 31 | 27 |
| DeepSeek V4.1 Flash (low) · Claude Code | 87 | 32 | 32 | 34 | 32 | 37 |
| GLM-5.3 Flash (high) · oh-my-pi | 81 | 32 | 40 | 44 | 35 | 26 |
| Qwen4-35B-A3B (high) · Cline | 79 | 34 | 32 | 34 | 32 | 53 |
| DeepSeek V4.1 Flash (high) · Claude Code | 88 | 35 | 36 | 37 | 36 | 41 |
| DeepSeek V4.1 Flash (high) · Kimi Code | 93 | 35 | 38 | 38 | 34 | 37 |
| DeepSeek V4.1 Flash (low) · Copilot CLI | 80 | 37 | 32 | 32 | 36 | 50 |
| DeepSeek V4.1 Flash (high) · Reasonix | 80 | 38 | 36 | 36 | 39 | 47 |
| DeepSeek V4.1 Flash (high) · oh-my-pi | 84 | 38 | 44 | 54 | 40 | 34 |
| DeepSeek V4.1 Flash (low) · OpenClaw | 86 | 38 | 35 | 33 | 40 | 48 |
| DeepSeek V4.1 Flash (low) · oh-my-pi | 82 | 38 | 39 | 39 | 38 | 41 |
| DeepSeek V4.1 Flash (low) · Kimi Code | 88 | 42 | 41 | 40 | 42 | 44 |
| GLM-5.3 Flash (high) · Antigravity | 84 | 42 | 41 | 41 | 43 | 44 |
| DeepSeek V4.1 Flash (high) · OpenHands SDK | 87 | 44 | 43 | 44 | 43 | 35 |
| DeepSeek V4.1 Flash (high) · Codex | 90 | 45 | 47 | 51 | 45 | 36 |
| DeepSeek V4.1 Flash (low) · Codex | 89 | 45 | 49 | 56 | 46 | 41 |
| DeepSeek V4.1 Flash (low) · fx | 85 | 47 | 47 | 46 | 46 | 50 |
| GLM-5.3 Flash (high) · Copilot CLI | 86 | 47 | 44 | 42 | 51 | 48 |
| DeepSeek V4.1 Flash (high) · Copilot CLI | 85 | 49 | 52 | 51 | 49 | 52 |
| GLM-5.3 Flash (high) · Cline | 85 | 49 | 49 | 46 | 51 | 62 |
| Qwen4-35B-A3B (high) · OpenClaw | 84 | 49 | 49 | 49 | 49 | 59 |
| Qwen4-35B-A3B (high) · pi | 69 | 49 | 46 | 42 | 46 | 30 |
| GLM-5.3 Flash (high) · Kimi Code | 87 | 53 | 52 | 49 | 55 | 44 |
| Qwen4-35B-A3B (high) · Codex | 73 | 53 | 54 | 54 | 53 | 66 |
| GLM-5.3 Flash (high) · Qwen Code | 82 | 55 | 54 | 48 | 53 | 54 |
| DeepSeek V4.1 Flash (high) · Grok Build | 89 | 56 | 59 | 62 | 55 | 32 |
| GLM-5.3 Flash (high) · Claude Code | 82 | 57 | 56 | 58 | 57 | 62 |
| Qwen4-35B-A3B (high) · Qwen Code | 83 | 58 | 61 | 63 | 58 | 39 |
| Qwen4-35B-A3B (high) · oh-my-pi | 84 | 58 | 57 | 57 | 59 | 64 |
| DeepSeek V4.1 Flash (low) · Antigravity | 88 | 60 | 60 | 58 | 59 | 65 |
| GLM-5.3 Flash (high) · OpenCode | 89 | 61 | 57 | 51 | 61 | 59 |
| GLM-5.3 Flash (high) · OpenHands SDK | 82 | 62 | 63 | 61 | 66 | 68 |
| DeepSeek V4.1 Flash (high) · ZCode | 90 | 63 | 70 | 74 | 64 | 58 |
| DeepSeek V4.1 Flash (low) · ZCode | 87 | 63 | 61 | 60 | 62 | 71 |
| GLM-5.3 Flash (high) · Mistral Vibe | 84 | 63 | 64 | 65 | 64 | 59 |
| Qwen4-35B-A3B (high) · Copilot CLI | 79 | 66 | 64 | 64 | 69 | 67 |
| DeepSeek V4.1 Flash (high) · OpenClaw | 90 | 67 | 70 | 73 | 66 | 71 |
| GLM-5.3 Flash (high) · Reasonix | 79 | 67 | 66 | 66 | 66 | 69 |
| DeepSeek V4.1 Flash (low) · Grok Build | 89 | 69 | 67 | 70 | 63 | 70 |
| Qwen4-35B-A3B (high) · Antigravity | 79 | 70 | 67 | 67 | 71 | 76 |
| DeepSeek V4.1 Flash (high) · fx | 85 | 71 | 75 | 75 | 73 | 74 |
| GLM-5.3 Flash (high) · Grok Build | 85 | 71 | 70 | 70 | 71 | 55 |
| Qwen4-35B-A3B (high) · Reasonix | 77 | 71 | 67 | 67 | 74 | 73 |
| DeepSeek V4.1 Flash (high) · OpenCode | 90 | 74 | 76 | 78 | 70 | 82 |
| GLM-5.3 Flash (low) · DeepSeek Harness | 82 | 75 | 73 | 69 | 74 | 82 |
| GLM-5.3 Flash (high) · pi | 81 | 76 | 74 | 70 | 76 | 55 |
| DeepSeek V4.1 Flash (high) · Antigravity | 88 | 77 | 77 | 75 | 76 | 57 |
| DeepSeek V4.1 Flash (high) · Hermes | 84 | 77 | 78 | 80 | 76 | 74 |
| DeepSeek V4.1 Flash (low) · OpenCode | 85 | 79 | 79 | 78 | 79 | 79 |
| GLM-5.3 Flash (high) · OpenClaw | 81 | 80 | 80 | 82 | 81 | 79 |
| GLM-5.3 Flash (high) · fx | 88 | 80 | 82 | 85 | 80 | 78 |
| Qwen4-35B-A3B (high) · ZCode | 83 | 82 | 82 | 81 | 85 | 84 |
| DeepSeek V4.1 Flash (high) · DeepSeek Harness | 90 | 83 | 89 | 90 | 82 | 88 |
| Qwen4-35B-A3B (high) · Hermes | 81 | 83 | 84 | 85 | 85 | 89 |
| Qwen4-35B-A3B (high) · OpenHands SDK | 86 | 83 | 85 | 87 | 85 | 77 |
| DeepSeek V4.1 Flash (low) · pi | 85 | 86 | 92 | 94 | 84 | 93 |
| Qwen4-35B-A3B (high) · Kimi Code | 80 | 86 | 86 | 88 | 88 | 87 |
| Ripple-65B Preview · Mistral Vibe | 54 | 88 | 80 | 75 | 83 | 92 |
| DeepSeek V4.1 Flash (low) · DeepSeek Harness | 88 | 89 | 90 | 90 | 90 | 84 |
| GLM-5.3 Flash (low) · mini-SWE-agent | 83 | 90 | 86 | 82 | 92 | 96 |
| Qwen4-35B-A3B (high) · fx | 83 | 90 | 86 | 82 | 91 | 91 |
| GLM-5.3 Flash (high) · Hermes | 88 | 92 | 92 | 92 | 94 | 79 |
| Ripple-65B Preview · Qwen Code | 62 | 92 | 91 | 89 | 89 | 96 |
| Qwen4-35B-A3B (high) · OpenCode | 78 | 94 | 95 | 94 | 95 | 86 |
| Ripple-65B Preview · OpenClaw | 52 | 95 | 94 | 93 | 92 | 99 |
| DeepSeek V4.1 Flash (high) · pi | 83 | 96 | 97 | 98 | 97 | 98 |
| Qwen4-35B-A3B (high) · Claude Code | 84 | 97 | 96 | 96 | 96 | 93 |
| Qwen4-35B-A3B (high) · Grok Build | 87 | 98 | 99 | 99 | 100 | 90 |
| Inkling 2 Mini (max) · Qwen Code | 31 | 99 | 97 | 97 | 98 | 108 |
| Ripple-65B Preview · fx | 66 | 100 | 100 | 101 | 99 | 103 |
| GLM-5.3 Flash (high) · DeepSeek Harness | 85 | 101 | 101 | 100 | 101 | 95 |
| DeepSeek V4.1 Flash (high) · mini-SWE-agent | 84 | 102 | 102 | 102 | 102 | 100 |
| Inkling 2 Mini (max) · oh-my-pi | 62 | 103 | 103 | 104 | 103 | 105 |
| Inkling 2 Mini (max) · Grok Build | 58 | 104 | 104 | 106 | 104 | 106 |
| DeepSeek V4.1 Flash (low) · mini-SWE-agent | 87 | 105 | 104 | 103 | 106 | 111 |
| Inkling 2 Mini (max) · Antigravity | 61 | 106 | 106 | 108 | 105 | 109 |
| Inkling 2 Mini (max) · ZCode | 60 | 107 | 111 | 113 | 107 | 102 |
| Ripple-65B Preview · oh-my-pi | 67 | 108 | 107 | 105 | 110 | 107 |
| Inkling 2 Mini (max) · OpenClaw | 64 | 109 | 114 | 117 | 111 | 109 |
| Ripple-65B Preview · Antigravity | 74 | 109 | 112 | 112 | 113 | 101 |
| Inkling 2 Mini (max) · OpenCode | 66 | 111 | 110 | 110 | 107 | 113 |
| Inkling 2 Mini (max) · Claude Code | 62 | 112 | 108 | 107 | 112 | 117 |
| Ripple-65B Preview · Cline | 66 | 112 | 109 | 108 | 113 | 127 |
| Inkling 2 Mini (max) · OpenHands SDK | 49 | 114 | 113 | 111 | 107 | 114 |
| Ripple-65B Preview · Kimi Code | 75 | 115 | 116 | 115 | 115 | 104 |
| Inkling 2 Mini (max) · Hermes | 63 | 116 | 114 | 113 | 116 | 125 |
| Inkling 2 Mini (max) · pi | 64 | 117 | 117 | 120 | 116 | 116 |
| Inkling 2 Mini (max) · Cline | 65 | 118 | 119 | 119 | 118 | 114 |
| Inkling 2 Mini (max) · Kimi Code | 64 | 119 | 122 | 124 | 119 | 122 |
| Inkling 2 Mini (max) · Copilot CLI | 63 | 120 | 121 | 120 | 119 | 124 |
| Ripple-65B Preview · pi | 73 | 120 | 118 | 116 | 121 | 121 |
| Inkling 2 Mini (max) · Codex | 62 | 122 | 122 | 123 | 122 | 118 |
| Inkling 2 Mini (max) · Reasonix | 40 | 123 | 120 | 117 | 122 | 123 |
| GLM-5.3 Flash (high) · mini-SWE-agent | 88 | 124 | 124 | 122 | 126 | 120 |
| Inkling 2 Mini (max) · mini-SWE-agent | 62 | 125 | 125 | 127 | 125 | 133 |
| Ripple-65B Preview · Grok Build | 71 | 125 | 128 | 129 | 124 | 129 |
| Ripple-65B Preview · OpenCode | 76 | 127 | 126 | 126 | 127 | 128 |
| Inkling 2 Mini (max) · DeepSeek Harness | 70 | 128 | 129 | 128 | 128 | 132 |
| Ripple-65B Preview · Reasonix | 57 | 128 | 126 | 125 | 131 | 119 |
| Ripple-65B Preview · DeepSeek Harness | 59 | 130 | 130 | 131 | 130 | 134 |
| Ripple-65B Preview · OpenHands SDK | 61 | 130 | 132 | 132 | 129 | 131 |
| Qwen4-35B-A3B (high) · DeepSeek Harness | 85 | 132 | 130 | 130 | 132 | 111 |
| Ripple-65B Preview · Hermes | 79 | 133 | 133 | 132 | 133 | 125 |
| Ripple-65B Preview · Claude Code | 64 | 134 | 134 | 134 | 133 | 130 |
| Ripple-65B Preview · Copilot CLI | 76 | 135 | 136 | 136 | 135 | 135 |
| Ripple-65B Preview · Codex | 77 | 136 | 135 | 135 | 136 | 136 |
| Ripple-65B Preview · mini-SWE-agent | 55 | 137 | 137 | 137 | 137 | 137 |
| Inkling 2 Mini (max) · Mistral Vibe | 0 | — | — | — | — | — |
| Inkling 2 Mini (max) · fx | 11 | — | — | — | — | — |
| Ripple-65B Preview · ZCode | 1 | — | — | — | — | — |
