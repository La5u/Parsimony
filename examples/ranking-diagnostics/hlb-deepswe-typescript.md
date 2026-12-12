# Same-task net ratio diagnostics

Panel: `hlb-deepswe-v1.1-typescript-140-pooled-80-20` · `same-task-net-diagnostics-v2`

Ratios compare net units against the human fix on the same solved tasks. Ranking requires at least 15 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GLM-5.3 Flash (high) · Codex | 1 | 0.729 | 22 | 35/36 | 0.073 | 1–1 | 1–2 | 0/26 |
| GLM-5.3 Flash (low) · Mistral Vibe | 2 | 0.764 | 21 | 44/47 | 0.079 | 2–7 | 1–9 | 0/26 |
| GLM-5.3 Flash (low) · Cline | 3 | 0.773 | 22 | 45/47 | 0.079 | 2–8 | 2–7 | 0/26 |
| Qwen4-35B-A3B (high) · Codex | 4 | 0.777 | 20 | 39/43 | 0.080 | 2–8 | 2–12 | 0/26 |
| GLM-5.3 Flash (low) · Grok Build | 5 | 0.779 | 25 | 58/61 | 0.066 | 3–7 | 3–7 | 0/26 |
| GLM-5.3 Flash (low) · Qwen Code | 5 | 0.779 | 25 | 44/47 | 0.065 | 3–9 | 3–9 | 0/26 |
| DeepSeek V4.1 Flash (low) · Reasonix | 7 | 0.781 | 22 | 52/57 | 0.079 | 2–10 | 2–14 | 0/26 |
| GLM-5.3 Flash (low) · Kimi Code | 8 | 0.790 | 23 | 46/47 | 0.074 | 2–19 | 3–22 | 0/26 |
| GLM-5.3 Flash (low) · Reasonix | 9 | 0.794 | 25 | 46/48 | 0.067 | 6–17 | 7–18 | 0/26 |
| GLM-5.3 Flash (low) · OpenHands SDK | 10 | 0.799 | 19 | 37/39 | 0.087 | 2–21 | 3–20 | 0/26 |
| Qwen4-35B-A3B (high) · Mistral Vibe | 10 | 0.799 | 23 | 50/56 | 0.076 | 3–21 | 3–38 | 0/26 |
| DeepSeek V4.1 Flash (low) · fx | 12 | 0.803 | 26 | 53/57 | 0.066 | 9–19 | 9–25 | 0/26 |
| GLM-5.3 Flash (low) · oh-my-pi | 13 | 0.806 | 26 | 48/51 | 0.066 | 9–21 | 9–21 | 0/26 |
| GLM-5.3 Flash (low) · fx | 14 | 0.807 | 26 | 53/57 | 0.063 | 12–21 | 11–21 | 0/26 |
| DeepSeek V4.1 Flash (low) · Kimi Code | 15 | 0.809 | 29 | 57/61 | 0.059 | 11–22 | 11–22 | 0/26 |
| GLM-5.3 Flash (low) · Claude Code | 15 | 0.809 | 24 | 52/55 | 0.072 | 9–32 | 9–22 | 0/26 |
| GLM-5.3 Flash (high) · Claude Code | 17 | 0.810 | 22 | 46/49 | 0.077 | 9–26 | 9–30 | 0/26 |
| GLM-5.3 Flash (low) · Hermes | 18 | 0.812 | 23 | 49/53 | 0.073 | 9–32 | 9–31 | 0/26 |
| Qwen4-35B-A3B (high) · mini-SWE-agent | 18 | 0.812 | 26 | 51/55 | 0.067 | 8–28 | 8–28 | 0/26 |
| DeepSeek V4.1 Flash (high) · Qwen Code | 20 | 0.813 | 26 | 56/60 | 0.069 | 6–26 | 10–25 | 0/26 |
| GLM-5.3 Flash (low) · Antigravity | 20 | 0.813 | 25 | 47/51 | 0.067 | 10–33 | 8–35 | 0/26 |
| DeepSeek V4.1 Flash (low) · Hermes | 22 | 0.814 | 20 | 45/48 | 0.091 | 10–29 | 10–31 | 0/26 |
| DeepSeek V4.1 Flash (low) · Cline | 23 | 0.816 | 23 | 51/55 | 0.076 | 7–29 | 7–29 | 0/26 |
| Qwen4-35B-A3B (high) · Cline | 24 | 0.819 | 21 | 44/48 | 0.081 | 14–31 | 14–30 | 0/26 |
| DeepSeek V4.1 Flash (low) · Claude Code | 25 | 0.823 | 25 | 56/60 | 0.070 | 11–33 | 15–33 | 0/26 |
| GLM-5.3 Flash (low) · pi | 25 | 0.823 | 23 | 45/50 | 0.073 | 14–35 | 14–43 | 0/26 |
| DeepSeek V4.1 Flash (low) · OpenHands SDK | 27 | 0.825 | 28 | 52/56 | 0.063 | 16–33 | 16–44 | 0/26 |
| GLM-5.3 Flash (low) · OpenCode | 27 | 0.825 | 28 | 54/57 | 0.061 | 17–34 | 17–34 | 0/26 |
| GLM-5.3 Flash (high) · Cline | 29 | 0.829 | 24 | 48/51 | 0.070 | 16–48 | 10–48 | 0/26 |
| DeepSeek V4.1 Flash (low) · Copilot CLI | 30 | 0.831 | 23 | 48/51 | 0.076 | 12–41 | 23–42 | 0/26 |
| GLM-5.3 Flash (low) · Copilot CLI | 30 | 0.831 | 19 | 40/42 | 0.089 | 12–47 | 18–42 | 0/26 |
| DeepSeek V4.1 Flash (high) · Reasonix | 32 | 0.834 | 24 | 48/51 | 0.076 | 28–40 | 27–47 | 0/26 |
| DeepSeek V4.1 Flash (low) · Mistral Vibe | 33 | 0.835 | 25 | 54/57 | 0.068 | 16–43 | 26–40 | 0/26 |
| GLM-5.3 Flash (high) · ZCode | 33 | 0.835 | 23 | 52/56 | 0.074 | 22–44 | 19–40 | 0/26 |
| GLM-5.3 Flash (low) · ZCode | 35 | 0.836 | 26 | 44/48 | 0.065 | 24–46 | 24–50 | 0/26 |
| DeepSeek V4.1 Flash (low) · Qwen Code | 36 | 0.838 | 23 | 51/53 | 0.076 | 17–43 | 23–42 | 0/26 |
| DeepSeek V4.1 Flash (high) · Grok Build | 37 | 0.839 | 26 | 60/65 | 0.066 | 24–43 | 21–43 | 0/26 |
| DeepSeek V4.1 Flash (high) · Cline | 38 | 0.840 | 25 | 58/63 | 0.071 | 18–45 | 31–44 | 0/26 |
| Qwen4-35B-A3B (high) · OpenClaw | 39 | 0.842 | 24 | 53/58 | 0.074 | 22–47 | 22–57 | 0/26 |
| DeepSeek V4.1 Flash (low) · oh-my-pi | 40 | 0.843 | 23 | 49/54 | 0.080 | 27–50 | 27–70 | 0/26 |
| DeepSeek V4.1 Flash (low) · OpenClaw | 41 | 0.844 | 27 | 52/55 | 0.065 | 24–49 | 24–52 | 0/26 |
| DeepSeek V4.1 Flash (high) · oh-my-pi | 42 | 0.848 | 23 | 47/49 | 0.076 | 24–49 | 19–51 | 0/26 |
| GLM-5.3 Flash (low) · OpenClaw | 43 | 0.849 | 24 | 50/52 | 0.069 | 31–52 | 36–49 | 0/26 |
| DeepSeek V4.1 Flash (high) · Mistral Vibe | 44 | 0.850 | 24 | 55/58 | 0.072 | 26–51 | 25–51 | 0/26 |
| DeepSeek V4.1 Flash (low) · Codex | 45 | 0.851 | 29 | 58/63 | 0.059 | 33–53 | 31–55 | 0/26 |
| DeepSeek V4.1 Flash (high) · Claude Code | 46 | 0.852 | 24 | 52/58 | 0.073 | 33–56 | 33–85 | 0/26 |
| DeepSeek V4.1 Flash (high) · OpenHands SDK | 46 | 0.852 | 28 | 64/68 | 0.062 | 32–52 | 32–57 | 0/26 |
| DeepSeek V4.1 Flash (high) · OpenClaw | 48 | 0.854 | 26 | 52/54 | 0.065 | 36–55 | 39–52 | 0/26 |
| GLM-5.3 Flash (high) · Antigravity | 49 | 0.857 | 23 | 52/56 | 0.074 | 37–63 | 37–66 | 0/26 |
| DeepSeek V4.1 Flash (high) · ZCode | 50 | 0.860 | 27 | 61/64 | 0.064 | 42–56 | 38–58 | 0/26 |
| GLM-5.3 Flash (high) · Kimi Code | 50 | 0.860 | 24 | 53/56 | 0.072 | 28–69 | 28–85 | 0/26 |
| GLM-5.3 Flash (high) · Mistral Vibe | 50 | 0.860 | 24 | 58/61 | 0.073 | 39–66 | 39–61 | 0/26 |
| Qwen4-35B-A3B (high) · Hermes | 53 | 0.866 | 23 | 47/51 | 0.077 | 39–66 | 39–83 | 0/26 |
| Inkling 2 Mini (max) · oh-my-pi | 54 | 0.867 | 18 | 39/42 | 0.101 | 38–68 | 25–68 | 0/26 |
| Qwen4-35B-A3B (high) · OpenHands SDK | 55 | 0.868 | 25 | 55/58 | 0.069 | 41–71 | 41–83 | 0/26 |
| GLM-5.3 Flash (high) · Copilot CLI | 56 | 0.869 | 25 | 54/59 | 0.067 | 37–70 | 38–63 | 0/26 |
| DeepSeek V4.1 Flash (high) · Copilot CLI | 57 | 0.870 | 25 | 58/63 | 0.069 | 40–66 | 49–69 | 0/26 |
| Qwen4-35B-A3B (high) · oh-my-pi | 58 | 0.873 | 26 | 50/53 | 0.068 | 42–71 | 41–71 | 0/26 |
| GLM-5.3 Flash (high) · Grok Build | 59 | 0.876 | 24 | 59/63 | 0.068 | 47–76 | 47–88 | 0/26 |
| Qwen4-35B-A3B (high) · Antigravity | 60 | 0.878 | 22 | 42/47 | 0.078 | 49–83 | 49–96 | 0/26 |
| GLM-5.3 Flash (high) · OpenCode | 61 | 0.879 | 26 | 52/57 | 0.066 | 49–73 | 44–73 | 0/26 |
| GLM-5.3 Flash (high) · pi | 62 | 0.881 | 20 | 48/50 | 0.081 | 49–90 | 53–75 | 0/26 |
| GLM-5.3 Flash (high) · Qwen Code | 62 | 0.881 | 23 | 50/53 | 0.075 | 52–85 | 52–87 | 0/26 |
| GLM-5.3 Flash (high) · Reasonix | 62 | 0.881 | 19 | 43/47 | 0.091 | 51–96 | 51–106 | 0/26 |
| Qwen4-35B-A3B (high) · Kimi Code | 62 | 0.881 | 21 | 46/52 | 0.083 | 52–81 | 52–81 | 0/26 |
| DeepSeek V4.1 Flash (low) · DeepSeek Harness | 66 | 0.882 | 27 | 60/64 | 0.064 | 56–83 | 56–77 | 0/26 |
| GLM-5.3 Flash (low) · mini-SWE-agent | 66 | 0.882 | 22 | 43/47 | 0.080 | 54–85 | 55–77 | 0/26 |
| DeepSeek V4.1 Flash (high) · DeepSeek Harness | 68 | 0.884 | 27 | 64/68 | 0.063 | 62–77 | 62–77 | 0/26 |
| DeepSeek V4.1 Flash (high) · Kimi Code | 69 | 0.885 | 29 | 59/61 | 0.059 | 48–77 | 36–81 | 0/26 |
| DeepSeek V4.1 Flash (low) · OpenCode | 69 | 0.885 | 24 | 61/65 | 0.075 | 48–79 | 55–78 | 0/26 |
| GLM-5.3 Flash (high) · OpenHands SDK | 71 | 0.887 | 26 | 50/54 | 0.064 | 46–83 | 46–83 | 0/26 |
| DeepSeek V4.1 Flash (high) · Antigravity | 72 | 0.888 | 25 | 55/59 | 0.069 | 60–80 | 60–80 | 0/26 |
| Inkling 2 Mini (max) · Antigravity | 73 | 0.891 | 16 | 32/36 | 0.115 | 47–96 | 48–96 | 0/26 |
| Qwen4-35B-A3B (high) · Claude Code | 74 | 0.894 | 24 | 56/61 | 0.074 | 50–87 | 50–102 | 0/26 |
| DeepSeek V4.1 Flash (low) · ZCode | 75 | 0.895 | 25 | 54/59 | 0.067 | 63–85 | 63–84 | 0/26 |
| Inkling 2 Mini (max) · Copilot CLI | 75 | 0.895 | 15 | 31/36 | 0.107 | 56–90 | 62–90 | 14/26 |
| Inkling 2 Mini (max) · Hermes | 75 | 0.895 | 20 | 37/42 | 0.087 | 56–90 | 56–90 | 0/26 |
| DeepSeek V4.1 Flash (high) · fx | 78 | 0.896 | 25 | 53/57 | 0.069 | 54–93 | 62–86 | 0/26 |
| GLM-5.3 Flash (low) · DeepSeek Harness | 78 | 0.896 | 23 | 52/56 | 0.074 | 62–92 | 62–92 | 0/26 |
| Qwen4-35B-A3B (high) · OpenCode | 78 | 0.896 | 24 | 49/53 | 0.063 | 58–87 | 61–85 | 0/26 |
| DeepSeek V4.1 Flash (low) · Antigravity | 81 | 0.897 | 24 | 54/59 | 0.071 | 59–89 | 57–89 | 0/26 |
| Ripple-65B Preview · oh-my-pi | 82 | 0.898 | 16 | 26/27 | 0.116 | 60–95 | 64–94 | 1/26 |
| Inkling 2 Mini (max) · Cline | 83 | 0.899 | 20 | 35/40 | 0.086 | 61–93 | 65–92 | 0/26 |
| GLM-5.3 Flash (high) · Hermes | 84 | 0.902 | 29 | 57/60 | 0.058 | 62–92 | 57–92 | 0/26 |
| Ripple-65B Preview · fx | 84 | 0.902 | 21 | 33/37 | 0.082 | 62–97 | 60–97 | 0/26 |
| Inkling 2 Mini (max) · Grok Build | 86 | 0.903 | 17 | 34/36 | 0.103 | 61–98 | 58–98 | 0/26 |
| DeepSeek V4.1 Flash (high) · Hermes | 87 | 0.905 | 23 | 54/58 | 0.075 | 62–97 | 67–95 | 0/26 |
| DeepSeek V4.1 Flash (high) · OpenCode | 87 | 0.905 | 27 | 63/66 | 0.064 | 66–95 | 62–95 | 0/26 |
| Qwen4-35B-A3B (high) · Reasonix | 89 | 0.907 | 22 | 39/43 | 0.082 | 74–98 | 74–98 | 0/26 |
| GLM-5.3 Flash (high) · oh-my-pi | 90 | 0.908 | 23 | 49/54 | 0.071 | 66–104 | 66–93 | 0/26 |
| Ripple-65B Preview · Cline | 90 | 0.908 | 19 | 30/35 | 0.097 | 69–101 | 69–99 | 0/26 |
| Inkling 2 Mini (max) · Kimi Code | 92 | 0.909 | 20 | 35/40 | 0.082 | 73–99 | 73–109 | 0/26 |
| Qwen4-35B-A3B (high) · Qwen Code | 92 | 0.909 | 27 | 56/61 | 0.065 | 65–98 | 65–98 | 0/26 |
| DeepSeek V4.1 Flash (high) · Codex | 94 | 0.916 | 28 | 60/63 | 0.061 | 74–102 | 51–102 | 0/26 |
| Ripple-65B Preview · Qwen Code | 95 | 0.920 | 15 | 23/25 | 0.122 | 79–106 | 82–108 | 15/26 |
| DeepSeek V4.1 Flash (high) · pi | 96 | 0.921 | 27 | 63/69 | 0.065 | 80–103 | 54–103 | 0/26 |
| DeepSeek V4.1 Flash (low) · pi | 97 | 0.922 | 26 | 56/61 | 0.067 | 81–103 | 72–103 | 0/26 |
| GLM-5.3 Flash (high) · DeepSeek Harness | 98 | 0.923 | 23 | 58/61 | 0.072 | 79–112 | 91–105 | 0/26 |
| Qwen4-35B-A3B (high) · pi | 99 | 0.925 | 21 | 47/52 | 0.082 | 80–106 | 80–103 | 0/26 |
| GLM-5.3 Flash (high) · fx | 100 | 0.926 | 25 | 50/56 | 0.066 | 79–110 | 79–104 | 0/26 |
| Inkling 2 Mini (max) · ZCode | 101 | 0.930 | 21 | 32/35 | 0.080 | 83–108 | 69–108 | 0/26 |
| Ripple-65B Preview · Mistral Vibe | 102 | 0.931 | 16 | 23/25 | 0.094 | 79–114 | 79–114 | 0/26 |
| DeepSeek V4.1 Flash (low) · Grok Build | 103 | 0.932 | 26 | 56/59 | 0.067 | 89–107 | 90–107 | 0/26 |
| Qwen4-35B-A3B (high) · Grok Build | 104 | 0.933 | 25 | 52/57 | 0.068 | 88–111 | 88–115 | 0/26 |
| GLM-5.3 Flash (high) · OpenClaw | 105 | 0.938 | 24 | 54/58 | 0.069 | 98–116 | 98–110 | 0/26 |
| DeepSeek V4.1 Flash (high) · mini-SWE-agent | 106 | 0.939 | 25 | 57/63 | 0.067 | 99–110 | 95–110 | 0/26 |
| Qwen4-35B-A3B (high) · Copilot CLI | 107 | 0.942 | 26 | 43/46 | 0.065 | 93–112 | 62–112 | 0/26 |
| Qwen4-35B-A3B (high) · fx | 108 | 0.944 | 23 | 42/46 | 0.080 | 96–112 | 97–112 | 0/26 |
| DeepSeek V4.1 Flash (low) · mini-SWE-agent | 109 | 0.945 | 28 | 60/65 | 0.062 | 101–111 | 101–111 | 0/26 |
| Inkling 2 Mini (max) · mini-SWE-agent | 110 | 0.950 | 18 | 36/41 | 0.100 | 95–113 | 83–113 | 0/26 |
| Inkling 2 Mini (max) · OpenCode | 111 | 0.954 | 19 | 40/45 | 0.095 | 100–115 | 97–114 | 0/26 |
| Ripple-65B Preview · Antigravity | 112 | 0.959 | 26 | 42/45 | 0.066 | 108–117 | 108–113 | 0/26 |
| Inkling 2 Mini (max) · OpenClaw | 113 | 0.962 | 18 | 39/42 | 0.094 | 105–117 | 97–115 | 0/26 |
| Qwen4-35B-A3B (high) · ZCode | 113 | 0.962 | 25 | 50/55 | 0.062 | 100–116 | 100–115 | 0/26 |
| Inkling 2 Mini (max) · pi | 115 | 0.977 | 20 | 39/43 | 0.087 | 108–119 | 108–117 | 0/26 |
| GLM-5.3 Flash (high) · mini-SWE-agent | 116 | 0.981 | 27 | 56/59 | 0.062 | 112–122 | 113–119 | 0/26 |
| Inkling 2 Mini (max) · Codex | 117 | 0.982 | 19 | 36/40 | 0.096 | 111–119 | 112–119 | 0/26 |
| Ripple-65B Preview · Kimi Code | 117 | 0.982 | 23 | 47/52 | 0.079 | 110–120 | 110–120 | 0/26 |
| Ripple-65B Preview · Grok Build | 119 | 0.984 | 19 | 37/40 | 0.094 | 111–121 | 107–120 | 0/26 |
| Inkling 2 Mini (max) · Claude Code | 120 | 0.998 | 21 | 31/35 | 0.084 | 114–122 | 111–122 | 0/26 |
| Inkling 2 Mini (max) · DeepSeek Harness | 121 | 1.004 | 21 | 39/44 | 0.083 | 115–123 | 115–123 | 0/26 |
| Ripple-65B Preview · Claude Code | 122 | 1.012 | 18 | 29/33 | 0.097 | 116–125 | 116–126 | 0/26 |
| Ripple-65B Preview · OpenHands SDK | 123 | 1.028 | 17 | 21/23 | 0.092 | 120–125 | 119–124 | 0/26 |
| Ripple-65B Preview · pi | 124 | 1.033 | 22 | 39/44 | 0.082 | 121–126 | 121–126 | 0/26 |
| Qwen4-35B-A3B (high) · DeepSeek Harness | 125 | 1.046 | 23 | 54/58 | 0.075 | 121–126 | 121–126 | 0/26 |
| Ripple-65B Preview · Reasonix | 126 | 1.053 | 17 | 30/33 | 0.109 | 123–127 | 123–127 | 0/26 |
| Ripple-65B Preview · Hermes | 127 | 1.088 | 24 | 43/47 | 0.073 | 125–130 | 125–128 | 0/26 |
| Ripple-65B Preview · Copilot CLI | 128 | 1.096 | 24 | 46/49 | 0.074 | 124–130 | 124–130 | 0/26 |
| Ripple-65B Preview · OpenCode | 129 | 1.103 | 23 | 40/45 | 0.080 | 125–129 | 125–129 | 0/26 |
| Ripple-65B Preview · Codex | 130 | 1.106 | 23 | 41/46 | 0.079 | 126–130 | 125–130 | 0/26 |
| GLM-5.3 Flash (low) · Codex | — | 0.623 | 13 | 21/25 | 0.139 | — | — | 26/26 |
| Inkling 2 Mini (max) · fx | — | 1.016 | 7 | 8/8 | 0.238 | — | — | 26/26 |
| Inkling 2 Mini (max) · Mistral Vibe | — | — | 0 | 0/0 | — | — | — | 26/26 |
| Inkling 2 Mini (max) · OpenHands SDK | — | 0.993 | 12 | 20/22 | 0.150 | — | — | 26/26 |
| Inkling 2 Mini (max) · Qwen Code | — | 0.774 | 9 | 14/14 | 0.195 | — | — | 26/26 |
| Inkling 2 Mini (max) · Reasonix | — | 1.157 | 12 | 16/16 | 0.158 | — | — | 26/26 |
| Ripple-65B Preview · DeepSeek Harness | — | 0.869 | 14 | 31/34 | 0.122 | — | — | 26/26 |
| Ripple-65B Preview · mini-SWE-agent | — | 0.967 | 14 | 23/28 | 0.117 | — | — | 26/26 |
| Ripple-65B Preview · OpenClaw | — | 0.788 | 10 | 13/15 | 0.166 | — | — | 26/26 |
| Ripple-65B Preview · ZCode | — | — | 0 | 0/50 | — | — | — | 26/26 |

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
