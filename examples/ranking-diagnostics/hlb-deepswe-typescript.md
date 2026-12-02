# Same-task net ratio diagnostics

Panel: `hlb-deepswe-v1.1-typescript-102-pooled-80-20` · `same-task-net-diagnostics-v1`

These diagnostics do not change the website ranking. Lower footprint is not better coding quality.

## Coverage and influence

| Configuration | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range |
|---|---:|---:|---:|---:|---:|---:|
| GLM-5.3 Flash (high) · Codex | 0.863 | 22 | 35/36 | 0.090 | 1–1 | 1–1 |
| GLM-5.3 Flash (low) · Qwen Code | 0.879 | 25 | 43/46 | 0.076 | 1–3 | 1–3 |
| GLM-5.3 Flash (low) · Grok Build | 0.894 | 25 | 58/61 | 0.077 | 2–5 | 2–5 |
| DeepSeek V4.1 Flash (low) · Reasonix | 0.903 | 22 | 52/57 | 0.083 | 3–7 | 3–8 |
| GLM-5.3 Flash (low) · ZCode | 0.903 | 26 | 44/48 | 0.073 | 3–9 | 3–9 |
| DeepSeek V4.1 Flash (low) · Mistral Vibe | 0.906 | 25 | 54/57 | 0.077 | 4–16 | 4–21 |
| DeepSeek V4.1 Flash (low) · fx | 0.911 | 26 | 53/57 | 0.077 | 4–15 | 5–11 |
| GLM-5.3 Flash (low) · Reasonix | 0.911 | 25 | 46/48 | 0.075 | 4–14 | 4–14 |
| DeepSeek V4.1 Flash (low) · Kimi Code | 0.912 | 29 | 57/61 | 0.068 | 5–11 | 6–12 |
| GLM-5.3 Flash (low) · pi | 0.912 | 23 | 45/50 | 0.079 | 6–15 | 6–15 |
| GLM-5.3 Flash (low) · fx | 0.919 | 26 | 53/57 | 0.074 | 8–17 | 8–17 |
| DeepSeek V4.1 Flash (low) · oh-my-pi | 0.920 | 23 | 49/54 | 0.079 | 5–16 | 5–17 |
| GLM-5.3 Flash (low) · oh-my-pi | 0.921 | 26 | 48/51 | 0.077 | 9–16 | 6–15 |
| GLM-5.3 Flash (low) · Mistral Vibe | 0.923 | 21 | 44/47 | 0.098 | 6–19 | 6–17 |
| GLM-5.3 Flash (low) · Hermes | 0.924 | 23 | 49/53 | 0.085 | 10–17 | 11–19 |
| DeepSeek V4.1 Flash (low) · Qwen Code | 0.930 | 23 | 51/53 | 0.080 | 12–22 | 12–22 |
| DeepSeek V4.1 Flash (low) · Claude Code | 0.932 | 25 | 56/60 | 0.083 | 14–23 | 14–24 |
| GLM-5.3 Flash (low) · Claude Code | 0.934 | 24 | 52/55 | 0.085 | 14–24 | 14–26 |
| GLM-5.3 Flash (low) · OpenCode | 0.937 | 28 | 54/57 | 0.067 | 11–25 | 16–25 |
| GLM-5.3 Flash (low) · Antigravity | 0.940 | 25 | 47/51 | 0.079 | 17–27 | 8–27 |
| DeepSeek V4.1 Flash (high) · Reasonix | 0.941 | 24 | 48/51 | 0.077 | 15–28 | 17–28 |
| GLM-5.3 Flash (low) · Kimi Code | 0.941 | 23 | 46/47 | 0.091 | 11–28 | 11–29 |
| DeepSeek V4.1 Flash (high) · Qwen Code | 0.943 | 26 | 56/60 | 0.081 | 10–28 | 20–24 |
| DeepSeek V4.1 Flash (high) · Mistral Vibe | 0.945 | 24 | 55/58 | 0.083 | 20–26 | 20–35 |
| DeepSeek V4.1 Flash (high) · oh-my-pi | 0.946 | 23 | 47/49 | 0.087 | 18–29 | 18–27 |
| GLM-5.3 Flash (high) · Claude Code | 0.948 | 22 | 46/49 | 0.082 | 18–28 | 18–28 |
| GLM-5.3 Flash (high) · Reasonix | 0.953 | 19 | 43/47 | 0.089 | 20–33 | 20–38 |
| DeepSeek V4.1 Flash (low) · OpenCode | 0.954 | 24 | 61/65 | 0.077 | 23–32 | 23–32 |
| GLM-5.3 Flash (low) · OpenClaw | 0.957 | 24 | 50/52 | 0.080 | 23–35 | 27–32 |
| DeepSeek V4.1 Flash (low) · Antigravity | 0.959 | 24 | 54/59 | 0.079 | 27–32 | 27–37 |
| DeepSeek V4.1 Flash (low) · Hermes | 0.961 | 20 | 45/48 | 0.098 | 11–37 | 11–39 |
| GLM-5.3 Flash (high) · ZCode | 0.965 | 23 | 52/56 | 0.087 | 27–37 | 26–36 |
| GLM-5.3 Flash (high) · Grok Build | 0.966 | 24 | 59/63 | 0.077 | 28–39 | 28–52 |
| DeepSeek V4.1 Flash (high) · Grok Build | 0.970 | 26 | 60/65 | 0.078 | 29–39 | 32–38 |
| DeepSeek V4.1 Flash (low) · pi | 0.970 | 26 | 56/61 | 0.073 | 29–40 | 31–40 |
| DeepSeek V4.1 Flash (high) · Claude Code | 0.971 | 24 | 52/58 | 0.081 | 32–44 | 32–45 |
| DeepSeek V4.1 Flash (low) · Codex | 0.973 | 29 | 58/63 | 0.069 | 29–48 | 30–43 |
| GLM-5.3 Flash (high) · oh-my-pi | 0.974 | 23 | 49/54 | 0.078 | 30–44 | 28–44 |
| GLM-5.3 Flash (high) · Antigravity | 0.975 | 23 | 52/56 | 0.086 | 32–50 | 32–57 |
| GLM-5.3 Flash (high) · Qwen Code | 0.975 | 21 | 45/48 | 0.086 | 32–46 | 32–46 |
| DeepSeek V4.1 Flash (high) · ZCode | 0.976 | 27 | 61/64 | 0.075 | 29–46 | 32–45 |
| GLM-5.3 Flash (high) · Mistral Vibe | 0.976 | 24 | 58/61 | 0.085 | 32–46 | 32–55 |
| GLM-5.3 Flash (low) · DeepSeek Harness | 0.980 | 23 | 52/56 | 0.083 | 38–46 | 38–46 |
| DeepSeek V4.1 Flash (high) · OpenClaw | 0.981 | 26 | 52/54 | 0.077 | 35–51 | 35–49 |
| DeepSeek V4.1 Flash (high) · Kimi Code | 0.982 | 29 | 59/61 | 0.068 | 37–48 | 34–48 |
| DeepSeek V4.1 Flash (high) · OpenCode | 0.985 | 27 | 63/66 | 0.072 | 39–52 | 39–52 |
| DeepSeek V4.1 Flash (high) · Antigravity | 0.988 | 25 | 55/59 | 0.078 | 38–52 | 43–50 |
| DeepSeek V4.1 Flash (low) · Grok Build | 0.988 | 26 | 56/59 | 0.074 | 44–54 | 44–54 |
| Ripple-65B Preview · oh-my-pi | 0.990 | 16 | 26/27 | 0.121 | 36–55 | 36–55 |
| DeepSeek V4.1 Flash (low) · OpenClaw | 0.993 | 27 | 52/55 | 0.075 | 35–61 | 43–56 |
| GLM-5.3 Flash (high) · Kimi Code | 0.993 | 24 | 53/56 | 0.076 | 36–56 | 36–59 |
| DeepSeek V4.1 Flash (low) · DeepSeek Harness | 0.995 | 27 | 60/64 | 0.075 | 42–60 | 47–59 |
| GLM-5.3 Flash (high) · pi | 0.996 | 20 | 48/50 | 0.094 | 40–57 | 40–57 |
| DeepSeek V4.1 Flash (high) · Hermes | 1.001 | 23 | 54/58 | 0.085 | 44–58 | 41–55 |
| DeepSeek V4.1 Flash (low) · ZCode | 1.003 | 25 | 54/59 | 0.077 | 49–61 | 39–61 |
| DeepSeek V4.1 Flash (high) · fx | 1.008 | 25 | 53/57 | 0.079 | 42–60 | 43–60 |
| DeepSeek V4.1 Flash (high) · pi | 1.011 | 27 | 63/69 | 0.073 | 53–60 | 45–61 |
| DeepSeek V4.1 Flash (high) · DeepSeek Harness | 1.012 | 27 | 64/68 | 0.074 | 52–62 | 56–61 |
| DeepSeek V4.1 Flash (high) · Codex | 1.014 | 28 | 60/63 | 0.070 | 50–61 | 48–61 |
| GLM-5.3 Flash (high) · OpenCode | 1.014 | 26 | 52/57 | 0.078 | 55–61 | 41–61 |
| GLM-5.3 Flash (high) · fx | 1.022 | 25 | 50/56 | 0.075 | 56–64 | 56–63 |
| GLM-5.3 Flash (high) · OpenClaw | 1.029 | 24 | 54/58 | 0.077 | 60–66 | 60–67 |
| GLM-5.3 Flash (high) · Hermes | 1.034 | 29 | 57/60 | 0.068 | 57–68 | 58–68 |
| Inkling 2 Mini (max) · Codex | 1.034 | 19 | 36/40 | 0.099 | 58–67 | 58–67 |
| GLM-5.3 Flash (high) · DeepSeek Harness | 1.037 | 23 | 58/61 | 0.083 | 59–73 | 62–73 |
| Inkling 2 Mini (max) · oh-my-pi | 1.037 | 18 | 39/42 | 0.115 | 62–68 | 61–68 |
| GLM-5.3 Flash (low) · mini-SWE-agent | 1.043 | 22 | 43/47 | 0.092 | 62–73 | 64–73 |
| Ripple-65B Preview · fx | 1.046 | 21 | 33/37 | 0.102 | 62–74 | 62–75 |
| Inkling 2 Mini (max) · Grok Build | 1.048 | 17 | 34/36 | 0.114 | 63–71 | 63–71 |
| Inkling 2 Mini (max) · OpenCode | 1.048 | 19 | 40/45 | 0.102 | 67–72 | 66–72 |
| Inkling 2 Mini (max) · Kimi Code | 1.051 | 20 | 35/40 | 0.092 | 67–73 | 67–73 |
| Inkling 2 Mini (max) · OpenClaw | 1.059 | 18 | 39/42 | 0.110 | 68–77 | 68–77 |
| Ripple-65B Preview · Mistral Vibe | 1.059 | 16 | 23/25 | 0.118 | 65–76 | 65–76 |
| DeepSeek V4.1 Flash (low) · mini-SWE-agent | 1.062 | 28 | 60/65 | 0.067 | 65–76 | 63–76 |
| DeepSeek V4.1 Flash (high) · mini-SWE-agent | 1.063 | 25 | 57/63 | 0.078 | 63–76 | 64–76 |
| Inkling 2 Mini (max) · Hermes | 1.066 | 20 | 37/42 | 0.098 | 70–77 | 70–78 |
| Inkling 2 Mini (max) · mini-SWE-agent | 1.079 | 18 | 36/41 | 0.112 | 74–78 | 70–78 |
| Ripple-65B Preview · Antigravity | 1.093 | 26 | 42/45 | 0.077 | 74–83 | 78–81 |
| Ripple-65B Preview · Grok Build | 1.098 | 19 | 37/40 | 0.102 | 77–81 | 77–81 |
| Inkling 2 Mini (max) · pi | 1.101 | 20 | 39/43 | 0.096 | 78–81 | 78–81 |
| Inkling 2 Mini (max) · DeepSeek Harness | 1.115 | 21 | 39/44 | 0.091 | 79–85 | 79–85 |
| Inkling 2 Mini (max) · Antigravity | 1.117 | 16 | 32/36 | 0.137 | 78–87 | 77–89 |
| Ripple-65B Preview · Qwen Code | 1.118 | 15 | 23/25 | 0.147 | 81–84 | 81–84 |
| Inkling 2 Mini (max) · Claude Code | 1.122 | 21 | 31/35 | 0.101 | 80–86 | 78–85 |
| GLM-5.3 Flash (high) · mini-SWE-agent | 1.131 | 27 | 56/59 | 0.073 | 82–89 | 82–87 |
| Inkling 2 Mini (max) · ZCode | 1.132 | 21 | 32/35 | 0.100 | 81–87 | 79–87 |
| Ripple-65B Preview · Reasonix | 1.145 | 17 | 30/33 | 0.116 | 83–90 | 83–88 |
| Ripple-65B Preview · Kimi Code | 1.151 | 23 | 47/52 | 0.094 | 82–89 | 82–88 |
| Ripple-65B Preview · pi | 1.166 | 22 | 39/44 | 0.083 | 86–90 | 86–90 |
| Ripple-65B Preview · Claude Code | 1.183 | 18 | 29/33 | 0.111 | 88–91 | 88–91 |
| Ripple-65B Preview · Hermes | 1.191 | 24 | 43/47 | 0.081 | 88–91 | 88–91 |
| Ripple-65B Preview · Codex | 1.225 | 23 | 41/46 | 0.086 | 90–93 | 90–93 |
| Ripple-65B Preview · OpenCode | 1.289 | 23 | 40/45 | 0.085 | 92–93 | 92–93 |
| GLM-5.3 Flash (low) · Codex | 0.817 | 13 | 21/25 | 0.149 | — | — |
| Inkling 2 Mini (max) · fx | 1.027 | 7 | 8/8 | 0.237 | — | — |
| Inkling 2 Mini (max) · Mistral Vibe | — | 0 | 0/0 | — | — | — |
| Inkling 2 Mini (max) · Qwen Code | 1.024 | 9 | 14/14 | 0.244 | — | — |
| Inkling 2 Mini (max) · Reasonix | 1.069 | 12 | 16/16 | 0.151 | — | — |
| Ripple-65B Preview · DeepSeek Harness | 1.236 | 14 | 31/34 | 0.171 | — | — |
| Ripple-65B Preview · mini-SWE-agent | 1.372 | 14 | 23/28 | 0.129 | — | — |
| Ripple-65B Preview · OpenClaw | 1.107 | 10 | 13/15 | 0.217 | — | — |
| Ripple-65B Preview · ZCode | — | 0 | 0/50 | — | — | — |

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
