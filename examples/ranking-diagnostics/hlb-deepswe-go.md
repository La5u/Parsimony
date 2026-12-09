# Same-task net ratio diagnostics

Panel: `hlb-deepswe-v1.1-go-140-pooled-80-20` · `same-task-net-diagnostics-v1`

These diagnostics do not change the website ranking. Lower footprint is not better coding quality.

## Coverage and influence

| Configuration | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range |
|---|---:|---:|---:|---:|---:|---:|
| GLM-5.3 Flash (low) · Codex | 0.863 | 19 | 28/28 | 0.103 | 1–2 | 1–2 |
| GLM-5.3 Flash (low) · oh-my-pi | 0.886 | 25 | 45/45 | 0.078 | 1–3 | 1–3 |
| GLM-5.3 Flash (low) · ZCode | 0.891 | 27 | 53/53 | 0.079 | 2–5 | 2–5 |
| Qwen4-35B-A3B (high) · Mistral Vibe | 0.892 | 24 | 60/60 | 0.086 | 2–4 | 2–4 |
| DeepSeek V4.1 Flash (low) · Mistral Vibe | 0.898 | 28 | 58/58 | 0.076 | 4–9 | 4–9 |
| GLM-5.3 Flash (low) · OpenHands SDK | 0.900 | 27 | 48/48 | 0.076 | 3–11 | 3–11 |
| DeepSeek V4.1 Flash (low) · Cline | 0.906 | 27 | 64/64 | 0.074 | 6–13 | 6–14 |
| GLM-5.3 Flash (high) · oh-my-pi | 0.906 | 29 | 63/63 | 0.072 | 4–12 | 4–12 |
| GLM-5.3 Flash (low) · Cline | 0.909 | 26 | 47/47 | 0.079 | 6–19 | 6–14 |
| GLM-5.3 Flash (low) · Hermes | 0.910 | 29 | 58/58 | 0.072 | 7–23 | 7–17 |
| GLM-5.3 Flash (low) · Grok Build | 0.911 | 28 | 59/59 | 0.072 | 8–19 | 8–21 |
| GLM-5.3 Flash (low) · Kimi Code | 0.911 | 27 | 56/56 | 0.079 | 8–16 | 8–16 |
| GLM-5.3 Flash (low) · OpenCode | 0.911 | 28 | 60/60 | 0.073 | 6–22 | 6–22 |
| GLM-5.3 Flash (low) · pi | 0.911 | 25 | 50/50 | 0.082 | 8–19 | 7–23 |
| GLM-5.3 Flash (low) · Copilot CLI | 0.917 | 28 | 52/52 | 0.073 | 10–22 | 8–23 |
| DeepSeek V4.1 Flash (high) · Copilot CLI | 0.918 | 28 | 64/64 | 0.074 | 10–24 | 9–24 |
| GLM-5.3 Flash (low) · OpenClaw | 0.919 | 29 | 57/57 | 0.071 | 10–23 | 10–23 |
| DeepSeek V4.1 Flash (high) · Mistral Vibe | 0.920 | 27 | 62/62 | 0.076 | 11–26 | 12–26 |
| DeepSeek V4.1 Flash (low) · Hermes | 0.920 | 27 | 60/60 | 0.076 | 14–31 | 14–30 |
| DeepSeek V4.1 Flash (low) · Qwen Code | 0.920 | 29 | 66/66 | 0.072 | 12–25 | 12–25 |
| DeepSeek V4.1 Flash (high) · Codex | 0.922 | 29 | 69/69 | 0.072 | 16–30 | 16–31 |
| GLM-5.3 Flash (low) · Antigravity | 0.922 | 29 | 55/55 | 0.072 | 15–26 | 15–26 |
| GLM-5.3 Flash (low) · Qwen Code | 0.923 | 26 | 52/52 | 0.080 | 8–32 | 8–34 |
| DeepSeek V4.1 Flash (low) · oh-my-pi | 0.924 | 29 | 65/65 | 0.072 | 12–32 | 12–32 |
| DeepSeek V4.1 Flash (low) · OpenClaw | 0.924 | 29 | 62/62 | 0.072 | 17–33 | 16–33 |
| GLM-5.3 Flash (low) · Mistral Vibe | 0.929 | 29 | 60/60 | 0.071 | 18–32 | 19–32 |
| DeepSeek V4.1 Flash (low) · Reasonix | 0.930 | 25 | 54/54 | 0.085 | 24–35 | 24–35 |
| GLM-5.3 Flash (low) · Reasonix | 0.930 | 23 | 43/43 | 0.088 | 20–37 | 18–37 |
| GLM-5.3 Flash (high) · Qwen Code | 0.931 | 27 | 55/55 | 0.080 | 19–40 | 19–39 |
| DeepSeek V4.1 Flash (high) · Cline | 0.932 | 29 | 59/59 | 0.072 | 22–37 | 22–37 |
| DeepSeek V4.1 Flash (low) · OpenHands SDK | 0.932 | 32 | 71/71 | 0.067 | 26–35 | 26–35 |
| GLM-5.3 Flash (low) · fx | 0.932 | 28 | 57/57 | 0.072 | 16–35 | 16–37 |
| DeepSeek V4.1 Flash (high) · Reasonix | 0.934 | 27 | 62/62 | 0.077 | 24–40 | 24–40 |
| GLM-5.3 Flash (low) · Claude Code | 0.936 | 27 | 57/57 | 0.075 | 28–40 | 28–40 |
| DeepSeek V4.1 Flash (high) · Claude Code | 0.938 | 32 | 69/69 | 0.066 | 26–46 | 26–46 |
| Qwen4-35B-A3B (high) · Copilot CLI | 0.938 | 26 | 52/52 | 0.083 | 30–42 | 30–42 |
| DeepSeek V4.1 Flash (low) · Grok Build | 0.939 | 31 | 72/72 | 0.068 | 32–44 | 32–44 |
| Qwen4-35B-A3B (high) · Qwen Code | 0.941 | 27 | 58/58 | 0.081 | 27–45 | 30–48 |
| GLM-5.3 Flash (high) · Codex | 0.942 | 22 | 40/40 | 0.096 | 33–50 | 33–50 |
| Ripple-65B Preview · Mistral Vibe | 0.943 | 20 | 27/27 | 0.113 | 21–61 | 21–63 |
| DeepSeek V4.1 Flash (low) · Kimi Code | 0.944 | 28 | 67/67 | 0.077 | 33–48 | 33–48 |
| DeepSeek V4.1 Flash (low) · ZCode | 0.944 | 31 | 73/73 | 0.068 | 34–47 | 34–48 |
| DeepSeek V4.1 Flash (low) · Codex | 0.945 | 29 | 70/70 | 0.072 | 37–47 | 37–47 |
| GLM-5.3 Flash (high) · pi | 0.945 | 30 | 68/68 | 0.069 | 35–49 | 35–49 |
| DeepSeek V4.1 Flash (low) · Claude Code | 0.946 | 30 | 72/72 | 0.070 | 38–57 | 38–57 |
| DeepSeek V4.1 Flash (high) · Qwen Code | 0.947 | 30 | 61/61 | 0.069 | 37–49 | 37–49 |
| DeepSeek V4.1 Flash (low) · Copilot CLI | 0.950 | 29 | 63/63 | 0.072 | 39–53 | 39–53 |
| GLM-5.3 Flash (high) · OpenHands SDK | 0.950 | 29 | 62/62 | 0.071 | 37–53 | 37–53 |
| Qwen4-35B-A3B (high) · pi | 0.950 | 25 | 47/47 | 0.077 | 36–56 | 36–56 |
| Qwen4-35B-A3B (high) · Cline | 0.952 | 28 | 54/54 | 0.072 | 40–59 | 40–58 |
| DeepSeek V4.1 Flash (high) · OpenHands SDK | 0.955 | 29 | 68/68 | 0.073 | 36–56 | 36–56 |
| DeepSeek V4.1 Flash (low) · Antigravity | 0.957 | 29 | 63/63 | 0.076 | 46–57 | 46–57 |
| GLM-5.3 Flash (high) · Antigravity | 0.958 | 30 | 61/61 | 0.072 | 48–57 | 48–57 |
| Qwen4-35B-A3B (high) · ZCode | 0.959 | 28 | 61/61 | 0.073 | 49–65 | 49–65 |
| DeepSeek V4.1 Flash (low) · fx | 0.962 | 29 | 65/65 | 0.071 | 50–64 | 50–64 |
| GLM-5.3 Flash (high) · OpenCode | 0.963 | 31 | 65/65 | 0.068 | 48–60 | 48–60 |
| DeepSeek V4.1 Flash (high) · Hermes | 0.964 | 30 | 71/71 | 0.069 | 49–63 | 49–63 |
| DeepSeek V4.1 Flash (high) · Kimi Code | 0.965 | 31 | 62/62 | 0.068 | 55–63 | 55–63 |
| DeepSeek V4.1 Flash (high) · ZCode | 0.968 | 29 | 67/67 | 0.072 | 55–70 | 56–70 |
| GLM-5.3 Flash (high) · Grok Build | 0.969 | 27 | 60/60 | 0.079 | 51–66 | 51–66 |
| DeepSeek V4.1 Flash (high) · OpenClaw | 0.970 | 32 | 75/75 | 0.066 | 55–71 | 55–71 |
| GLM-5.3 Flash (high) · Cline | 0.970 | 28 | 59/59 | 0.073 | 57–70 | 57–70 |
| DeepSeek V4.1 Flash (high) · fx | 0.973 | 29 | 66/66 | 0.072 | 57–77 | 55–77 |
| GLM-5.3 Flash (high) · ZCode | 0.973 | 28 | 65/65 | 0.074 | 55–69 | 55–69 |
| GLM-5.3 Flash (high) · Mistral Vibe | 0.974 | 29 | 62/62 | 0.071 | 54–67 | 54–67 |
| DeepSeek V4.1 Flash (high) · oh-my-pi | 0.981 | 29 | 69/69 | 0.072 | 60–79 | 60–79 |
| DeepSeek V4.1 Flash (low) · pi | 0.981 | 31 | 73/73 | 0.068 | 58–79 | 58–79 |
| Qwen4-35B-A3B (high) · mini-SWE-agent | 0.981 | 28 | 61/61 | 0.073 | 55–78 | 55–78 |
| Qwen4-35B-A3B (high) · oh-my-pi | 0.982 | 31 | 64/64 | 0.068 | 65–76 | 65–76 |
| GLM-5.3 Flash (high) · Copilot CLI | 0.983 | 30 | 61/61 | 0.069 | 66–77 | 66–77 |
| GLM-5.3 Flash (high) · Kimi Code | 0.983 | 30 | 69/69 | 0.070 | 55–80 | 57–78 |
| DeepSeek V4.1 Flash (high) · OpenCode | 0.984 | 31 | 75/75 | 0.067 | 65–80 | 65–80 |
| Qwen4-35B-A3B (high) · Kimi Code | 0.985 | 28 | 53/53 | 0.073 | 65–79 | 65–79 |
| DeepSeek V4.1 Flash (high) · Antigravity | 0.986 | 32 | 77/77 | 0.066 | 49–83 | 49–83 |
| GLM-5.3 Flash (high) · Reasonix | 0.987 | 28 | 65/65 | 0.073 | 68–78 | 68–78 |
| GLM-5.3 Flash (low) · DeepSeek Harness | 0.988 | 28 | 65/65 | 0.072 | 70–79 | 70–79 |
| Qwen4-35B-A3B (high) · Hermes | 0.988 | 30 | 64/64 | 0.070 | 67–84 | 67–84 |
| Qwen4-35B-A3B (high) · Codex | 0.990 | 28 | 51/51 | 0.073 | 67–86 | 67–86 |
| DeepSeek V4.1 Flash (high) · Grok Build | 0.992 | 29 | 74/74 | 0.072 | 54–87 | 54–87 |
| GLM-5.3 Flash (high) · OpenClaw | 0.994 | 26 | 58/58 | 0.082 | 70–87 | 72–87 |
| GLM-5.3 Flash (high) · Claude Code | 0.996 | 29 | 61/61 | 0.071 | 71–89 | 71–89 |
| GLM-5.3 Flash (high) · fx | 0.999 | 31 | 66/66 | 0.067 | 77–88 | 78–88 |
| Qwen4-35B-A3B (high) · OpenClaw | 0.999 | 29 | 61/62 | 0.071 | 63–88 | 63–88 |
| Qwen4-35B-A3B (high) · Reasonix | 0.999 | 30 | 63/63 | 0.069 | 78–88 | 78–88 |
| DeepSeek V4.1 Flash (low) · OpenCode | 1.000 | 29 | 76/76 | 0.072 | 55–88 | 55–88 |
| Qwen4-35B-A3B (high) · fx | 1.000 | 30 | 56/56 | 0.070 | 78–90 | 73–90 |
| Qwen4-35B-A3B (high) · Antigravity | 1.007 | 29 | 58/58 | 0.071 | 80–94 | 81–94 |
| Qwen4-35B-A3B (high) · OpenCode | 1.011 | 26 | 53/53 | 0.084 | 82–93 | 82–93 |
| Qwen4-35B-A3B (high) · Claude Code | 1.013 | 30 | 68/68 | 0.073 | 87–94 | 87–94 |
| DeepSeek V4.1 Flash (high) · pi | 1.014 | 28 | 68/68 | 0.074 | 81–94 | 81–94 |
| DeepSeek V4.1 Flash (high) · DeepSeek Harness | 1.015 | 30 | 73/73 | 0.072 | 89–93 | 89–93 |
| GLM-5.3 Flash (low) · mini-SWE-agent | 1.015 | 30 | 61/61 | 0.069 | 88–94 | 88–94 |
| Qwen4-35B-A3B (high) · OpenHands SDK | 1.015 | 29 | 59/59 | 0.074 | 57–95 | 57–95 |
| Ripple-65B Preview · Qwen Code | 1.022 | 25 | 38/38 | 0.086 | 82–97 | 82–97 |
| Qwen4-35B-A3B (high) · Grok Build | 1.024 | 32 | 71/71 | 0.066 | 91–95 | 91–95 |
| GLM-5.3 Flash (high) · Hermes | 1.037 | 29 | 66/66 | 0.070 | 91–97 | 91–97 |
| DeepSeek V4.1 Flash (low) · DeepSeek Harness | 1.051 | 31 | 82/82 | 0.067 | 84–99 | 84–99 |
| DeepSeek V4.1 Flash (high) · mini-SWE-agent | 1.053 | 29 | 69/69 | 0.072 | 96–100 | 96–100 |
| Ripple-65B Preview · fx | 1.054 | 24 | 42/42 | 0.092 | 96–100 | 96–100 |
| GLM-5.3 Flash (high) · DeepSeek Harness | 1.059 | 28 | 61/61 | 0.074 | 97–102 | 97–102 |
| DeepSeek V4.1 Flash (low) · mini-SWE-agent | 1.078 | 28 | 62/62 | 0.076 | 100–105 | 100–105 |
| Ripple-65B Preview · Grok Build | 1.078 | 27 | 51/51 | 0.078 | 101–107 | 101–107 |
| Inkling 2 Mini (max) · Antigravity | 1.086 | 23 | 45/45 | 0.088 | 101–106 | 101–106 |
| Inkling 2 Mini (max) · pi | 1.087 | 22 | 37/37 | 0.092 | 100–110 | 100–110 |
| GLM-5.3 Flash (high) · mini-SWE-agent | 1.095 | 30 | 65/65 | 0.069 | 103–111 | 103–111 |
| Qwen4-35B-A3B (high) · DeepSeek Harness | 1.096 | 31 | 68/68 | 0.068 | 101–113 | 101–113 |
| Ripple-65B Preview · Hermes | 1.098 | 29 | 49/49 | 0.071 | 102–116 | 102–116 |
| Ripple-65B Preview · pi | 1.099 | 26 | 45/45 | 0.083 | 102–114 | 102–113 |
| Inkling 2 Mini (max) · Claude Code | 1.101 | 20 | 32/32 | 0.113 | 98–115 | 98–115 |
| Ripple-65B Preview · Kimi Code | 1.102 | 25 | 47/47 | 0.084 | 104–114 | 104–114 |
| Ripple-65B Preview · OpenCode | 1.110 | 26 | 52/52 | 0.079 | 106–120 | 106–120 |
| Inkling 2 Mini (max) · Codex | 1.111 | 21 | 39/39 | 0.101 | 104–117 | 104–117 |
| Inkling 2 Mini (max) · OpenHands SDK | 1.114 | 20 | 30/30 | 0.110 | 107–116 | 110–116 |
| Inkling 2 Mini (max) · OpenCode | 1.116 | 24 | 46/46 | 0.090 | 108–121 | 108–121 |
| Ripple-65B Preview · Cline | 1.118 | 26 | 44/44 | 0.082 | 108–121 | 108–121 |
| Inkling 2 Mini (max) · OpenClaw | 1.119 | 24 | 46/46 | 0.087 | 105–120 | 108–120 |
| Inkling 2 Mini (max) · ZCode | 1.121 | 20 | 36/36 | 0.109 | 109–119 | 109–119 |
| Ripple-65B Preview · oh-my-pi | 1.129 | 28 | 45/45 | 0.077 | 112–123 | 112–124 |
| Ripple-65B Preview · OpenHands SDK | 1.129 | 22 | 28/28 | 0.099 | 111–127 | 111–127 |
| Inkling 2 Mini (max) · Reasonix | 1.130 | 16 | 26/26 | 0.119 | 108–123 | 108–123 |
| Ripple-65B Preview · Claude Code | 1.136 | 23 | 42/42 | 0.092 | 110–132 | 110–131 |
| Ripple-65B Preview · Reasonix | 1.141 | 19 | 29/29 | 0.108 | 118–127 | 118–129 |
| Ripple-65B Preview · Copilot CLI | 1.142 | 27 | 51/51 | 0.081 | 117–129 | 117–129 |
| Ripple-65B Preview · DeepSeek Harness | 1.142 | 24 | 45/45 | 0.084 | 119–126 | 118–126 |
| Inkling 2 Mini (max) · DeepSeek Harness | 1.145 | 25 | 49/49 | 0.086 | 112–128 | 112–128 |
| Inkling 2 Mini (max) · Kimi Code | 1.148 | 23 | 44/44 | 0.087 | 122–128 | 121–128 |
| Inkling 2 Mini (max) · Copilot CLI | 1.152 | 24 | 45/45 | 0.084 | 122–130 | 123–130 |
| Ripple-65B Preview · OpenClaw | 1.156 | 19 | 34/34 | 0.129 | 120–130 | 120–130 |
| Inkling 2 Mini (max) · oh-my-pi | 1.167 | 23 | 40/40 | 0.092 | 120–130 | 119–130 |
| Ripple-65B Preview · Antigravity | 1.168 | 26 | 50/50 | 0.091 | 125–131 | 125–131 |
| Inkling 2 Mini (max) · Hermes | 1.186 | 24 | 42/42 | 0.082 | 129–133 | 129–133 |
| Inkling 2 Mini (max) · Cline | 1.187 | 25 | 45/45 | 0.084 | 131–133 | 131–133 |
| Inkling 2 Mini (max) · Grok Build | 1.202 | 21 | 42/42 | 0.098 | 131–134 | 131–134 |
| Inkling 2 Mini (max) · mini-SWE-agent | 1.209 | 24 | 46/46 | 0.087 | 132–134 | 132–134 |
| Ripple-65B Preview · Codex | 1.230 | 26 | 51/51 | 0.086 | 135–135 | 135–135 |
| Ripple-65B Preview · mini-SWE-agent | 1.306 | 20 | 40/40 | 0.113 | 136–136 | 136–136 |
| Inkling 2 Mini (max) · fx | 1.068 | 1 | 1/1 | 1.000 | — | — |
| Inkling 2 Mini (max) · Mistral Vibe | — | 0 | 0/0 | — | — | — |
| Inkling 2 Mini (max) · Qwen Code | 1.104 | 12 | 16/16 | 0.180 | — | — |
| Ripple-65B Preview · ZCode | 0.903 | 1 | 1/43 | 1.000 | — | — |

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
