# Same-task net ratio diagnostics

Panel: `hlb-deepswe-v1.1-javascript-140-pooled-80-20` · `same-task-net-diagnostics-v2`

Ratios compare net units against the human fix on the same solved tasks. Ranking requires at least 3 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GLM-5.3 Flash (low) · OpenClaw | 1 | 0.559 | 3 | 5/5 | 0.403 | 1–2 | 1–1 | 3/4 |
| GLM-5.3 Flash (low) · OpenCode | 2 | 0.574 | 3 | 7/7 | 0.403 | 2–4 | 2–2 | 3/4 |
| GLM-5.3 Flash (low) · Kimi Code | 3 | 0.586 | 3 | 7/7 | 0.403 | 3–6 | 3–3 | 3/4 |
| GLM-5.3 Flash (high) · Codex | 4 | 0.618 | 4 | 6/6 | 0.305 | 1–9 | 2–9 | 1/4 |
| GLM-5.3 Flash (low) · Qwen Code | 5 | 0.629 | 3 | 5/5 | 0.403 | 8–9 | 8–8 | 3/4 |
| GLM-5.3 Flash (low) · Antigravity | 6 | 0.631 | 3 | 6/6 | 0.403 | 9–10 | 9–9 | 3/4 |
| GLM-5.3 Flash (high) · OpenHands SDK | 7 | 0.632 | 4 | 8/8 | 0.305 | 1–10 | 1–10 | 1/4 |
| Qwen4-35B-A3B (high) · pi | 8 | 0.644 | 3 | 9/9 | 0.403 | 11–12 | 12–12 | 3/4 |
| GLM-5.3 Flash (low) · pi | 9 | 0.645 | 4 | 7/7 | 0.305 | 1–13 | 1–13 | 1/4 |
| Qwen4-35B-A3B (high) · mini-SWE-agent | 10 | 0.650 | 4 | 8/8 | 0.305 | 3–14 | 4–14 | 1/4 |
| GLM-5.3 Flash (high) · Copilot CLI | 11 | 0.657 | 3 | 7/8 | 0.403 | 14–16 | 16–16 | 3/4 |
| GLM-5.3 Flash (low) · DeepSeek Harness | 12 | 0.660 | 4 | 7/7 | 0.305 | 3–19 | 3–19 | 1/4 |
| GLM-5.3 Flash (low) · Hermes | 13 | 0.673 | 3 | 7/7 | 0.400 | 3–24 | 3–24 | 2/4 |
| Qwen4-35B-A3B (high) · oh-my-pi | 14 | 0.679 | 3 | 7/7 | 0.403 | 17–28 | 28–28 | 3/4 |
| Qwen4-35B-A3B (high) · Mistral Vibe | 15 | 0.682 | 4 | 7/7 | 0.305 | 5–30 | 5–30 | 1/4 |
| Qwen4-35B-A3B (high) · Reasonix | 16 | 0.687 | 3 | 8/8 | 0.403 | 18–33 | 33–33 | 3/4 |
| GLM-5.3 Flash (low) · Codex | 17 | 0.690 | 3 | 4/4 | 0.403 | 20–35 | 35–35 | 3/4 |
| GLM-5.3 Flash (high) · Cline | 18 | 0.706 | 4 | 10/10 | 0.305 | 7–39 | 8–39 | 1/4 |
| Qwen4-35B-A3B (high) · OpenClaw | 19 | 0.713 | 4 | 7/7 | 0.305 | 8–43 | 10–43 | 1/4 |
| GLM-5.3 Flash (low) · ZCode | 20 | 0.716 | 3 | 6/6 | 0.403 | 22–45 | 45–45 | 3/4 |
| GLM-5.3 Flash (high) · Reasonix | 21 | 0.719 | 3 | 6/6 | 0.403 | 23–46 | 46–46 | 3/4 |
| GLM-5.3 Flash (low) · Claude Code | 22 | 0.723 | 4 | 7/7 | 0.305 | 7–47 | 7–47 | 1/4 |
| GLM-5.3 Flash (low) · Cline | 22 | 0.723 | 4 | 7/7 | 0.305 | 9–47 | 12–47 | 1/4 |
| GLM-5.3 Flash (low) · fx | 24 | 0.735 | 4 | 7/7 | 0.305 | 6–56 | 6–56 | 1/4 |
| GLM-5.3 Flash (high) · OpenClaw | 25 | 0.749 | 3 | 8/8 | 0.403 | 25–68 | 68–68 | 3/4 |
| DeepSeek V4.1 Flash (high) · Kimi Code | 26 | 0.755 | 4 | 7/7 | 0.305 | 8–70 | 8–70 | 1/4 |
| DeepSeek V4.1 Flash (high) · oh-my-pi | 27 | 0.774 | 4 | 9/9 | 0.305 | 9–74 | 9–74 | 1/4 |
| Inkling 2 Mini (max) · Grok Build | 27 | 0.774 | 3 | 7/7 | 0.403 | 29–74 | 74–74 | 3/4 |
| GLM-5.3 Flash (high) · fx | 29 | 0.776 | 3 | 6/6 | 0.400 | 11–77 | 11–77 | 2/4 |
| Inkling 2 Mini (max) · Reasonix | 30 | 0.777 | 3 | 6/6 | 0.403 | 30–78 | 78–78 | 3/4 |
| Qwen4-35B-A3B (high) · Grok Build | 31 | 0.783 | 3 | 8/8 | 0.403 | 31–79 | 79–79 | 3/4 |
| Qwen4-35B-A3B (high) · Antigravity | 32 | 0.807 | 3 | 8/8 | 0.403 | 32–83 | 83–83 | 3/4 |
| Ripple-65B Preview · Antigravity | 33 | 0.815 | 3 | 7/7 | 0.403 | 33–86 | 86–86 | 3/4 |
| GLM-5.3 Flash (high) · Antigravity | 34 | 0.827 | 3 | 7/7 | 0.403 | 34–90 | 90–90 | 3/4 |
| Ripple-65B Preview · OpenCode | 35 | 0.832 | 3 | 6/6 | 0.403 | 35–93 | 93–93 | 3/4 |
| GLM-5.3 Flash (low) · mini-SWE-agent | 36 | 0.849 | 4 | 9/9 | 0.305 | 14–97 | 14–97 | 1/4 |
| GLM-5.3 Flash (high) · mini-SWE-agent | 37 | 0.851 | 4 | 11/11 | 0.305 | 14–98 | 15–98 | 1/4 |
| DeepSeek V4.1 Flash (low) · Reasonix | 38 | 0.870 | 5 | 9/9 | 0.237 | 16–36 | 1–19 | 0/4 |
| DeepSeek V4.1 Flash (low) · Cline | 39 | 0.903 | 5 | 11/11 | 0.237 | 17–58 | 6–58 | 0/4 |
| DeepSeek V4.1 Flash (high) · OpenHands SDK | 40 | 0.907 | 4 | 9/9 | 0.292 | 5–37 | 2–37 | 0/4 |
| DeepSeek V4.1 Flash (low) · Hermes | 41 | 0.914 | 4 | 6/6 | 0.292 | 4–38 | 4–31 | 0/4 |
| DeepSeek V4.1 Flash (high) · DeepSeek Harness | 42 | 0.919 | 5 | 15/15 | 0.237 | 19–40 | 3–27 | 0/4 |
| DeepSeek V4.1 Flash (high) · Codex | 43 | 0.926 | 5 | 11/11 | 0.237 | 21–42 | 8–41 | 0/4 |
| DeepSeek V4.1 Flash (low) · Mistral Vibe | 44 | 0.928 | 5 | 9/9 | 0.237 | 20–51 | 15–27 | 0/4 |
| Ripple-65B Preview · Hermes | 45 | 0.931 | 3 | 6/6 | 0.403 | 41–106 | 106–106 | 3/4 |
| DeepSeek V4.1 Flash (high) · Claude Code | 46 | 0.938 | 4 | 8/8 | 0.292 | 18–56 | 7–56 | 0/4 |
| DeepSeek V4.1 Flash (low) · oh-my-pi | 46 | 0.938 | 4 | 9/9 | 0.292 | 16–43 | 9–34 | 0/4 |
| DeepSeek V4.1 Flash (low) · Antigravity | 48 | 0.939 | 5 | 13/13 | 0.237 | 25–47 | 12–35 | 0/4 |
| DeepSeek V4.1 Flash (low) · Grok Build | 49 | 0.941 | 5 | 11/11 | 0.237 | 22–52 | 16–42 | 0/4 |
| DeepSeek V4.1 Flash (low) · OpenHands SDK | 50 | 0.942 | 4 | 10/10 | 0.292 | 15–45 | 4–38 | 0/4 |
| DeepSeek V4.1 Flash (low) · Copilot CLI | 51 | 0.945 | 5 | 11/11 | 0.237 | 25–53 | 13–53 | 0/4 |
| DeepSeek V4.1 Flash (high) · Grok Build | 52 | 0.948 | 5 | 10/10 | 0.237 | 19–64 | 19–64 | 0/4 |
| DeepSeek V4.1 Flash (high) · Qwen Code | 53 | 0.954 | 4 | 8/8 | 0.292 | 6–48 | 6–43 | 0/4 |
| DeepSeek V4.1 Flash (low) · DeepSeek Harness | 53 | 0.954 | 5 | 11/11 | 0.237 | 24–54 | 10–54 | 0/4 |
| Qwen4-35B-A3B (high) · fx | 55 | 0.956 | 3 | 5/5 | 0.389 | 20–110 | 110–110 | 3/4 |
| DeepSeek V4.1 Flash (high) · fx | 56 | 0.961 | 5 | 11/11 | 0.237 | 31–59 | 20–37 | 0/4 |
| DeepSeek V4.1 Flash (high) · Cline | 57 | 0.967 | 4 | 11/11 | 0.292 | 24–50 | 11–47 | 0/4 |
| DeepSeek V4.1 Flash (low) · pi | 58 | 0.972 | 5 | 10/10 | 0.237 | 23–68 | 23–68 | 0/4 |
| DeepSeek V4.1 Flash (high) · OpenClaw | 59 | 0.980 | 5 | 12/12 | 0.237 | 32–59 | 21–49 | 0/4 |
| DeepSeek V4.1 Flash (low) · ZCode | 60 | 0.984 | 4 | 11/11 | 0.292 | 30–53 | 18–46 | 0/4 |
| Ripple-65B Preview · pi | 61 | 0.992 | 3 | 6/6 | 0.403 | 55–113 | 113–113 | 3/4 |
| DeepSeek V4.1 Flash (high) · Hermes | 62 | 0.993 | 4 | 10/10 | 0.292 | 32–56 | 21–45 | 0/4 |
| Qwen4-35B-A3B (high) · Codex | 62 | 0.993 | 4 | 7/7 | 0.292 | 29–56 | 17–48 | 0/4 |
| DeepSeek V4.1 Flash (high) · OpenCode | 64 | 0.996 | 5 | 11/11 | 0.237 | 31–76 | 19–76 | 0/4 |
| DeepSeek V4.1 Flash (low) · fx | 65 | 0.998 | 4 | 11/11 | 0.292 | 22–58 | 22–51 | 0/4 |
| DeepSeek V4.1 Flash (high) · Mistral Vibe | 66 | 1.015 | 5 | 10/10 | 0.237 | 39–77 | 38–55 | 0/4 |
| DeepSeek V4.1 Flash (low) · Claude Code | 67 | 1.021 | 5 | 9/9 | 0.237 | 29–99 | 29–99 | 0/4 |
| DeepSeek V4.1 Flash (low) · Kimi Code | 67 | 1.021 | 5 | 8/8 | 0.237 | 43–69 | 32–51 | 0/4 |
| DeepSeek V4.1 Flash (high) · Copilot CLI | 69 | 1.029 | 4 | 9/9 | 0.291 | 32–72 | 32–72 | 1/4 |
| DeepSeek V4.1 Flash (low) · Codex | 69 | 1.029 | 4 | 9/9 | 0.292 | 43–63 | 30–62 | 0/4 |
| GLM-5.3 Flash (high) · Mistral Vibe | 71 | 1.030 | 4 | 8/8 | 0.292 | 11–65 | 11–54 | 0/4 |
| DeepSeek V4.1 Flash (low) · mini-SWE-agent | 72 | 1.034 | 5 | 12/12 | 0.237 | 36–100 | 31–100 | 0/4 |
| DeepSeek V4.1 Flash (low) · OpenClaw | 73 | 1.036 | 5 | 10/10 | 0.237 | 38–85 | 35–85 | 0/4 |
| DeepSeek V4.1 Flash (high) · ZCode | 74 | 1.045 | 4 | 9/9 | 0.292 | 46–67 | 29–56 | 0/4 |
| DeepSeek V4.1 Flash (low) · OpenCode | 75 | 1.047 | 5 | 13/13 | 0.237 | 48–80 | 27–80 | 0/4 |
| GLM-5.3 Flash (high) · Grok Build | 76 | 1.055 | 5 | 11/11 | 0.237 | 49–79 | 44–53 | 0/4 |
| Ripple-65B Preview · Codex | 77 | 1.077 | 4 | 7/7 | 0.292 | 28–112 | 26–112 | 0/4 |
| DeepSeek V4.1 Flash (high) · Antigravity | 78 | 1.078 | 5 | 10/10 | 0.237 | 46–88 | 46–88 | 0/4 |
| GLM-5.3 Flash (high) · OpenCode | 78 | 1.078 | 4 | 9/9 | 0.292 | 18–74 | 18–63 | 0/4 |
| DeepSeek V4.1 Flash (low) · Qwen Code | 80 | 1.081 | 4 | 12/12 | 0.292 | 53–75 | 40–65 | 0/4 |
| Qwen4-35B-A3B (high) · ZCode | 81 | 1.082 | 5 | 11/11 | 0.237 | 22–85 | 22–59 | 0/4 |
| GLM-5.3 Flash (high) · Claude Code | 82 | 1.085 | 4 | 10/10 | 0.292 | 25–76 | 25–67 | 0/4 |
| Qwen4-35B-A3B (high) · Cline | 83 | 1.096 | 5 | 10/10 | 0.237 | 59–78 | 39–66 | 0/4 |
| Inkling 2 Mini (max) · Antigravity | 84 | 1.111 | 5 | 7/7 | 0.237 | 56–84 | 43–84 | 0/4 |
| Inkling 2 Mini (max) · oh-my-pi | 85 | 1.120 | 4 | 9/9 | 0.292 | 26–80 | 26–74 | 0/4 |
| GLM-5.3 Flash (high) · Qwen Code | 86 | 1.121 | 4 | 7/7 | 0.291 | 48–92 | 48–71 | 1/4 |
| Inkling 2 Mini (max) · DeepSeek Harness | 87 | 1.124 | 4 | 9/9 | 0.292 | 63–82 | 45–66 | 0/4 |
| Qwen4-35B-A3B (high) · Hermes | 88 | 1.133 | 5 | 11/11 | 0.237 | 58–96 | 57–69 | 0/4 |
| GLM-5.3 Flash (high) · Hermes | 89 | 1.138 | 4 | 8/8 | 0.292 | 66–84 | 48–75 | 0/4 |
| DeepSeek V4.1 Flash (high) · pi | 90 | 1.140 | 5 | 11/11 | 0.237 | 64–103 | 33–103 | 0/4 |
| Qwen4-35B-A3B (high) · Kimi Code | 91 | 1.150 | 4 | 7/7 | 0.292 | 30–86 | 30–80 | 0/4 |
| Inkling 2 Mini (max) · Kimi Code | 92 | 1.151 | 5 | 12/12 | 0.237 | 60–101 | 60–89 | 0/4 |
| Ripple-65B Preview · Kimi Code | 93 | 1.154 | 4 | 8/8 | 0.292 | 52–109 | 47–109 | 0/4 |
| DeepSeek V4.1 Flash (high) · mini-SWE-agent | 94 | 1.161 | 5 | 13/13 | 0.237 | 55–111 | 42–111 | 0/4 |
| GLM-5.3 Flash (high) · DeepSeek Harness | 95 | 1.163 | 5 | 10/10 | 0.237 | 57–100 | 57–96 | 0/4 |
| Inkling 2 Mini (max) · mini-SWE-agent | 95 | 1.163 | 4 | 9/9 | 0.292 | 70–89 | 49–87 | 0/4 |
| DeepSeek V4.1 Flash (high) · Reasonix | 97 | 1.177 | 4 | 7/7 | 0.292 | 57–101 | 51–101 | 0/4 |
| GLM-5.3 Flash (high) · Kimi Code | 98 | 1.184 | 4 | 8/8 | 0.292 | 71–91 | 53–86 | 0/4 |
| Inkling 2 Mini (max) · Codex | 99 | 1.201 | 4 | 6/6 | 0.292 | 73–93 | 56–90 | 0/4 |
| Qwen4-35B-A3B (high) · Copilot CLI | 100 | 1.203 | 4 | 9/9 | 0.292 | 61–94 | 59–88 | 0/4 |
| Ripple-65B Preview · Grok Build | 101 | 1.204 | 4 | 9/9 | 0.292 | 75–95 | 54–92 | 0/4 |
| Inkling 2 Mini (max) · OpenCode | 102 | 1.211 | 4 | 7/7 | 0.292 | 67–108 | 55–108 | 0/4 |
| Inkling 2 Mini (max) · OpenClaw | 103 | 1.215 | 4 | 8/8 | 0.292 | 78–98 | 58–86 | 0/4 |
| Inkling 2 Mini (max) · Claude Code | 104 | 1.218 | 4 | 7/7 | 0.292 | 76–99 | 61–94 | 0/4 |
| GLM-5.3 Flash (high) · pi | 105 | 1.230 | 4 | 9/9 | 0.292 | 58–102 | 58–89 | 0/4 |
| Inkling 2 Mini (max) · Cline | 106 | 1.235 | 3 | 8/8 | 0.378 | 63–103 | 63–63 | 3/4 |
| Ripple-65B Preview · oh-my-pi | 107 | 1.242 | 4 | 8/8 | 0.292 | 79–104 | 64–102 | 0/4 |
| Qwen4-35B-A3B (high) · OpenHands SDK | 108 | 1.247 | 4 | 7/7 | 0.292 | 44–105 | 44–90 | 0/4 |
| Inkling 2 Mini (max) · Copilot CLI | 109 | 1.253 | 4 | 8/8 | 0.291 | 69–113 | 69–104 | 1/4 |
| Qwen4-35B-A3B (high) · Qwen Code | 110 | 1.255 | 4 | 11/11 | 0.292 | 34–106 | 34–91 | 0/4 |
| Ripple-65B Preview · DeepSeek Harness | 111 | 1.268 | 3 | 4/4 | 0.378 | 71–107 | 71–71 | 3/4 |
| Inkling 2 Mini (max) · pi | 112 | 1.288 | 4 | 7/7 | 0.292 | 77–108 | 67–106 | 0/4 |
| Ripple-65B Preview · OpenHands SDK | 113 | 1.289 | 3 | 4/4 | 0.378 | 77–109 | 77–77 | 3/4 |
| Qwen4-35B-A3B (high) · Claude Code | 114 | 1.316 | 4 | 11/11 | 0.292 | 82–110 | 68–95 | 0/4 |
| Inkling 2 Mini (max) · OpenHands SDK | 115 | 1.321 | 3 | 4/4 | 0.378 | 81–111 | 81–81 | 3/4 |
| Inkling 2 Mini (max) · ZCode | 115 | 1.321 | 3 | 8/8 | 0.378 | 81–111 | 81–81 | 3/4 |
| Qwen4-35B-A3B (high) · OpenCode | 117 | 1.371 | 5 | 8/8 | 0.237 | 82–114 | 69–93 | 0/4 |
| Qwen4-35B-A3B (high) · DeepSeek Harness | 118 | 1.467 | 4 | 9/9 | 0.292 | 88–115 | 70–105 | 0/4 |
| GLM-5.3 Flash (high) · oh-my-pi | — | 0.760 | 2 | 6/6 | 0.586 | — | — | 4/4 |
| GLM-5.3 Flash (high) · ZCode | — | 0.651 | 2 | 5/5 | 0.586 | — | — | 4/4 |
| GLM-5.3 Flash (low) · Copilot CLI | — | 0.654 | 2 | 4/4 | 0.557 | — | — | 4/4 |
| GLM-5.3 Flash (low) · Grok Build | — | 0.617 | 2 | 6/6 | 0.586 | — | — | 4/4 |
| GLM-5.3 Flash (low) · Mistral Vibe | — | 0.703 | 2 | 3/3 | 0.586 | — | — | 4/4 |
| GLM-5.3 Flash (low) · oh-my-pi | — | 0.745 | 2 | 3/3 | 0.586 | — | — | 4/4 |
| GLM-5.3 Flash (low) · OpenHands SDK | — | 0.612 | 2 | 6/6 | 0.586 | — | — | 4/4 |
| GLM-5.3 Flash (low) · Reasonix | — | 0.673 | 2 | 6/6 | 0.586 | — | — | 4/4 |
| Inkling 2 Mini (max) · fx | — | — | 0 | 0/0 | — | — | — | 4/4 |
| Inkling 2 Mini (max) · Hermes | — | 0.833 | 2 | 4/4 | 0.586 | — | — | 4/4 |
| Inkling 2 Mini (max) · Mistral Vibe | — | — | 0 | 0/0 | — | — | — | 4/4 |
| Inkling 2 Mini (max) · Qwen Code | — | 0.923 | 1 | 1/1 | 1.000 | — | — | 4/4 |
| Ripple-65B Preview · Claude Code | — | 0.847 | 2 | 4/4 | 0.563 | — | — | 4/4 |
| Ripple-65B Preview · Cline | — | 0.885 | 2 | 4/4 | 0.586 | — | — | 4/4 |
| Ripple-65B Preview · Copilot CLI | — | 1.027 | 1 | 3/3 | 1.000 | — | — | 4/4 |
| Ripple-65B Preview · fx | — | 1.020 | 1 | 3/3 | 1.000 | — | — | 4/4 |
| Ripple-65B Preview · mini-SWE-agent | — | 1.270 | 2 | 3/3 | 0.563 | — | — | 4/4 |
| Ripple-65B Preview · Mistral Vibe | — | 0.656 | 2 | 2/2 | 0.563 | — | — | 4/4 |
| Ripple-65B Preview · OpenClaw | — | 0.959 | 1 | 2/2 | 1.000 | — | — | 4/4 |
| Ripple-65B Preview · Qwen Code | — | 0.703 | 2 | 3/3 | 0.586 | — | — | 4/4 |
| Ripple-65B Preview · Reasonix | — | 0.863 | 2 | 4/4 | 0.586 | — | — | 4/4 |
| Ripple-65B Preview · ZCode | — | — | 0 | 0/9 | — | — | — | 4/4 |

Largest task share divides the largest absolute per-task comparison footprint by the total comparison footprint. Cancellation can make it exceed 1. Rank ranges exclude unranked scenarios.

## Interpretation

- Descriptive sensitivity, not confidence intervals or a replacement ranking.
- Successful measured repairs only; missing footprints are not imputed.
- Omissions keep the original board metric and minimum task count.
- Human fixes are independent of competitors, so peer omission is inapplicable.
- Pairwise comparisons use all shared solved measured base tasks, without the three-peer gate.
- Repository omission tests influence; it is not a repository-cluster bootstrap.
- Harness, retry policy and upstream outcome validity are not inferred from model labels.
- Combined-language ranking is not evaluated; run this separately for each language board.

JSON includes missing-success reasons, top influences, unavailable scenarios, and pairwise matched-task means. Rank ranges are sensitivity extrema, not 95% intervals.
