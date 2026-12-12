# Same-task net ratio diagnostics

Panel: `hlb-deepswe-v1.1-go-140-pooled-80-20` · `same-task-net-diagnostics-v2`

Ratios compare net units against the human fix on the same solved tasks. Ranking requires at least 15 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GLM-5.3 Flash (low) · Codex | 1 | 0.770 | 19 | 28/28 | 0.100 | 1–1 | 1–2 | 0/29 |
| Qwen4-35B-A3B (high) · Mistral Vibe | 2 | 0.785 | 24 | 60/60 | 0.082 | 2–3 | 1–3 | 0/29 |
| GLM-5.3 Flash (low) · ZCode | 3 | 0.793 | 27 | 53/53 | 0.066 | 2–4 | 2–4 | 0/29 |
| DeepSeek V4.1 Flash (low) · Mistral Vibe | 4 | 0.795 | 28 | 58/58 | 0.073 | 3–4 | 3–4 | 0/29 |
| GLM-5.3 Flash (low) · Copilot CLI | 5 | 0.807 | 28 | 52/52 | 0.070 | 5–8 | 5–8 | 0/29 |
| DeepSeek V4.1 Flash (high) · Mistral Vibe | 6 | 0.809 | 27 | 62/62 | 0.072 | 5–11 | 5–11 | 0/29 |
| GLM-5.3 Flash (low) · Hermes | 6 | 0.809 | 29 | 58/58 | 0.069 | 5–10 | 5–10 | 0/29 |
| GLM-5.3 Flash (low) · OpenHands SDK | 8 | 0.811 | 27 | 48/48 | 0.075 | 5–15 | 5–15 | 0/29 |
| GLM-5.3 Flash (low) · Cline | 9 | 0.813 | 26 | 47/47 | 0.077 | 5–18 | 5–12 | 0/29 |
| GLM-5.3 Flash (low) · Kimi Code | 10 | 0.816 | 27 | 56/56 | 0.076 | 5–27 | 5–27 | 0/29 |
| Qwen4-35B-A3B (high) · Qwen Code | 11 | 0.818 | 27 | 58/58 | 0.066 | 5–16 | 5–18 | 0/29 |
| GLM-5.3 Flash (low) · oh-my-pi | 12 | 0.820 | 25 | 45/45 | 0.079 | 6–22 | 6–22 | 0/29 |
| GLM-5.3 Flash (low) · pi | 12 | 0.820 | 25 | 50/50 | 0.080 | 7–23 | 7–23 | 0/29 |
| GLM-5.3 Flash (high) · oh-my-pi | 14 | 0.821 | 29 | 63/63 | 0.071 | 8–23 | 8–23 | 0/29 |
| DeepSeek V4.1 Flash (high) · Codex | 15 | 0.822 | 29 | 69/69 | 0.070 | 8–22 | 8–22 | 0/29 |
| DeepSeek V4.1 Flash (high) · Copilot CLI | 16 | 0.825 | 28 | 64/64 | 0.072 | 11–27 | 11–27 | 0/29 |
| DeepSeek V4.1 Flash (low) · Reasonix | 16 | 0.825 | 25 | 54/54 | 0.081 | 9–23 | 9–24 | 0/29 |
| DeepSeek V4.1 Flash (low) · Cline | 18 | 0.826 | 27 | 64/64 | 0.074 | 10–27 | 10–30 | 0/29 |
| DeepSeek V4.1 Flash (low) · OpenClaw | 18 | 0.826 | 29 | 62/62 | 0.070 | 12–27 | 12–27 | 0/29 |
| DeepSeek V4.1 Flash (high) · Cline | 20 | 0.827 | 29 | 59/59 | 0.069 | 13–24 | 13–24 | 0/29 |
| DeepSeek V4.1 Flash (low) · Qwen Code | 20 | 0.827 | 29 | 66/66 | 0.070 | 12–26 | 12–26 | 0/29 |
| DeepSeek V4.1 Flash (low) · Hermes | 22 | 0.828 | 27 | 60/60 | 0.074 | 13–29 | 14–28 | 0/29 |
| DeepSeek V4.1 Flash (low) · oh-my-pi | 23 | 0.829 | 29 | 65/65 | 0.070 | 11–27 | 11–27 | 0/29 |
| DeepSeek V4.1 Flash (high) · Reasonix | 24 | 0.831 | 27 | 62/62 | 0.075 | 13–28 | 13–28 | 0/29 |
| GLM-5.3 Flash (low) · Grok Build | 25 | 0.834 | 28 | 59/59 | 0.071 | 16–34 | 16–32 | 0/29 |
| Qwen4-35B-A3B (high) · Copilot CLI | 25 | 0.834 | 26 | 52/52 | 0.069 | 18–33 | 18–33 | 0/29 |
| DeepSeek V4.1 Flash (low) · Grok Build | 27 | 0.835 | 31 | 72/72 | 0.066 | 20–34 | 20–34 | 0/29 |
| GLM-5.3 Flash (low) · OpenClaw | 28 | 0.838 | 29 | 57/57 | 0.071 | 21–34 | 21–34 | 0/29 |
| GLM-5.3 Flash (low) · Qwen Code | 28 | 0.838 | 26 | 52/52 | 0.069 | 15–42 | 15–45 | 0/29 |
| DeepSeek V4.1 Flash (low) · OpenHands SDK | 30 | 0.839 | 32 | 71/71 | 0.065 | 25–35 | 23–35 | 0/29 |
| GLM-5.3 Flash (high) · Qwen Code | 31 | 0.840 | 27 | 55/55 | 0.068 | 24–41 | 24–42 | 0/29 |
| GLM-5.3 Flash (low) · Mistral Vibe | 31 | 0.840 | 29 | 60/60 | 0.070 | 23–37 | 23–37 | 0/29 |
| DeepSeek V4.1 Flash (high) · Claude Code | 33 | 0.842 | 32 | 69/69 | 0.064 | 25–44 | 25–45 | 0/29 |
| DeepSeek V4.1 Flash (high) · Qwen Code | 34 | 0.844 | 30 | 61/61 | 0.067 | 29–40 | 29–40 | 0/29 |
| DeepSeek V4.1 Flash (low) · Antigravity | 35 | 0.845 | 29 | 63/63 | 0.063 | 29–44 | 29–44 | 0/29 |
| DeepSeek V4.1 Flash (low) · Codex | 35 | 0.845 | 29 | 70/70 | 0.070 | 25–42 | 25–42 | 0/29 |
| DeepSeek V4.1 Flash (low) · ZCode | 35 | 0.845 | 31 | 73/73 | 0.066 | 23–42 | 23–42 | 0/29 |
| GLM-5.3 Flash (low) · OpenCode | 35 | 0.845 | 28 | 60/60 | 0.074 | 22–46 | 22–46 | 0/29 |
| GLM-5.3 Flash (low) · Claude Code | 39 | 0.847 | 27 | 57/57 | 0.074 | 26–42 | 26–43 | 0/29 |
| DeepSeek V4.1 Flash (low) · Claude Code | 40 | 0.848 | 30 | 72/72 | 0.068 | 33–59 | 33–59 | 0/29 |
| GLM-5.3 Flash (low) · Antigravity | 41 | 0.850 | 29 | 55/55 | 0.072 | 32–47 | 26–47 | 0/29 |
| DeepSeek V4.1 Flash (high) · OpenHands SDK | 42 | 0.852 | 29 | 68/68 | 0.071 | 29–51 | 29–51 | 0/29 |
| GLM-5.3 Flash (low) · fx | 42 | 0.852 | 28 | 57/57 | 0.072 | 31–48 | 31–49 | 0/29 |
| DeepSeek V4.1 Flash (low) · Kimi Code | 44 | 0.853 | 28 | 67/67 | 0.066 | 33–51 | 33–51 | 0/29 |
| DeepSeek V4.1 Flash (low) · Copilot CLI | 45 | 0.857 | 29 | 63/63 | 0.070 | 40–57 | 40–57 | 0/29 |
| GLM-5.3 Flash (high) · Codex | 45 | 0.857 | 22 | 40/40 | 0.095 | 33–56 | 33–56 | 0/29 |
| GLM-5.3 Flash (high) · pi | 45 | 0.857 | 30 | 68/68 | 0.068 | 40–54 | 40–54 | 0/29 |
| GLM-5.3 Flash (high) · ZCode | 48 | 0.858 | 28 | 65/65 | 0.071 | 44–56 | 44–55 | 0/29 |
| DeepSeek V4.1 Flash (high) · Hermes | 49 | 0.859 | 30 | 71/71 | 0.067 | 40–59 | 40–59 | 0/29 |
| GLM-5.3 Flash (low) · Reasonix | 49 | 0.859 | 23 | 43/43 | 0.088 | 37–59 | 37–59 | 0/29 |
| DeepSeek V4.1 Flash (high) · fx | 51 | 0.860 | 29 | 66/66 | 0.069 | 42–65 | 42–65 | 0/29 |
| GLM-5.3 Flash (high) · Antigravity | 52 | 0.861 | 30 | 61/61 | 0.061 | 45–59 | 45–59 | 0/29 |
| Qwen4-35B-A3B (high) · pi | 52 | 0.861 | 25 | 47/47 | 0.076 | 42–61 | 41–61 | 0/29 |
| DeepSeek V4.1 Flash (low) · fx | 54 | 0.862 | 29 | 65/65 | 0.069 | 41–63 | 41–63 | 0/29 |
| DeepSeek V4.1 Flash (high) · Kimi Code | 55 | 0.863 | 31 | 62/62 | 0.066 | 46–59 | 46–59 | 0/29 |
| GLM-5.3 Flash (high) · Grok Build | 56 | 0.865 | 27 | 60/60 | 0.067 | 44–61 | 45–61 | 0/29 |
| Ripple-65B Preview · Mistral Vibe | 56 | 0.865 | 20 | 27/27 | 0.098 | 31–81 | 31–87 | 0/29 |
| Qwen4-35B-A3B (high) · Cline | 58 | 0.866 | 28 | 54/54 | 0.071 | 47–68 | 43–68 | 0/29 |
| DeepSeek V4.1 Flash (high) · OpenClaw | 59 | 0.871 | 32 | 75/75 | 0.064 | 53–70 | 53–70 | 0/29 |
| GLM-5.3 Flash (high) · Kimi Code | 59 | 0.871 | 30 | 69/69 | 0.067 | 44–68 | 46–67 | 0/29 |
| Qwen4-35B-A3B (high) · Hermes | 61 | 0.873 | 30 | 64/64 | 0.067 | 54–70 | 54–70 | 0/29 |
| DeepSeek V4.1 Flash (low) · pi | 62 | 0.874 | 31 | 73/73 | 0.066 | 51–70 | 51–70 | 0/29 |
| GLM-5.3 Flash (high) · Copilot CLI | 63 | 0.876 | 30 | 61/61 | 0.067 | 60–70 | 60–70 | 0/29 |
| GLM-5.3 Flash (high) · OpenHands SDK | 63 | 0.876 | 29 | 62/62 | 0.071 | 50–77 | 50–77 | 0/29 |
| Qwen4-35B-A3B (high) · oh-my-pi | 63 | 0.876 | 31 | 64/64 | 0.066 | 61–71 | 60–71 | 0/29 |
| Qwen4-35B-A3B (high) · ZCode | 66 | 0.877 | 28 | 61/61 | 0.072 | 57–83 | 57–83 | 0/29 |
| DeepSeek V4.1 Flash (high) · oh-my-pi | 67 | 0.878 | 29 | 69/69 | 0.070 | 58–75 | 58–75 | 0/29 |
| GLM-5.3 Flash (high) · OpenCode | 67 | 0.878 | 31 | 65/65 | 0.067 | 56–76 | 56–76 | 0/29 |
| DeepSeek V4.1 Flash (high) · Grok Build | 69 | 0.880 | 29 | 74/74 | 0.069 | 39–83 | 39–83 | 0/29 |
| DeepSeek V4.1 Flash (high) · ZCode | 70 | 0.881 | 29 | 67/67 | 0.071 | 57–79 | 57–79 | 0/29 |
| Ripple-65B Preview · Qwen Code | 70 | 0.881 | 25 | 38/38 | 0.074 | 49–90 | 49–90 | 0/29 |
| GLM-5.3 Flash (high) · Cline | 72 | 0.884 | 28 | 59/59 | 0.072 | 64–83 | 64–83 | 0/29 |
| Qwen4-35B-A3B (high) · Kimi Code | 72 | 0.884 | 28 | 53/53 | 0.072 | 63–81 | 61–81 | 0/29 |
| DeepSeek V4.1 Flash (high) · Antigravity | 74 | 0.885 | 32 | 77/77 | 0.064 | 49–82 | 49–82 | 0/29 |
| DeepSeek V4.1 Flash (high) · OpenCode | 74 | 0.885 | 31 | 75/75 | 0.066 | 68–84 | 68–84 | 0/29 |
| Qwen4-35B-A3B (high) · OpenClaw | 74 | 0.885 | 29 | 61/62 | 0.069 | 54–88 | 54–88 | 0/29 |
| Qwen4-35B-A3B (high) · OpenCode | 77 | 0.886 | 26 | 53/53 | 0.069 | 61–83 | 61–83 | 0/29 |
| Qwen4-35B-A3B (high) · fx | 78 | 0.887 | 30 | 56/56 | 0.068 | 67–85 | 64–85 | 0/29 |
| DeepSeek V4.1 Flash (high) · pi | 79 | 0.889 | 28 | 68/68 | 0.071 | 61–87 | 61–87 | 0/29 |
| DeepSeek V4.1 Flash (low) · OpenCode | 79 | 0.889 | 29 | 76/76 | 0.070 | 44–85 | 44–85 | 0/29 |
| Qwen4-35B-A3B (high) · Reasonix | 81 | 0.890 | 30 | 63/63 | 0.067 | 66–86 | 66–86 | 0/29 |
| GLM-5.3 Flash (high) · Claude Code | 82 | 0.892 | 29 | 61/61 | 0.069 | 66–90 | 66–89 | 0/29 |
| GLM-5.3 Flash (high) · Mistral Vibe | 82 | 0.892 | 29 | 62/62 | 0.070 | 71–88 | 71–88 | 0/29 |
| Qwen4-35B-A3B (high) · Antigravity | 82 | 0.892 | 29 | 58/58 | 0.069 | 69–90 | 69–90 | 0/29 |
| GLM-5.3 Flash (high) · Reasonix | 85 | 0.893 | 28 | 65/65 | 0.072 | 73–90 | 68–90 | 0/29 |
| Qwen4-35B-A3B (high) · Codex | 86 | 0.894 | 28 | 51/51 | 0.071 | 72–91 | 72–91 | 0/29 |
| Qwen4-35B-A3B (high) · mini-SWE-agent | 87 | 0.895 | 28 | 61/61 | 0.072 | 69–92 | 70–92 | 0/29 |
| Qwen4-35B-A3B (high) · OpenHands SDK | 87 | 0.895 | 29 | 59/59 | 0.071 | 35–92 | 35–92 | 0/29 |
| Qwen4-35B-A3B (high) · Claude Code | 89 | 0.898 | 30 | 68/68 | 0.061 | 81–93 | 81–93 | 0/29 |
| GLM-5.3 Flash (high) · fx | 90 | 0.899 | 31 | 66/66 | 0.066 | 79–93 | 81–93 | 0/29 |
| GLM-5.3 Flash (low) · DeepSeek Harness | 91 | 0.900 | 28 | 65/65 | 0.071 | 76–93 | 76–93 | 0/29 |
| GLM-5.3 Flash (high) · OpenClaw | 92 | 0.902 | 26 | 58/58 | 0.070 | 83–94 | 83–94 | 0/29 |
| DeepSeek V4.1 Flash (high) · DeepSeek Harness | 93 | 0.903 | 30 | 73/73 | 0.061 | 86–93 | 86–93 | 0/29 |
| Qwen4-35B-A3B (high) · Grok Build | 94 | 0.918 | 32 | 71/71 | 0.064 | 94–97 | 94–97 | 0/29 |
| GLM-5.3 Flash (low) · mini-SWE-agent | 95 | 0.920 | 30 | 61/61 | 0.068 | 94–98 | 94–98 | 0/29 |
| DeepSeek V4.1 Flash (high) · mini-SWE-agent | 96 | 0.925 | 29 | 69/69 | 0.069 | 94–99 | 94–99 | 0/29 |
| GLM-5.3 Flash (high) · DeepSeek Harness | 97 | 0.928 | 28 | 61/61 | 0.070 | 94–99 | 94–99 | 0/29 |
| Ripple-65B Preview · fx | 98 | 0.934 | 24 | 42/42 | 0.077 | 96–100 | 96–100 | 0/29 |
| GLM-5.3 Flash (high) · Hermes | 99 | 0.941 | 29 | 66/66 | 0.069 | 95–102 | 95–102 | 0/29 |
| DeepSeek V4.1 Flash (low) · DeepSeek Harness | 100 | 0.945 | 31 | 82/82 | 0.066 | 90–101 | 90–101 | 0/29 |
| DeepSeek V4.1 Flash (low) · mini-SWE-agent | 101 | 0.954 | 28 | 62/62 | 0.073 | 99–103 | 99–102 | 0/29 |
| Ripple-65B Preview · OpenClaw | 102 | 0.958 | 19 | 34/34 | 0.107 | 98–105 | 98–105 | 0/29 |
| Inkling 2 Mini (max) · Antigravity | 103 | 0.969 | 23 | 45/45 | 0.086 | 101–108 | 101–108 | 0/29 |
| Ripple-65B Preview · Kimi Code | 103 | 0.969 | 25 | 47/47 | 0.081 | 101–109 | 101–109 | 0/29 |
| Qwen4-35B-A3B (high) · DeepSeek Harness | 105 | 0.973 | 31 | 68/68 | 0.066 | 101–112 | 101–112 | 0/29 |
| Ripple-65B Preview · Grok Build | 106 | 0.974 | 27 | 51/51 | 0.066 | 102–109 | 103–109 | 0/29 |
| Ripple-65B Preview · oh-my-pi | 107 | 0.978 | 28 | 45/45 | 0.072 | 103–116 | 103–116 | 0/29 |
| Ripple-65B Preview · Hermes | 108 | 0.980 | 29 | 49/49 | 0.069 | 101–113 | 102–114 | 0/29 |
| Ripple-65B Preview · OpenCode | 109 | 0.984 | 26 | 52/52 | 0.076 | 105–115 | 105–115 | 0/29 |
| Ripple-65B Preview · OpenHands SDK | 110 | 0.986 | 22 | 28/28 | 0.094 | 103–120 | 103–120 | 0/29 |
| Inkling 2 Mini (max) · Claude Code | 111 | 0.987 | 20 | 32/32 | 0.096 | 100–116 | 100–116 | 0/29 |
| Ripple-65B Preview · Reasonix | 112 | 0.993 | 19 | 29/29 | 0.095 | 106–122 | 106–125 | 0/29 |
| Ripple-65B Preview · Cline | 113 | 0.994 | 26 | 44/44 | 0.079 | 108–119 | 108–119 | 0/29 |
| Ripple-65B Preview · pi | 113 | 0.994 | 26 | 45/45 | 0.071 | 108–119 | 108–119 | 0/29 |
| Inkling 2 Mini (max) · OpenHands SDK | 115 | 0.998 | 20 | 30/30 | 0.093 | 106–120 | 106–120 | 0/29 |
| Inkling 2 Mini (max) · ZCode | 116 | 1.001 | 20 | 36/36 | 0.091 | 109–123 | 109–123 | 0/29 |
| Inkling 2 Mini (max) · OpenCode | 117 | 1.002 | 24 | 46/46 | 0.076 | 111–120 | 111–121 | 0/29 |
| GLM-5.3 Flash (high) · mini-SWE-agent | 118 | 1.003 | 30 | 65/65 | 0.068 | 112–124 | 112–123 | 0/29 |
| Ripple-65B Preview · Antigravity | 119 | 1.006 | 26 | 50/50 | 0.071 | 108–124 | 108–124 | 0/29 |
| Inkling 2 Mini (max) · Codex | 120 | 1.010 | 21 | 39/39 | 0.087 | 111–125 | 111–125 | 0/29 |
| Inkling 2 Mini (max) · pi | 120 | 1.010 | 22 | 37/37 | 0.093 | 114–126 | 110–126 | 0/29 |
| Inkling 2 Mini (max) · Copilot CLI | 122 | 1.012 | 24 | 45/45 | 0.080 | 116–125 | 118–125 | 0/29 |
| Ripple-65B Preview · DeepSeek Harness | 123 | 1.017 | 24 | 45/45 | 0.081 | 118–127 | 118–126 | 0/29 |
| Inkling 2 Mini (max) · oh-my-pi | 124 | 1.018 | 23 | 40/40 | 0.087 | 113–126 | 113–126 | 0/29 |
| Ripple-65B Preview · Claude Code | 125 | 1.020 | 23 | 42/42 | 0.078 | 115–130 | 115–131 | 0/29 |
| Ripple-65B Preview · Copilot CLI | 126 | 1.026 | 27 | 51/51 | 0.069 | 120–128 | 120–128 | 0/29 |
| Inkling 2 Mini (max) · OpenClaw | 127 | 1.028 | 24 | 46/46 | 0.087 | 120–129 | 122–129 | 0/29 |
| Inkling 2 Mini (max) · Kimi Code | 128 | 1.043 | 23 | 44/44 | 0.086 | 126–130 | 126–132 | 0/29 |
| Inkling 2 Mini (max) · DeepSeek Harness | 129 | 1.048 | 25 | 49/49 | 0.075 | 124–132 | 125–132 | 0/29 |
| Inkling 2 Mini (max) · Reasonix | 129 | 1.048 | 16 | 26/26 | 0.120 | 126–133 | 126–133 | 0/29 |
| Inkling 2 Mini (max) · Grok Build | 131 | 1.056 | 21 | 42/42 | 0.094 | 126–134 | 126–133 | 0/29 |
| Inkling 2 Mini (max) · Cline | 132 | 1.057 | 25 | 45/45 | 0.082 | 129–133 | 129–134 | 0/29 |
| Ripple-65B Preview · Codex | 133 | 1.067 | 26 | 51/51 | 0.081 | 130–135 | 130–135 | 0/29 |
| Inkling 2 Mini (max) · Hermes | 134 | 1.080 | 24 | 42/42 | 0.082 | 132–135 | 132–135 | 0/29 |
| Inkling 2 Mini (max) · mini-SWE-agent | 135 | 1.081 | 24 | 46/46 | 0.084 | 133–135 | 130–135 | 0/29 |
| Ripple-65B Preview · mini-SWE-agent | 136 | 1.117 | 20 | 40/40 | 0.092 | 136–136 | 136–136 | 0/29 |
| Inkling 2 Mini (max) · fx | — | 0.840 | 1 | 1/1 | 1.000 | — | — | 29/29 |
| Inkling 2 Mini (max) · Mistral Vibe | — | — | 0 | 0/0 | — | — | — | 29/29 |
| Inkling 2 Mini (max) · Qwen Code | — | 1.062 | 12 | 16/16 | 0.163 | — | — | 29/29 |
| Ripple-65B Preview · ZCode | — | 1.035 | 1 | 1/43 | 1.000 | — | — | 29/29 |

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
