# Same-task net ratio diagnostics

Panel: `hlb-deepswe-v1.1-python-140-pooled-80-20` · `same-task-net-diagnostics-v1`

These diagnostics do not change the website ranking. Lower footprint is not better coding quality.

## Coverage and influence

| Configuration | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range |
|---|---:|---:|---:|---:|---:|---:|
| GLM-5.3 Flash (low) · Codex | 0.836 | 19 | 29/30 | 0.088 | 1–1 | 1–1 |
| GLM-5.3 Flash (low) · Qwen Code | 0.864 | 26 | 45/45 | 0.067 | 2–4 | 2–4 |
| GLM-5.3 Flash (high) · Codex | 0.867 | 18 | 30/32 | 0.101 | 2–5 | 2–6 |
| GLM-5.3 Flash (low) · Grok Build | 0.870 | 29 | 52/52 | 0.060 | 2–5 | 2–5 |
| GLM-5.3 Flash (low) · OpenHands SDK | 0.879 | 24 | 49/50 | 0.072 | 4–9 | 4–9 |
| DeepSeek V4.1 Flash (low) · Cline | 0.883 | 26 | 55/57 | 0.065 | 5–10 | 5–10 |
| GLM-5.3 Flash (low) · Copilot CLI | 0.883 | 27 | 50/51 | 0.064 | 5–8 | 5–11 |
| GLM-5.3 Flash (low) · Mistral Vibe | 0.885 | 25 | 48/50 | 0.071 | 5–10 | 5–11 |
| GLM-5.3 Flash (low) · pi | 0.888 | 29 | 55/56 | 0.060 | 7–11 | 7–11 |
| GLM-5.3 Flash (low) · Cline | 0.893 | 25 | 42/43 | 0.068 | 8–14 | 8–14 |
| GLM-5.3 Flash (low) · fx | 0.897 | 25 | 51/51 | 0.068 | 10–14 | 9–14 |
| GLM-5.3 Flash (low) · Kimi Code | 0.902 | 27 | 52/54 | 0.064 | 11–16 | 11–18 |
| Qwen4-35B-A3B (high) · Mistral Vibe | 0.902 | 23 | 45/47 | 0.074 | 9–17 | 8–17 |
| GLM-5.3 Flash (low) · Hermes | 0.903 | 24 | 48/50 | 0.073 | 9–19 | 9–19 |
| GLM-5.3 Flash (low) · Reasonix | 0.904 | 25 | 42/42 | 0.068 | 5–22 | 5–22 |
| DeepSeek V4.1 Flash (low) · Mistral Vibe | 0.907 | 27 | 59/60 | 0.067 | 9–20 | 9–20 |
| DeepSeek V4.1 Flash (low) · Qwen Code | 0.909 | 28 | 59/61 | 0.062 | 13–23 | 13–23 |
| GLM-5.3 Flash (low) · Claude Code | 0.909 | 25 | 55/55 | 0.069 | 12–22 | 12–28 |
| GLM-5.3 Flash (low) · oh-my-pi | 0.913 | 23 | 42/43 | 0.079 | 11–24 | 11–31 |
| GLM-5.3 Flash (low) · OpenClaw | 0.913 | 25 | 51/52 | 0.071 | 16–22 | 17–24 |
| GLM-5.3 Flash (low) · ZCode | 0.915 | 26 | 54/55 | 0.071 | 15–26 | 15–26 |
| Qwen4-35B-A3B (high) · Cline | 0.920 | 25 | 45/48 | 0.069 | 19–27 | 19–29 |
| DeepSeek V4.1 Flash (low) · Reasonix | 0.921 | 25 | 46/49 | 0.069 | 11–35 | 11–38 |
| DeepSeek V4.1 Flash (high) · Kimi Code | 0.925 | 29 | 59/61 | 0.059 | 20–29 | 20–29 |
| GLM-5.3 Flash (low) · Antigravity | 0.925 | 24 | 43/44 | 0.072 | 19–28 | 19–28 |
| DeepSeek V4.1 Flash (high) · Qwen Code | 0.926 | 27 | 55/58 | 0.063 | 22–29 | 19–29 |
| GLM-5.3 Flash (low) · OpenCode | 0.927 | 25 | 51/53 | 0.069 | 22–29 | 20–29 |
| Qwen4-35B-A3B (high) · mini-SWE-agent | 0.930 | 24 | 43/45 | 0.075 | 21–33 | 21–36 |
| DeepSeek V4.1 Flash (low) · OpenHands SDK | 0.932 | 27 | 49/50 | 0.064 | 21–31 | 22–31 |
| DeepSeek V4.1 Flash (high) · Cline | 0.937 | 25 | 60/61 | 0.069 | 22–39 | 22–36 |
| DeepSeek V4.1 Flash (high) · Reasonix | 0.938 | 25 | 49/52 | 0.069 | 29–39 | 29–39 |
| DeepSeek V4.1 Flash (low) · Hermes | 0.938 | 26 | 54/57 | 0.065 | 28–38 | 25–38 |
| DeepSeek V4.1 Flash (low) · Copilot CLI | 0.942 | 23 | 53/56 | 0.072 | 25–41 | 16–41 |
| DeepSeek V4.1 Flash (high) · Mistral Vibe | 0.943 | 26 | 59/61 | 0.068 | 29–43 | 29–43 |
| DeepSeek V4.1 Flash (high) · oh-my-pi | 0.943 | 28 | 50/51 | 0.062 | 24–38 | 27–39 |
| GLM-5.3 Flash (high) · oh-my-pi | 0.947 | 27 | 58/59 | 0.066 | 31–41 | 31–41 |
| DeepSeek V4.1 Flash (high) · Codex | 0.948 | 28 | 61/65 | 0.063 | 31–44 | 31–44 |
| DeepSeek V4.1 Flash (high) · Grok Build | 0.948 | 29 | 58/60 | 0.060 | 25–41 | 25–41 |
| GLM-5.3 Flash (high) · Qwen Code | 0.949 | 28 | 59/60 | 0.062 | 34–41 | 34–46 |
| GLM-5.3 Flash (high) · ZCode | 0.951 | 28 | 58/58 | 0.058 | 33–44 | 33–49 |
| DeepSeek V4.1 Flash (high) · OpenHands SDK | 0.952 | 26 | 60/63 | 0.065 | 35–51 | 33–51 |
| Qwen4-35B-A3B (high) · pi | 0.954 | 20 | 34/37 | 0.075 | 35–49 | 35–52 |
| DeepSeek V4.1 Flash (low) · fx | 0.957 | 26 | 57/58 | 0.063 | 39–56 | 39–56 |
| GLM-5.3 Flash (high) · Hermes | 0.958 | 26 | 53/53 | 0.064 | 33–50 | 33–53 |
| DeepSeek V4.1 Flash (high) · Antigravity | 0.959 | 26 | 62/63 | 0.066 | 40–59 | 40–59 |
| DeepSeek V4.1 Flash (high) · Copilot CLI | 0.961 | 28 | 62/64 | 0.061 | 44–51 | 44–51 |
| DeepSeek V4.1 Flash (high) · OpenCode | 0.962 | 27 | 53/55 | 0.066 | 39–62 | 39–62 |
| DeepSeek V4.1 Flash (low) · Claude Code | 0.962 | 27 | 64/66 | 0.064 | 35–59 | 33–59 |
| DeepSeek V4.1 Flash (low) · Kimi Code | 0.962 | 26 | 60/62 | 0.065 | 36–54 | 36–54 |
| GLM-5.3 Flash (high) · Kimi Code | 0.962 | 29 | 61/63 | 0.060 | 41–57 | 40–60 |
| GLM-5.3 Flash (high) · Mistral Vibe | 0.968 | 27 | 57/57 | 0.065 | 35–60 | 35–60 |
| DeepSeek V4.1 Flash (high) · Claude Code | 0.970 | 28 | 67/68 | 0.063 | 47–57 | 47–58 |
| GLM-5.3 Flash (high) · Grok Build | 0.970 | 29 | 68/69 | 0.060 | 47–59 | 47–59 |
| DeepSeek V4.1 Flash (high) · OpenClaw | 0.971 | 27 | 58/61 | 0.062 | 49–62 | 49–62 |
| DeepSeek V4.1 Flash (low) · oh-my-pi | 0.972 | 26 | 52/54 | 0.065 | 39–70 | 39–70 |
| DeepSeek V4.1 Flash (high) · ZCode | 0.973 | 30 | 64/67 | 0.057 | 51–67 | 43–67 |
| Qwen4-35B-A3B (high) · Copilot CLI | 0.974 | 23 | 41/43 | 0.077 | 46–66 | 44–66 |
| Qwen4-35B-A3B (high) · Qwen Code | 0.975 | 25 | 52/55 | 0.070 | 45–68 | 39–68 |
| DeepSeek V4.1 Flash (low) · Grok Build | 0.976 | 27 | 63/64 | 0.065 | 51–65 | 50–65 |
| GLM-5.3 Flash (high) · Antigravity | 0.977 | 28 | 63/64 | 0.063 | 48–68 | 48–68 |
| DeepSeek V4.1 Flash (low) · OpenClaw | 0.979 | 25 | 48/51 | 0.070 | 38–71 | 38–71 |
| DeepSeek V4.1 Flash (low) · Antigravity | 0.980 | 30 | 68/70 | 0.058 | 55–73 | 55–73 |
| GLM-5.3 Flash (high) · Copilot CLI | 0.980 | 28 | 60/60 | 0.063 | 37–66 | 37–72 |
| GLM-5.3 Flash (high) · Reasonix | 0.981 | 29 | 54/54 | 0.060 | 52–68 | 52–73 |
| GLM-5.3 Flash (high) · fx | 0.984 | 29 | 66/67 | 0.060 | 60–69 | 59–69 |
| Qwen4-35B-A3B (high) · ZCode | 0.984 | 25 | 55/58 | 0.069 | 55–73 | 55–73 |
| DeepSeek V4.1 Flash (high) · Hermes | 0.985 | 27 | 55/58 | 0.064 | 55–75 | 55–75 |
| DeepSeek V4.1 Flash (low) · ZCode | 0.985 | 27 | 60/62 | 0.064 | 51–74 | 51–74 |
| GLM-5.3 Flash (high) · OpenCode | 0.989 | 28 | 61/62 | 0.062 | 61–82 | 63–74 |
| DeepSeek V4.1 Flash (high) · fx | 0.991 | 26 | 57/60 | 0.065 | 64–74 | 63–75 |
| Qwen4-35B-A3B (high) · Reasonix | 0.994 | 22 | 41/44 | 0.076 | 64–78 | 65–78 |
| Qwen4-35B-A3B (high) · Kimi Code | 0.996 | 27 | 50/53 | 0.063 | 65–82 | 65–82 |
| DeepSeek V4.1 Flash (low) · Codex | 0.997 | 27 | 53/55 | 0.064 | 64–82 | 64–82 |
| DeepSeek V4.1 Flash (low) · OpenCode | 0.997 | 27 | 60/62 | 0.064 | 67–78 | 67–78 |
| DeepSeek V4.1 Flash (low) · pi | 1.000 | 23 | 51/52 | 0.074 | 62–84 | 61–84 |
| GLM-5.3 Flash (high) · Claude Code | 1.000 | 27 | 64/65 | 0.066 | 60–81 | 60–81 |
| GLM-5.3 Flash (high) · OpenHands SDK | 1.000 | 23 | 52/53 | 0.073 | 49–84 | 49–84 |
| Qwen4-35B-A3B (high) · Codex | 1.001 | 21 | 42/43 | 0.082 | 70–88 | 70–88 |
| GLM-5.3 Flash (high) · pi | 1.003 | 27 | 62/62 | 0.064 | 69–86 | 69–83 |
| DeepSeek V4.1 Flash (low) · DeepSeek Harness | 1.008 | 25 | 52/53 | 0.071 | 68–85 | 63–88 |
| GLM-5.3 Flash (high) · OpenClaw | 1.008 | 28 | 61/62 | 0.061 | 65–90 | 65–91 |
| GLM-5.3 Flash (high) · Cline | 1.009 | 29 | 56/57 | 0.059 | 75–85 | 73–85 |
| Inkling 2 Mini (max) · ZCode | 1.010 | 16 | 25/26 | 0.103 | 77–87 | 77–87 |
| Qwen4-35B-A3B (high) · fx | 1.012 | 27 | 52/55 | 0.064 | 73–89 | 73–89 |
| Qwen4-35B-A3B (high) · oh-my-pi | 1.012 | 24 | 57/59 | 0.072 | 74–89 | 74–89 |
| GLM-5.3 Flash (low) · DeepSeek Harness | 1.014 | 27 | 55/55 | 0.065 | 80–89 | 80–89 |
| DeepSeek V4.1 Flash (high) · pi | 1.015 | 23 | 52/54 | 0.071 | 73–89 | 73–89 |
| Qwen4-35B-A3B (high) · OpenClaw | 1.016 | 27 | 58/61 | 0.065 | 79–91 | 79–91 |
| Qwen4-35B-A3B (high) · OpenHands SDK | 1.021 | 28 | 61/63 | 0.062 | 76–92 | 76–92 |
| DeepSeek V4.1 Flash (high) · DeepSeek Harness | 1.026 | 28 | 63/66 | 0.062 | 87–93 | 86–93 |
| Qwen4-35B-A3B (high) · Grok Build | 1.031 | 27 | 54/58 | 0.062 | 90–93 | 90–94 |
| Qwen4-35B-A3B (high) · Hermes | 1.032 | 23 | 47/50 | 0.072 | 87–93 | 87–93 |
| Qwen4-35B-A3B (high) · Antigravity | 1.043 | 25 | 50/53 | 0.069 | 92–95 | 92–96 |
| Qwen4-35B-A3B (high) · Claude Code | 1.048 | 26 | 53/56 | 0.067 | 93–97 | 93–100 |
| Ripple-65B Preview · oh-my-pi | 1.049 | 19 | 35/37 | 0.084 | 87–100 | 87–100 |
| Ripple-65B Preview · Mistral Vibe | 1.052 | 16 | 26/27 | 0.103 | 92–105 | 92–105 |
| Qwen4-35B-A3B (high) · OpenCode | 1.055 | 23 | 56/58 | 0.076 | 93–102 | 94–99 |
| Inkling 2 Mini (max) · Codex | 1.058 | 18 | 29/30 | 0.098 | 90–100 | 90–102 |
| Inkling 2 Mini (max) · Copilot CLI | 1.060 | 20 | 35/38 | 0.083 | 93–105 | 93–105 |
| Inkling 2 Mini (max) · Claude Code | 1.061 | 17 | 31/33 | 0.098 | 94–102 | 91–102 |
| GLM-5.3 Flash (high) · DeepSeek Harness | 1.070 | 29 | 71/71 | 0.060 | 96–105 | 96–105 |
| GLM-5.3 Flash (low) · mini-SWE-agent | 1.070 | 27 | 62/62 | 0.063 | 98–106 | 98–104 |
| DeepSeek V4.1 Flash (high) · mini-SWE-agent | 1.073 | 25 | 65/67 | 0.070 | 97–107 | 90–110 |
| Inkling 2 Mini (max) · Hermes | 1.073 | 17 | 28/30 | 0.097 | 92–111 | 92–109 |
| DeepSeek V4.1 Flash (low) · mini-SWE-agent | 1.083 | 26 | 54/55 | 0.066 | 100–109 | 100–109 |
| Inkling 2 Mini (max) · oh-my-pi | 1.083 | 17 | 32/34 | 0.105 | 99–111 | 99–111 |
| Inkling 2 Mini (max) · Grok Build | 1.092 | 17 | 32/33 | 0.098 | 105–112 | 105–113 |
| Inkling 2 Mini (max) · mini-SWE-agent | 1.092 | 16 | 26/27 | 0.100 | 105–112 | 105–112 |
| Ripple-65B Preview · OpenCode | 1.093 | 24 | 43/45 | 0.071 | 105–113 | 105–113 |
| Ripple-65B Preview · OpenClaw | 1.095 | 22 | 27/28 | 0.079 | 103–116 | 103–116 |
| Ripple-65B Preview · fx | 1.096 | 20 | 37/40 | 0.083 | 105–114 | 103–114 |
| Inkling 2 Mini (max) · Kimi Code | 1.097 | 16 | 28/30 | 0.108 | 105–115 | 105–115 |
| Inkling 2 Mini (max) · pi | 1.100 | 18 | 34/35 | 0.092 | 107–115 | 107–117 |
| Ripple-65B Preview · Qwen Code | 1.107 | 20 | 28/31 | 0.087 | 104–116 | 106–116 |
| Qwen4-35B-A3B (high) · DeepSeek Harness | 1.108 | 27 | 59/62 | 0.064 | 110–116 | 110–119 |
| Inkling 2 Mini (max) · OpenCode | 1.120 | 19 | 34/37 | 0.095 | 113–120 | 113–122 |
| Ripple-65B Preview · Reasonix | 1.120 | 19 | 29/31 | 0.081 | 109–120 | 109–122 |
| Inkling 2 Mini (max) · OpenClaw | 1.121 | 18 | 28/30 | 0.102 | 114–123 | 114–123 |
| Ripple-65B Preview · Grok Build | 1.123 | 21 | 42/45 | 0.079 | 116–122 | 114–123 |
| Ripple-65B Preview · Antigravity | 1.128 | 19 | 41/43 | 0.087 | 115–123 | 115–123 |
| Ripple-65B Preview · DeepSeek Harness | 1.131 | 18 | 34/36 | 0.088 | 116–123 | 113–123 |
| Ripple-65B Preview · Kimi Code | 1.138 | 23 | 47/49 | 0.069 | 119–126 | 119–126 |
| Ripple-65B Preview · pi | 1.142 | 22 | 43/46 | 0.077 | 117–126 | 116–126 |
| Inkling 2 Mini (max) · DeepSeek Harness | 1.149 | 20 | 39/41 | 0.086 | 115–128 | 114–126 |
| Ripple-65B Preview · OpenHands SDK | 1.156 | 19 | 26/28 | 0.089 | 122–129 | 122–129 |
| Inkling 2 Mini (max) · Cline | 1.160 | 17 | 32/33 | 0.097 | 122–128 | 120–128 |
| Inkling 2 Mini (max) · Antigravity | 1.161 | 17 | 26/27 | 0.097 | 121–128 | 112–128 |
| Ripple-65B Preview · Cline | 1.161 | 19 | 32/34 | 0.091 | 124–129 | 120–129 |
| Ripple-65B Preview · Hermes | 1.182 | 23 | 49/51 | 0.068 | 125–130 | 125–130 |
| GLM-5.3 Flash (high) · mini-SWE-agent | 1.199 | 27 | 61/64 | 0.065 | 129–131 | 127–131 |
| Ripple-65B Preview · Claude Code | 1.207 | 21 | 42/44 | 0.072 | 129–133 | 128–132 |
| Ripple-65B Preview · Codex | 1.221 | 24 | 46/48 | 0.070 | 131–133 | 128–133 |
| Ripple-65B Preview · Copilot CLI | 1.221 | 24 | 47/50 | 0.069 | 131–133 | 129–133 |
| Ripple-65B Preview · mini-SWE-agent | 1.496 | 19 | 29/31 | 0.090 | 134–134 | 131–134 |
| Inkling 2 Mini (max) · fx | 0.959 | 3 | 3/3 | 0.465 | — | — |
| Inkling 2 Mini (max) · Mistral Vibe | — | 0 | 0/0 | — | — | — |
| Inkling 2 Mini (max) · OpenHands SDK | 1.109 | 14 | 24/25 | 0.120 | — | — |
| Inkling 2 Mini (max) · Qwen Code | 1.131 | 9 | 10/10 | 0.181 | — | — |
| Inkling 2 Mini (max) · Reasonix | 1.087 | 9 | 14/16 | 0.187 | — | — |
| Ripple-65B Preview · ZCode | — | 0 | 0/32 | — | — | — |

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
