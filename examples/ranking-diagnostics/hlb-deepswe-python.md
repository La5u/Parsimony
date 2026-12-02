# Same-task net ratio diagnostics

Panel: `hlb-deepswe-v1.1-python-102-pooled-80-20` · `same-task-net-diagnostics-v1`

These diagnostics do not change the website ranking. Lower footprint is not better coding quality.

## Coverage and influence

| Configuration | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range |
|---|---:|---:|---:|---:|---:|---:|
| GLM-5.3 Flash (low) · Codex | 0.833 | 19 | 29/30 | 0.088 | 1–1 | 1–1 |
| GLM-5.3 Flash (low) · Qwen Code | 0.863 | 26 | 45/45 | 0.067 | 2–4 | 2–4 |
| GLM-5.3 Flash (high) · Codex | 0.866 | 18 | 30/32 | 0.101 | 2–4 | 2–5 |
| GLM-5.3 Flash (low) · Grok Build | 0.867 | 29 | 52/52 | 0.060 | 2–4 | 2–4 |
| GLM-5.3 Flash (low) · Mistral Vibe | 0.883 | 25 | 48/50 | 0.071 | 4–7 | 4–7 |
| GLM-5.3 Flash (low) · pi | 0.886 | 29 | 55/56 | 0.060 | 5–7 | 5–7 |
| GLM-5.3 Flash (low) · fx | 0.896 | 25 | 51/51 | 0.068 | 7–10 | 7–10 |
| GLM-5.3 Flash (low) · Kimi Code | 0.900 | 27 | 52/54 | 0.064 | 7–11 | 7–12 |
| GLM-5.3 Flash (low) · Hermes | 0.902 | 24 | 48/50 | 0.073 | 6–13 | 6–13 |
| GLM-5.3 Flash (low) · Reasonix | 0.902 | 25 | 42/42 | 0.068 | 5–17 | 5–17 |
| DeepSeek V4.1 Flash (low) · Mistral Vibe | 0.905 | 27 | 59/60 | 0.067 | 6–15 | 6–15 |
| DeepSeek V4.1 Flash (low) · Qwen Code | 0.907 | 28 | 59/61 | 0.062 | 9–15 | 9–15 |
| GLM-5.3 Flash (low) · Claude Code | 0.908 | 25 | 55/55 | 0.069 | 9–16 | 9–22 |
| GLM-5.3 Flash (low) · oh-my-pi | 0.911 | 23 | 42/43 | 0.079 | 8–18 | 8–23 |
| GLM-5.3 Flash (low) · OpenClaw | 0.913 | 25 | 51/52 | 0.072 | 13–18 | 13–18 |
| GLM-5.3 Flash (low) · ZCode | 0.914 | 26 | 54/55 | 0.071 | 11–20 | 11–20 |
| DeepSeek V4.1 Flash (low) · Reasonix | 0.920 | 25 | 46/49 | 0.069 | 7–26 | 7–27 |
| GLM-5.3 Flash (low) · Antigravity | 0.923 | 24 | 43/44 | 0.072 | 14–21 | 15–21 |
| DeepSeek V4.1 Flash (high) · Kimi Code | 0.924 | 29 | 59/61 | 0.059 | 14–21 | 14–21 |
| DeepSeek V4.1 Flash (high) · Qwen Code | 0.925 | 27 | 55/58 | 0.063 | 17–22 | 13–22 |
| GLM-5.3 Flash (low) · OpenCode | 0.925 | 25 | 51/53 | 0.069 | 17–21 | 14–21 |
| DeepSeek V4.1 Flash (high) · Reasonix | 0.936 | 25 | 49/52 | 0.069 | 21–27 | 20–27 |
| DeepSeek V4.1 Flash (low) · Hermes | 0.937 | 26 | 54/57 | 0.065 | 20–27 | 18–27 |
| DeepSeek V4.1 Flash (high) · Mistral Vibe | 0.941 | 26 | 59/61 | 0.068 | 22–32 | 22–32 |
| DeepSeek V4.1 Flash (high) · oh-my-pi | 0.942 | 28 | 50/51 | 0.062 | 18–28 | 20–29 |
| GLM-5.3 Flash (high) · oh-my-pi | 0.944 | 27 | 58/59 | 0.066 | 23–29 | 23–29 |
| DeepSeek V4.1 Flash (high) · Codex | 0.946 | 28 | 61/65 | 0.063 | 23–31 | 24–31 |
| DeepSeek V4.1 Flash (high) · Grok Build | 0.947 | 29 | 58/60 | 0.060 | 19–31 | 18–31 |
| GLM-5.3 Flash (high) · ZCode | 0.949 | 28 | 58/58 | 0.058 | 24–33 | 24–34 |
| GLM-5.3 Flash (high) · Qwen Code | 0.952 | 27 | 58/59 | 0.063 | 28–33 | 28–37 |
| DeepSeek V4.1 Flash (low) · fx | 0.955 | 26 | 57/58 | 0.063 | 28–40 | 28–40 |
| DeepSeek V4.1 Flash (high) · Antigravity | 0.958 | 26 | 62/63 | 0.066 | 29–45 | 29–45 |
| GLM-5.3 Flash (high) · Hermes | 0.958 | 26 | 53/53 | 0.064 | 25–36 | 25–37 |
| DeepSeek V4.1 Flash (low) · Kimi Code | 0.959 | 26 | 60/62 | 0.065 | 26–40 | 26–40 |
| GLM-5.3 Flash (high) · Kimi Code | 0.960 | 29 | 61/63 | 0.060 | 30–42 | 30–43 |
| DeepSeek V4.1 Flash (high) · OpenCode | 0.961 | 27 | 53/55 | 0.066 | 29–48 | 29–48 |
| DeepSeek V4.1 Flash (low) · Claude Code | 0.961 | 27 | 64/66 | 0.064 | 26–42 | 25–42 |
| GLM-5.3 Flash (high) · Mistral Vibe | 0.966 | 27 | 57/57 | 0.065 | 25–45 | 25–45 |
| DeepSeek V4.1 Flash (high) · Claude Code | 0.968 | 28 | 67/68 | 0.063 | 34–44 | 34–43 |
| DeepSeek V4.1 Flash (high) · OpenClaw | 0.969 | 27 | 58/61 | 0.062 | 36–48 | 36–48 |
| GLM-5.3 Flash (high) · Grok Build | 0.970 | 29 | 68/69 | 0.060 | 35–45 | 35–45 |
| DeepSeek V4.1 Flash (high) · ZCode | 0.971 | 30 | 64/67 | 0.058 | 38–50 | 31–50 |
| DeepSeek V4.1 Flash (low) · oh-my-pi | 0.971 | 26 | 52/54 | 0.065 | 28–53 | 28–53 |
| DeepSeek V4.1 Flash (low) · Grok Build | 0.975 | 27 | 63/64 | 0.065 | 37–50 | 36–50 |
| GLM-5.3 Flash (high) · Antigravity | 0.976 | 28 | 63/64 | 0.063 | 36–51 | 36–51 |
| DeepSeek V4.1 Flash (low) · OpenClaw | 0.977 | 25 | 48/51 | 0.070 | 27–53 | 27–53 |
| DeepSeek V4.1 Flash (low) · Antigravity | 0.979 | 30 | 68/70 | 0.058 | 41–54 | 41–54 |
| GLM-5.3 Flash (high) · Reasonix | 0.980 | 29 | 54/54 | 0.060 | 38–50 | 38–55 |
| GLM-5.3 Flash (high) · fx | 0.983 | 29 | 66/67 | 0.060 | 47–52 | 45–52 |
| DeepSeek V4.1 Flash (high) · Hermes | 0.984 | 27 | 55/58 | 0.064 | 42–56 | 42–56 |
| DeepSeek V4.1 Flash (low) · ZCode | 0.985 | 27 | 60/62 | 0.065 | 38–55 | 38–55 |
| DeepSeek V4.1 Flash (high) · fx | 0.988 | 26 | 57/60 | 0.065 | 48–55 | 46–55 |
| GLM-5.3 Flash (high) · OpenCode | 0.988 | 28 | 61/62 | 0.062 | 46–58 | 46–56 |
| DeepSeek V4.1 Flash (low) · Codex | 0.996 | 27 | 53/55 | 0.064 | 48–59 | 48–59 |
| DeepSeek V4.1 Flash (low) · OpenCode | 0.996 | 27 | 60/62 | 0.064 | 51–57 | 51–57 |
| GLM-5.3 Flash (high) · Claude Code | 0.998 | 27 | 64/65 | 0.066 | 43–59 | 43–60 |
| DeepSeek V4.1 Flash (low) · pi | 0.999 | 23 | 51/52 | 0.074 | 47–60 | 45–60 |
| GLM-5.3 Flash (high) · pi | 1.002 | 27 | 62/62 | 0.064 | 50–62 | 50–62 |
| DeepSeek V4.1 Flash (low) · DeepSeek Harness | 1.007 | 25 | 52/53 | 0.071 | 50–62 | 47–63 |
| GLM-5.3 Flash (high) · OpenClaw | 1.007 | 28 | 61/62 | 0.061 | 47–64 | 47–66 |
| Inkling 2 Mini (max) · ZCode | 1.009 | 16 | 25/26 | 0.103 | 56–63 | 56–62 |
| DeepSeek V4.1 Flash (high) · pi | 1.014 | 23 | 52/54 | 0.071 | 54–64 | 54–64 |
| GLM-5.3 Flash (low) · DeepSeek Harness | 1.014 | 27 | 55/55 | 0.065 | 58–64 | 58–64 |
| DeepSeek V4.1 Flash (high) · DeepSeek Harness | 1.024 | 28 | 63/66 | 0.062 | 62–65 | 62–65 |
| Ripple-65B Preview · oh-my-pi | 1.048 | 19 | 35/37 | 0.084 | 63–69 | 63–69 |
| Ripple-65B Preview · Mistral Vibe | 1.053 | 16 | 26/27 | 0.104 | 65–74 | 65–74 |
| Inkling 2 Mini (max) · Codex | 1.056 | 18 | 29/30 | 0.097 | 64–69 | 64–69 |
| Inkling 2 Mini (max) · Claude Code | 1.059 | 17 | 31/33 | 0.098 | 65–70 | 64–70 |
| GLM-5.3 Flash (high) · DeepSeek Harness | 1.069 | 29 | 71/71 | 0.060 | 66–73 | 66–74 |
| GLM-5.3 Flash (low) · mini-SWE-agent | 1.069 | 27 | 62/62 | 0.063 | 67–75 | 67–72 |
| DeepSeek V4.1 Flash (high) · mini-SWE-agent | 1.072 | 25 | 65/67 | 0.070 | 66–75 | 64–78 |
| Inkling 2 Mini (max) · Hermes | 1.072 | 17 | 28/30 | 0.097 | 65–79 | 65–77 |
| Inkling 2 Mini (max) · oh-my-pi | 1.079 | 17 | 32/34 | 0.104 | 66–79 | 66–79 |
| DeepSeek V4.1 Flash (low) · mini-SWE-agent | 1.082 | 26 | 54/55 | 0.066 | 69–77 | 69–77 |
| Inkling 2 Mini (max) · Grok Build | 1.090 | 17 | 32/33 | 0.098 | 73–80 | 73–81 |
| Inkling 2 Mini (max) · mini-SWE-agent | 1.092 | 16 | 26/27 | 0.100 | 73–81 | 73–81 |
| Ripple-65B Preview · OpenClaw | 1.093 | 22 | 27/28 | 0.079 | 70–83 | 71–83 |
| Ripple-65B Preview · OpenCode | 1.093 | 24 | 43/45 | 0.071 | 73–80 | 74–80 |
| Inkling 2 Mini (max) · Kimi Code | 1.095 | 16 | 28/30 | 0.107 | 73–82 | 73–82 |
| Ripple-65B Preview · fx | 1.096 | 20 | 37/40 | 0.083 | 74–81 | 73–81 |
| Inkling 2 Mini (max) · pi | 1.100 | 18 | 34/35 | 0.091 | 76–83 | 75–84 |
| Ripple-65B Preview · Qwen Code | 1.104 | 20 | 28/31 | 0.087 | 72–83 | 74–83 |
| Inkling 2 Mini (max) · OpenClaw | 1.119 | 18 | 28/30 | 0.102 | 82–89 | 81–89 |
| Ripple-65B Preview · Reasonix | 1.119 | 19 | 29/31 | 0.081 | 77–87 | 77–88 |
| Inkling 2 Mini (max) · OpenCode | 1.120 | 19 | 34/37 | 0.095 | 81–87 | 81–88 |
| Ripple-65B Preview · Grok Build | 1.123 | 21 | 42/45 | 0.079 | 83–89 | 82–89 |
| Ripple-65B Preview · Antigravity | 1.127 | 19 | 41/43 | 0.087 | 82–90 | 82–90 |
| Ripple-65B Preview · DeepSeek Harness | 1.130 | 18 | 34/36 | 0.088 | 83–90 | 80–90 |
| Ripple-65B Preview · Kimi Code | 1.138 | 23 | 47/49 | 0.069 | 86–92 | 86–90 |
| Ripple-65B Preview · pi | 1.140 | 22 | 43/46 | 0.077 | 83–92 | 84–92 |
| Inkling 2 Mini (max) · DeepSeek Harness | 1.149 | 20 | 39/41 | 0.086 | 82–92 | 82–92 |
| Inkling 2 Mini (max) · Antigravity | 1.160 | 17 | 26/27 | 0.097 | 87–93 | 81–93 |
| Ripple-65B Preview · Hermes | 1.181 | 23 | 49/51 | 0.068 | 92–94 | 90–94 |
| GLM-5.3 Flash (high) · mini-SWE-agent | 1.199 | 27 | 61/64 | 0.065 | 93–95 | 91–95 |
| Ripple-65B Preview · Claude Code | 1.204 | 21 | 42/44 | 0.071 | 92–96 | 92–96 |
| Ripple-65B Preview · Codex | 1.220 | 24 | 46/48 | 0.070 | 94–96 | 92–96 |
| Ripple-65B Preview · mini-SWE-agent | 1.497 | 19 | 29/31 | 0.090 | 97–97 | 94–97 |
| Inkling 2 Mini (max) · fx | 0.959 | 3 | 3/3 | 0.463 | — | — |
| Inkling 2 Mini (max) · Mistral Vibe | — | 0 | 0/0 | — | — | — |
| Inkling 2 Mini (max) · Qwen Code | 1.129 | 9 | 10/10 | 0.179 | — | — |
| Inkling 2 Mini (max) · Reasonix | 1.084 | 9 | 14/16 | 0.185 | — | — |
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
