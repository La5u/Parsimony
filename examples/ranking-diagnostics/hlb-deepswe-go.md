# Same-task net ratio diagnostics

Panel: `hlb-deepswe-v1.1-go-102-pooled-80-20` · `same-task-net-diagnostics-v1`

These diagnostics do not change the website ranking. Lower footprint is not better coding quality.

## Coverage and influence

| Configuration | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range |
|---|---:|---:|---:|---:|---:|---:|
| GLM-5.3 Flash (low) · Codex | 0.863 | 19 | 28/28 | 0.104 | 1–2 | 1–2 |
| GLM-5.3 Flash (low) · oh-my-pi | 0.883 | 25 | 45/45 | 0.078 | 1–3 | 1–3 |
| GLM-5.3 Flash (low) · ZCode | 0.888 | 27 | 53/53 | 0.079 | 2–4 | 2–4 |
| DeepSeek V4.1 Flash (low) · Mistral Vibe | 0.895 | 28 | 58/58 | 0.076 | 3–9 | 3–9 |
| GLM-5.3 Flash (high) · oh-my-pi | 0.902 | 29 | 63/63 | 0.072 | 3–9 | 3–9 |
| GLM-5.3 Flash (low) · pi | 0.907 | 25 | 50/50 | 0.082 | 5–14 | 5–16 |
| GLM-5.3 Flash (low) · Grok Build | 0.908 | 28 | 59/59 | 0.072 | 6–16 | 5–16 |
| GLM-5.3 Flash (low) · Hermes | 0.908 | 29 | 58/58 | 0.072 | 5–17 | 5–14 |
| GLM-5.3 Flash (low) · OpenCode | 0.908 | 28 | 60/60 | 0.074 | 5–17 | 5–17 |
| GLM-5.3 Flash (low) · Kimi Code | 0.909 | 27 | 56/56 | 0.079 | 5–12 | 5–12 |
| GLM-5.3 Flash (high) · Qwen Code | 0.911 | 27 | 52/52 | 0.080 | 5–19 | 5–20 |
| GLM-5.3 Flash (low) · OpenClaw | 0.916 | 29 | 57/57 | 0.071 | 7–18 | 7–18 |
| DeepSeek V4.1 Flash (high) · Mistral Vibe | 0.917 | 27 | 62/62 | 0.076 | 7–20 | 7–20 |
| DeepSeek V4.1 Flash (low) · Hermes | 0.917 | 27 | 60/60 | 0.076 | 10–23 | 9–23 |
| DeepSeek V4.1 Flash (low) · Qwen Code | 0.918 | 29 | 66/66 | 0.072 | 8–19 | 8–19 |
| GLM-5.3 Flash (low) · Antigravity | 0.918 | 29 | 55/55 | 0.072 | 12–21 | 11–21 |
| GLM-5.3 Flash (low) · Qwen Code | 0.919 | 26 | 52/52 | 0.081 | 5–26 | 5–27 |
| DeepSeek V4.1 Flash (high) · Codex | 0.920 | 29 | 69/69 | 0.072 | 12–24 | 12–25 |
| DeepSeek V4.1 Flash (low) · oh-my-pi | 0.920 | 29 | 65/65 | 0.073 | 7–26 | 7–26 |
| DeepSeek V4.1 Flash (low) · OpenClaw | 0.922 | 29 | 62/62 | 0.072 | 13–24 | 11–24 |
| GLM-5.3 Flash (low) · Mistral Vibe | 0.925 | 29 | 60/60 | 0.071 | 13–25 | 14–25 |
| DeepSeek V4.1 Flash (low) · Reasonix | 0.927 | 25 | 54/54 | 0.085 | 19–26 | 19–25 |
| GLM-5.3 Flash (low) · Reasonix | 0.927 | 23 | 43/43 | 0.088 | 16–28 | 14–28 |
| GLM-5.3 Flash (low) · fx | 0.928 | 28 | 57/57 | 0.073 | 13–27 | 13–27 |
| DeepSeek V4.1 Flash (high) · Reasonix | 0.932 | 27 | 62/62 | 0.077 | 19–29 | 19–29 |
| GLM-5.3 Flash (low) · Claude Code | 0.933 | 27 | 57/57 | 0.075 | 22–31 | 22–31 |
| DeepSeek V4.1 Flash (high) · Claude Code | 0.935 | 32 | 69/69 | 0.066 | 21–34 | 21–34 |
| DeepSeek V4.1 Flash (low) · Grok Build | 0.936 | 31 | 72/72 | 0.068 | 26–32 | 26–32 |
| Ripple-65B Preview · Mistral Vibe | 0.937 | 20 | 27/27 | 0.113 | 14–39 | 14–41 |
| GLM-5.3 Flash (high) · Codex | 0.939 | 22 | 40/40 | 0.097 | 26–36 | 26–36 |
| DeepSeek V4.1 Flash (low) · Kimi Code | 0.941 | 28 | 67/67 | 0.077 | 25–36 | 25–36 |
| DeepSeek V4.1 Flash (low) · ZCode | 0.942 | 31 | 73/73 | 0.068 | 25–35 | 25–35 |
| DeepSeek V4.1 Flash (low) · Claude Code | 0.943 | 30 | 72/72 | 0.070 | 29–42 | 29–42 |
| DeepSeek V4.1 Flash (low) · Codex | 0.943 | 29 | 70/70 | 0.073 | 29–36 | 29–36 |
| GLM-5.3 Flash (high) · pi | 0.943 | 30 | 68/68 | 0.069 | 27–37 | 27–37 |
| DeepSeek V4.1 Flash (high) · Qwen Code | 0.944 | 30 | 61/61 | 0.069 | 28–36 | 28–36 |
| DeepSeek V4.1 Flash (low) · Antigravity | 0.955 | 29 | 63/63 | 0.076 | 36–43 | 36–43 |
| GLM-5.3 Flash (high) · Antigravity | 0.955 | 30 | 61/61 | 0.072 | 35–41 | 35–41 |
| DeepSeek V4.1 Flash (low) · fx | 0.959 | 29 | 65/65 | 0.071 | 37–47 | 37–47 |
| GLM-5.3 Flash (high) · OpenCode | 0.960 | 31 | 65/65 | 0.068 | 37–44 | 37–44 |
| DeepSeek V4.1 Flash (high) · Hermes | 0.961 | 30 | 71/71 | 0.069 | 37–46 | 37–46 |
| DeepSeek V4.1 Flash (high) · Kimi Code | 0.962 | 31 | 62/62 | 0.068 | 39–46 | 39–46 |
| DeepSeek V4.1 Flash (high) · ZCode | 0.965 | 29 | 67/67 | 0.072 | 39–49 | 40–49 |
| DeepSeek V4.1 Flash (high) · OpenClaw | 0.967 | 32 | 75/75 | 0.066 | 40–50 | 40–50 |
| GLM-5.3 Flash (high) · Grok Build | 0.967 | 27 | 60/60 | 0.080 | 38–49 | 38–49 |
| DeepSeek V4.1 Flash (high) · fx | 0.970 | 29 | 66/66 | 0.072 | 42–54 | 41–54 |
| GLM-5.3 Flash (high) · Mistral Vibe | 0.970 | 29 | 62/62 | 0.071 | 39–49 | 39–49 |
| GLM-5.3 Flash (high) · ZCode | 0.970 | 28 | 65/65 | 0.074 | 39–49 | 39–49 |
| DeepSeek V4.1 Flash (high) · oh-my-pi | 0.978 | 29 | 69/69 | 0.072 | 44–55 | 44–55 |
| DeepSeek V4.1 Flash (low) · pi | 0.978 | 31 | 73/73 | 0.068 | 42–57 | 42–57 |
| GLM-5.3 Flash (high) · Kimi Code | 0.980 | 30 | 69/69 | 0.070 | 41–57 | 43–56 |
| DeepSeek V4.1 Flash (high) · OpenCode | 0.981 | 31 | 75/75 | 0.067 | 48–57 | 48–57 |
| DeepSeek V4.1 Flash (high) · Antigravity | 0.983 | 32 | 77/77 | 0.066 | 37–59 | 37–59 |
| GLM-5.3 Flash (high) · Reasonix | 0.984 | 28 | 65/65 | 0.074 | 51–56 | 51–56 |
| GLM-5.3 Flash (low) · DeepSeek Harness | 0.985 | 28 | 65/65 | 0.072 | 50–57 | 50–57 |
| DeepSeek V4.1 Flash (high) · Grok Build | 0.989 | 29 | 74/74 | 0.072 | 39–59 | 39–59 |
| GLM-5.3 Flash (high) · OpenClaw | 0.991 | 26 | 58/58 | 0.082 | 51–60 | 52–60 |
| GLM-5.3 Flash (high) · Claude Code | 0.993 | 29 | 61/61 | 0.072 | 51–61 | 51–61 |
| GLM-5.3 Flash (high) · fx | 0.996 | 31 | 66/66 | 0.067 | 56–60 | 56–60 |
| DeepSeek V4.1 Flash (low) · OpenCode | 0.998 | 29 | 76/76 | 0.072 | 40–61 | 40–61 |
| DeepSeek V4.1 Flash (high) · pi | 1.011 | 28 | 68/68 | 0.075 | 57–64 | 57–64 |
| DeepSeek V4.1 Flash (high) · DeepSeek Harness | 1.012 | 30 | 73/73 | 0.073 | 61–64 | 61–64 |
| GLM-5.3 Flash (low) · mini-SWE-agent | 1.013 | 30 | 61/61 | 0.069 | 61–65 | 61–65 |
| Ripple-65B Preview · Qwen Code | 1.018 | 25 | 38/38 | 0.087 | 59–66 | 59–66 |
| GLM-5.3 Flash (high) · Hermes | 1.034 | 29 | 66/66 | 0.070 | 62–66 | 62–66 |
| DeepSeek V4.1 Flash (low) · DeepSeek Harness | 1.048 | 31 | 82/82 | 0.067 | 59–69 | 59–69 |
| Ripple-65B Preview · fx | 1.050 | 24 | 42/42 | 0.092 | 65–69 | 65–69 |
| DeepSeek V4.1 Flash (high) · mini-SWE-agent | 1.051 | 29 | 69/69 | 0.073 | 65–69 | 65–69 |
| GLM-5.3 Flash (high) · DeepSeek Harness | 1.057 | 28 | 61/61 | 0.074 | 66–71 | 66–71 |
| Ripple-65B Preview · Grok Build | 1.074 | 27 | 51/51 | 0.078 | 70–75 | 70–75 |
| DeepSeek V4.1 Flash (low) · mini-SWE-agent | 1.075 | 28 | 62/62 | 0.077 | 69–74 | 69–74 |
| Inkling 2 Mini (max) · pi | 1.080 | 22 | 37/37 | 0.092 | 69–78 | 69–78 |
| Inkling 2 Mini (max) · Antigravity | 1.082 | 23 | 45/45 | 0.088 | 70–75 | 70–75 |
| Inkling 2 Mini (max) · Claude Code | 1.091 | 20 | 32/32 | 0.113 | 66–80 | 66–80 |
| GLM-5.3 Flash (high) · mini-SWE-agent | 1.092 | 30 | 65/65 | 0.069 | 73–81 | 73–81 |
| Ripple-65B Preview · pi | 1.095 | 26 | 45/45 | 0.083 | 71–81 | 71–80 |
| Ripple-65B Preview · Hermes | 1.096 | 29 | 49/49 | 0.071 | 71–83 | 71–84 |
| Ripple-65B Preview · Kimi Code | 1.099 | 25 | 47/47 | 0.085 | 73–81 | 73–81 |
| Inkling 2 Mini (max) · Codex | 1.104 | 21 | 39/39 | 0.102 | 72–82 | 72–82 |
| Ripple-65B Preview · OpenCode | 1.107 | 26 | 52/52 | 0.079 | 75–85 | 75–85 |
| Inkling 2 Mini (max) · OpenCode | 1.111 | 24 | 46/46 | 0.090 | 76–86 | 76–86 |
| Inkling 2 Mini (max) · OpenClaw | 1.112 | 24 | 46/46 | 0.087 | 75–84 | 76–84 |
| Inkling 2 Mini (max) · ZCode | 1.115 | 20 | 36/36 | 0.109 | 77–84 | 77–84 |
| Inkling 2 Mini (max) · Reasonix | 1.125 | 16 | 26/26 | 0.119 | 77–88 | 77–88 |
| Ripple-65B Preview · oh-my-pi | 1.127 | 28 | 45/45 | 0.076 | 81–89 | 81–89 |
| Ripple-65B Preview · Claude Code | 1.131 | 23 | 42/42 | 0.092 | 79–94 | 79–94 |
| Ripple-65B Preview · DeepSeek Harness | 1.138 | 24 | 45/45 | 0.084 | 85–90 | 85–90 |
| Ripple-65B Preview · Reasonix | 1.138 | 19 | 29/29 | 0.110 | 84–91 | 84–92 |
| Inkling 2 Mini (max) · DeepSeek Harness | 1.141 | 25 | 49/49 | 0.087 | 79–91 | 80–91 |
| Inkling 2 Mini (max) · Kimi Code | 1.143 | 23 | 44/44 | 0.087 | 86–91 | 85–91 |
| Ripple-65B Preview · OpenClaw | 1.155 | 19 | 34/34 | 0.131 | 86–93 | 86–93 |
| Inkling 2 Mini (max) · oh-my-pi | 1.163 | 23 | 40/40 | 0.092 | 85–93 | 85–93 |
| Ripple-65B Preview · Antigravity | 1.164 | 26 | 50/50 | 0.091 | 90–94 | 89–94 |
| Inkling 2 Mini (max) · Hermes | 1.183 | 24 | 42/42 | 0.083 | 92–95 | 92–95 |
| Inkling 2 Mini (max) · Grok Build | 1.198 | 21 | 42/42 | 0.098 | 94–96 | 94–96 |
| Inkling 2 Mini (max) · mini-SWE-agent | 1.205 | 24 | 46/46 | 0.087 | 95–96 | 95–96 |
| Ripple-65B Preview · Codex | 1.227 | 26 | 51/51 | 0.086 | 97–97 | 97–97 |
| Ripple-65B Preview · mini-SWE-agent | 1.300 | 20 | 40/40 | 0.114 | 98–98 | 98–98 |
| Inkling 2 Mini (max) · fx | 1.065 | 1 | 1/1 | 1.000 | — | — |
| Inkling 2 Mini (max) · Mistral Vibe | — | 0 | 0/0 | — | — | — |
| Inkling 2 Mini (max) · Qwen Code | 1.097 | 12 | 16/16 | 0.181 | — | — |
| Ripple-65B Preview · ZCode | 0.884 | 1 | 1/43 | 1.000 | — | — |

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
