# Same-task net ratio diagnostics

Panel: `hlb-deepswe-v1.1-typescript-140-pooled-80-20` · `same-task-net-diagnostics-v1`

These diagnostics do not change the website ranking. Lower footprint is not better coding quality.

## Coverage and influence

| Configuration | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range |
|---|---:|---:|---:|---:|---:|---:|
| GLM-5.3 Flash (high) · Codex | 0.863 | 22 | 35/36 | 0.090 | 1–2 | 1–2 |
| GLM-5.3 Flash (low) · OpenHands SDK | 0.877 | 19 | 37/39 | 0.091 | 1–7 | 1–7 |
| GLM-5.3 Flash (low) · Qwen Code | 0.886 | 25 | 44/47 | 0.076 | 2–5 | 2–6 |
| GLM-5.3 Flash (low) · Cline | 0.891 | 22 | 45/47 | 0.094 | 3–7 | 3–5 |
| GLM-5.3 Flash (low) · Grok Build | 0.896 | 25 | 58/61 | 0.078 | 2–9 | 2–8 |
| GLM-5.3 Flash (low) · ZCode | 0.901 | 26 | 44/48 | 0.072 | 4–11 | 4–11 |
| DeepSeek V4.1 Flash (low) · Reasonix | 0.903 | 22 | 52/57 | 0.083 | 4–13 | 3–13 |
| DeepSeek V4.1 Flash (low) · Mistral Vibe | 0.904 | 25 | 54/57 | 0.077 | 4–22 | 4–26 |
| DeepSeek V4.1 Flash (low) · Cline | 0.908 | 23 | 51/55 | 0.091 | 7–16 | 6–18 |
| DeepSeek V4.1 Flash (low) · fx | 0.908 | 26 | 53/57 | 0.077 | 4–20 | 6–15 |
| DeepSeek V4.1 Flash (low) · Kimi Code | 0.910 | 29 | 57/61 | 0.068 | 7–15 | 7–16 |
| Qwen4-35B-A3B (high) · Codex | 0.910 | 20 | 39/43 | 0.091 | 6–16 | 6–16 |
| GLM-5.3 Flash (low) · Reasonix | 0.911 | 25 | 46/48 | 0.075 | 6–19 | 6–19 |
| GLM-5.3 Flash (low) · pi | 0.913 | 23 | 45/50 | 0.079 | 10–21 | 10–21 |
| GLM-5.3 Flash (low) · fx | 0.918 | 26 | 53/57 | 0.074 | 11–20 | 11–22 |
| DeepSeek V4.1 Flash (low) · oh-my-pi | 0.920 | 23 | 49/54 | 0.079 | 7–20 | 7–22 |
| GLM-5.3 Flash (low) · oh-my-pi | 0.920 | 26 | 48/51 | 0.077 | 13–20 | 9–20 |
| GLM-5.3 Flash (low) · Hermes | 0.922 | 23 | 49/53 | 0.085 | 14–21 | 14–24 |
| GLM-5.3 Flash (low) · Mistral Vibe | 0.924 | 21 | 44/47 | 0.098 | 11–25 | 11–23 |
| Qwen4-35B-A3B (high) · Mistral Vibe | 0.925 | 23 | 50/56 | 0.086 | 15–23 | 9–28 |
| DeepSeek V4.1 Flash (low) · Qwen Code | 0.930 | 23 | 51/53 | 0.080 | 17–31 | 17–31 |
| GLM-5.3 Flash (low) · Copilot CLI | 0.934 | 19 | 40/42 | 0.103 | 9–30 | 11–30 |
| DeepSeek V4.1 Flash (low) · Claude Code | 0.935 | 25 | 56/60 | 0.083 | 20–32 | 19–31 |
| GLM-5.3 Flash (low) · Claude Code | 0.936 | 24 | 52/55 | 0.085 | 19–35 | 19–36 |
| GLM-5.3 Flash (low) · OpenCode | 0.936 | 28 | 54/57 | 0.067 | 16–31 | 21–31 |
| DeepSeek V4.1 Flash (high) · Reasonix | 0.940 | 24 | 48/51 | 0.077 | 19–38 | 21–38 |
| GLM-5.3 Flash (low) · Kimi Code | 0.940 | 23 | 46/47 | 0.091 | 15–37 | 15–38 |
| Qwen4-35B-A3B (high) · Cline | 0.940 | 21 | 44/48 | 0.091 | 19–33 | 18–34 |
| DeepSeek V4.1 Flash (high) · Copilot CLI | 0.941 | 25 | 58/63 | 0.078 | 21–38 | 21–43 |
| GLM-5.3 Flash (low) · Antigravity | 0.941 | 25 | 47/51 | 0.080 | 22–38 | 14–38 |
| DeepSeek V4.1 Flash (high) · Qwen Code | 0.944 | 26 | 56/60 | 0.082 | 17–36 | 27–34 |
| DeepSeek V4.1 Flash (high) · Cline | 0.945 | 25 | 58/63 | 0.079 | 22–41 | 22–39 |
| DeepSeek V4.1 Flash (high) · Mistral Vibe | 0.947 | 24 | 55/58 | 0.083 | 29–37 | 28–51 |
| DeepSeek V4.1 Flash (high) · oh-my-pi | 0.948 | 23 | 47/49 | 0.088 | 25–44 | 25–38 |
| DeepSeek V4.1 Flash (high) · OpenHands SDK | 0.950 | 28 | 64/68 | 0.070 | 24–40 | 24–44 |
| GLM-5.3 Flash (high) · Claude Code | 0.951 | 22 | 46/49 | 0.082 | 28–40 | 26–40 |
| DeepSeek V4.1 Flash (low) · OpenCode | 0.954 | 24 | 61/65 | 0.077 | 29–43 | 29–43 |
| GLM-5.3 Flash (high) · Reasonix | 0.955 | 19 | 43/47 | 0.089 | 29–47 | 29–54 |
| DeepSeek V4.1 Flash (low) · Hermes | 0.958 | 20 | 45/48 | 0.097 | 14–46 | 15–50 |
| DeepSeek V4.1 Flash (low) · Antigravity | 0.959 | 24 | 54/59 | 0.079 | 37–45 | 37–49 |
| GLM-5.3 Flash (low) · OpenClaw | 0.959 | 24 | 50/52 | 0.080 | 29–47 | 34–44 |
| DeepSeek V4.1 Flash (low) · OpenHands SDK | 0.962 | 28 | 52/56 | 0.072 | 36–48 | 36–48 |
| Qwen4-35B-A3B (high) · mini-SWE-agent | 0.962 | 26 | 51/55 | 0.077 | 32–50 | 32–50 |
| GLM-5.3 Flash (high) · ZCode | 0.967 | 23 | 52/56 | 0.088 | 36–51 | 33–50 |
| GLM-5.3 Flash (high) · Cline | 0.968 | 24 | 48/51 | 0.084 | 40–52 | 31–52 |
| GLM-5.3 Flash (high) · Grok Build | 0.968 | 24 | 59/63 | 0.077 | 39–54 | 39–74 |
| Qwen4-35B-A3B (high) · Hermes | 0.968 | 23 | 47/51 | 0.083 | 35–58 | 35–58 |
| DeepSeek V4.1 Flash (high) · Claude Code | 0.970 | 24 | 52/58 | 0.081 | 43–59 | 43–65 |
| DeepSeek V4.1 Flash (low) · pi | 0.970 | 26 | 56/61 | 0.074 | 39–53 | 41–54 |
| DeepSeek V4.1 Flash (high) · Grok Build | 0.972 | 26 | 60/65 | 0.078 | 40–53 | 44–52 |
| GLM-5.3 Flash (high) · oh-my-pi | 0.972 | 23 | 49/54 | 0.078 | 38–56 | 34–56 |
| DeepSeek V4.1 Flash (low) · Codex | 0.975 | 29 | 58/63 | 0.069 | 40–67 | 40–59 |
| GLM-5.3 Flash (high) · Antigravity | 0.976 | 23 | 52/56 | 0.086 | 43–68 | 43–78 |
| GLM-5.3 Flash (high) · Qwen Code | 0.978 | 23 | 50/53 | 0.085 | 47–62 | 47–66 |
| DeepSeek V4.1 Flash (high) · ZCode | 0.979 | 27 | 61/64 | 0.075 | 42–62 | 47–62 |
| GLM-5.3 Flash (low) · DeepSeek Harness | 0.979 | 23 | 52/56 | 0.083 | 52–60 | 52–61 |
| GLM-5.3 Flash (high) · Mistral Vibe | 0.980 | 24 | 58/61 | 0.085 | 45–66 | 45–76 |
| DeepSeek V4.1 Flash (high) · Kimi Code | 0.983 | 29 | 59/61 | 0.068 | 51–63 | 44–65 |
| DeepSeek V4.1 Flash (high) · OpenClaw | 0.983 | 26 | 52/54 | 0.077 | 50–68 | 50–69 |
| DeepSeek V4.1 Flash (low) · Copilot CLI | 0.985 | 23 | 48/51 | 0.088 | 42–68 | 51–67 |
| DeepSeek V4.1 Flash (high) · OpenCode | 0.986 | 27 | 63/66 | 0.072 | 54–68 | 54–72 |
| DeepSeek V4.1 Flash (low) · Grok Build | 0.987 | 26 | 56/59 | 0.074 | 55–75 | 55–75 |
| Qwen4-35B-A3B (high) · OpenHands SDK | 0.988 | 25 | 55/58 | 0.076 | 57–72 | 57–78 |
| DeepSeek V4.1 Flash (high) · Antigravity | 0.990 | 25 | 55/59 | 0.078 | 54–73 | 57–72 |
| Qwen4-35B-A3B (high) · OpenClaw | 0.990 | 24 | 53/58 | 0.079 | 56–72 | 56–76 |
| GLM-5.3 Flash (high) · Kimi Code | 0.992 | 24 | 53/56 | 0.076 | 50–78 | 50–82 |
| DeepSeek V4.1 Flash (low) · DeepSeek Harness | 0.993 | 27 | 60/64 | 0.074 | 56–84 | 61–82 |
| DeepSeek V4.1 Flash (low) · OpenClaw | 0.995 | 27 | 52/55 | 0.075 | 50–88 | 58–78 |
| Qwen4-35B-A3B (high) · oh-my-pi | 0.995 | 26 | 50/53 | 0.077 | 62–74 | 58–75 |
| Ripple-65B Preview · oh-my-pi | 0.995 | 16 | 26/27 | 0.122 | 51–80 | 51–80 |
| Qwen4-35B-A3B (high) · Kimi Code | 0.996 | 21 | 46/52 | 0.086 | 61–82 | 54–82 |
| GLM-5.3 Flash (high) · pi | 0.998 | 20 | 48/50 | 0.094 | 55–82 | 55–81 |
| Qwen4-35B-A3B (high) · pi | 1.000 | 21 | 47/52 | 0.090 | 63–78 | 54–79 |
| DeepSeek V4.1 Flash (low) · ZCode | 1.001 | 25 | 54/59 | 0.077 | 61–89 | 53–89 |
| Qwen4-35B-A3B (high) · fx | 1.001 | 23 | 42/46 | 0.077 | 58–86 | 59–86 |
| GLM-5.3 Flash (high) · OpenHands SDK | 1.002 | 26 | 50/54 | 0.074 | 50–81 | 50–81 |
| DeepSeek V4.1 Flash (high) · Hermes | 1.003 | 23 | 54/58 | 0.085 | 58–85 | 64–79 |
| Qwen4-35B-A3B (high) · Copilot CLI | 1.004 | 26 | 43/46 | 0.072 | 48–83 | 48–83 |
| DeepSeek V4.1 Flash (high) · fx | 1.007 | 25 | 53/57 | 0.079 | 55–86 | 61–86 |
| GLM-5.3 Flash (high) · Copilot CLI | 1.009 | 25 | 54/59 | 0.080 | 68–87 | 72–87 |
| DeepSeek V4.1 Flash (high) · pi | 1.011 | 27 | 63/69 | 0.074 | 75–87 | 66–87 |
| Qwen4-35B-A3B (high) · OpenCode | 1.012 | 24 | 49/53 | 0.088 | 68–95 | 68–97 |
| DeepSeek V4.1 Flash (high) · DeepSeek Harness | 1.014 | 27 | 64/68 | 0.074 | 73–90 | 79–86 |
| Qwen4-35B-A3B (high) · Qwen Code | 1.014 | 27 | 56/61 | 0.071 | 78–91 | 79–91 |
| DeepSeek V4.1 Flash (high) · Codex | 1.015 | 28 | 60/63 | 0.070 | 67–89 | 68–89 |
| GLM-5.3 Flash (high) · OpenCode | 1.015 | 26 | 52/57 | 0.078 | 76–88 | 60–88 |
| GLM-5.3 Flash (high) · fx | 1.020 | 25 | 50/56 | 0.075 | 79–89 | 79–89 |
| Qwen4-35B-A3B (high) · Grok Build | 1.025 | 25 | 52/57 | 0.077 | 83–93 | 83–103 |
| Qwen4-35B-A3B (high) · ZCode | 1.025 | 25 | 50/55 | 0.069 | 71–92 | 71–92 |
| Inkling 2 Mini (max) · Codex | 1.029 | 19 | 36/40 | 0.099 | 81–94 | 81–94 |
| GLM-5.3 Flash (high) · OpenClaw | 1.031 | 24 | 54/58 | 0.077 | 86–96 | 86–96 |
| Qwen4-35B-A3B (high) · Antigravity | 1.032 | 22 | 42/47 | 0.089 | 87–96 | 77–105 |
| GLM-5.3 Flash (high) · Hermes | 1.034 | 29 | 57/60 | 0.068 | 82–97 | 84–97 |
| Inkling 2 Mini (max) · oh-my-pi | 1.037 | 18 | 39/42 | 0.115 | 90–97 | 88–97 |
| GLM-5.3 Flash (high) · DeepSeek Harness | 1.038 | 23 | 58/61 | 0.083 | 85–102 | 90–104 |
| Qwen4-35B-A3B (high) · Claude Code | 1.043 | 24 | 56/61 | 0.078 | 90–102 | 90–102 |
| GLM-5.3 Flash (low) · mini-SWE-agent | 1.046 | 22 | 43/47 | 0.093 | 89–105 | 91–105 |
| Inkling 2 Mini (max) · OpenCode | 1.047 | 19 | 40/45 | 0.102 | 96–102 | 95–102 |
| Inkling 2 Mini (max) · Grok Build | 1.048 | 17 | 34/36 | 0.114 | 92–102 | 92–102 |
| Ripple-65B Preview · fx | 1.048 | 21 | 33/37 | 0.102 | 90–105 | 90–108 |
| Inkling 2 Mini (max) · Kimi Code | 1.049 | 20 | 35/40 | 0.092 | 95–102 | 95–102 |
| Ripple-65B Preview · Mistral Vibe | 1.051 | 16 | 23/25 | 0.120 | 91–106 | 91–106 |
| DeepSeek V4.1 Flash (low) · mini-SWE-agent | 1.059 | 28 | 60/65 | 0.067 | 92–108 | 88–108 |
| Inkling 2 Mini (max) · OpenClaw | 1.059 | 18 | 39/42 | 0.110 | 97–110 | 96–110 |
| Qwen4-35B-A3B (high) · Reasonix | 1.061 | 22 | 39/43 | 0.093 | 101–107 | 97–107 |
| DeepSeek V4.1 Flash (high) · mini-SWE-agent | 1.063 | 25 | 57/63 | 0.078 | 91–108 | 89–108 |
| Inkling 2 Mini (max) · Hermes | 1.070 | 20 | 37/42 | 0.099 | 101–110 | 101–111 |
| Inkling 2 Mini (max) · Copilot CLI | 1.071 | 15 | 31/36 | 0.132 | 106–109 | 106–108 |
| Inkling 2 Mini (max) · Cline | 1.072 | 20 | 35/40 | 0.101 | 105–110 | 105–109 |
| Inkling 2 Mini (max) · mini-SWE-agent | 1.081 | 18 | 36/41 | 0.112 | 105–111 | 99–110 |
| Ripple-65B Preview · Antigravity | 1.094 | 26 | 42/45 | 0.077 | 107–117 | 110–114 |
| Ripple-65B Preview · Grok Build | 1.094 | 19 | 37/40 | 0.102 | 109–114 | 108–114 |
| Inkling 2 Mini (max) · pi | 1.102 | 20 | 39/43 | 0.097 | 110–115 | 110–115 |
| Qwen4-35B-A3B (high) · DeepSeek Harness | 1.104 | 23 | 54/58 | 0.082 | 110–115 | 110–116 |
| Inkling 2 Mini (max) · DeepSeek Harness | 1.112 | 21 | 39/44 | 0.091 | 112–119 | 112–119 |
| Ripple-65B Preview · Qwen Code | 1.115 | 15 | 23/25 | 0.147 | 114–117 | 114–116 |
| Inkling 2 Mini (max) · Antigravity | 1.119 | 16 | 32/36 | 0.137 | 110–122 | 109–124 |
| Inkling 2 Mini (max) · Claude Code | 1.122 | 21 | 31/35 | 0.101 | 112–120 | 110–119 |
| GLM-5.3 Flash (high) · mini-SWE-agent | 1.130 | 27 | 56/59 | 0.073 | 116–125 | 116–120 |
| Inkling 2 Mini (max) · ZCode | 1.134 | 21 | 32/35 | 0.100 | 115–123 | 112–123 |
| Ripple-65B Preview · OpenHands SDK | 1.138 | 17 | 21/23 | 0.128 | 113–125 | 113–125 |
| Ripple-65B Preview · Reasonix | 1.146 | 17 | 30/33 | 0.116 | 117–126 | 117–123 |
| Ripple-65B Preview · Kimi Code | 1.150 | 23 | 47/52 | 0.094 | 117–124 | 117–123 |
| Ripple-65B Preview · Cline | 1.154 | 19 | 30/35 | 0.105 | 119–125 | 117–124 |
| Ripple-65B Preview · pi | 1.165 | 22 | 39/44 | 0.083 | 121–126 | 120–126 |
| Ripple-65B Preview · Claude Code | 1.179 | 18 | 29/33 | 0.111 | 122–127 | 122–127 |
| Ripple-65B Preview · Hermes | 1.187 | 24 | 43/47 | 0.081 | 123–127 | 122–127 |
| Ripple-65B Preview · Codex | 1.221 | 23 | 41/46 | 0.086 | 126–129 | 126–129 |
| Ripple-65B Preview · OpenCode | 1.288 | 23 | 40/45 | 0.085 | 127–130 | 127–130 |
| Ripple-65B Preview · Copilot CLI | 1.292 | 24 | 46/49 | 0.085 | 127–130 | 127–130 |
| GLM-5.3 Flash (low) · Codex | 0.817 | 13 | 21/25 | 0.149 | — | — |
| Inkling 2 Mini (max) · fx | 1.024 | 7 | 8/8 | 0.237 | — | — |
| Inkling 2 Mini (max) · Mistral Vibe | — | 0 | 0/0 | — | — | — |
| Inkling 2 Mini (max) · OpenHands SDK | 1.106 | 12 | 20/22 | 0.158 | — | — |
| Inkling 2 Mini (max) · Qwen Code | 1.029 | 9 | 14/14 | 0.246 | — | — |
| Inkling 2 Mini (max) · Reasonix | 1.072 | 12 | 16/16 | 0.152 | — | — |
| Ripple-65B Preview · DeepSeek Harness | 1.235 | 14 | 31/34 | 0.171 | — | — |
| Ripple-65B Preview · mini-SWE-agent | 1.370 | 14 | 23/28 | 0.129 | — | — |
| Ripple-65B Preview · OpenClaw | 1.114 | 10 | 13/15 | 0.214 | — | — |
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
