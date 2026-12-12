# Same-task net ratio diagnostics

Panel: `hlb-deepswe-v1.1-python-140-pooled-80-20` · `same-task-net-diagnostics-v2`

Ratios compare net units against the human fix on the same solved tasks. Ranking requires at least 15 comparison tasks and a positive denominator.

## Coverage and influence

| Configuration | Rank | Ratio | Shared tasks | Measured / published successes | Largest task share | Task-drop rank range | Repo-drop rank range | Unranked repo drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GLM-5.3 Flash (low) · Codex | 1 | 0.723 | 19 | 29/30 | 0.066 | 1–1 | 1–1 | 0/26 |
| GLM-5.3 Flash (low) · Grok Build | 2 | 0.767 | 29 | 52/52 | 0.046 | 2–7 | 2–7 | 0/26 |
| GLM-5.3 Flash (low) · Reasonix | 2 | 0.767 | 25 | 42/42 | 0.053 | 2–10 | 2–10 | 0/26 |
| GLM-5.3 Flash (low) · Mistral Vibe | 4 | 0.768 | 25 | 48/50 | 0.053 | 2–8 | 2–7 | 0/26 |
| DeepSeek V4.1 Flash (low) · Mistral Vibe | 5 | 0.773 | 27 | 59/60 | 0.049 | 2–9 | 2–11 | 0/26 |
| GLM-5.3 Flash (low) · fx | 5 | 0.773 | 25 | 51/51 | 0.053 | 2–14 | 2–14 | 0/26 |
| GLM-5.3 Flash (low) · pi | 7 | 0.775 | 29 | 55/56 | 0.046 | 4–9 | 4–9 | 0/26 |
| GLM-5.3 Flash (high) · Codex | 8 | 0.777 | 18 | 30/32 | 0.078 | 2–11 | 2–11 | 0/26 |
| GLM-5.3 Flash (low) · Qwen Code | 9 | 0.784 | 26 | 45/45 | 0.052 | 5–13 | 4–17 | 0/26 |
| GLM-5.3 Flash (low) · ZCode | 10 | 0.785 | 26 | 54/55 | 0.053 | 6–13 | 7–13 | 0/26 |
| GLM-5.3 Flash (low) · Copilot CLI | 11 | 0.789 | 27 | 50/51 | 0.050 | 8–15 | 8–17 | 0/26 |
| GLM-5.3 Flash (low) · Hermes | 12 | 0.791 | 24 | 48/50 | 0.055 | 6–15 | 6–15 | 0/26 |
| GLM-5.3 Flash (low) · oh-my-pi | 12 | 0.791 | 23 | 42/43 | 0.060 | 3–16 | 3–15 | 0/26 |
| DeepSeek V4.1 Flash (low) · Qwen Code | 14 | 0.792 | 28 | 59/61 | 0.047 | 10–17 | 10–16 | 0/26 |
| Qwen4-35B-A3B (high) · mini-SWE-agent | 15 | 0.795 | 24 | 43/45 | 0.055 | 10–18 | 10–18 | 0/26 |
| GLM-5.3 Flash (low) · Kimi Code | 16 | 0.802 | 27 | 52/54 | 0.049 | 11–18 | 10–26 | 0/26 |
| GLM-5.3 Flash (low) · OpenHands SDK | 17 | 0.811 | 24 | 49/50 | 0.057 | 13–26 | 13–28 | 0/26 |
| Qwen4-35B-A3B (high) · Copilot CLI | 17 | 0.811 | 23 | 41/43 | 0.055 | 15–25 | 12–24 | 0/26 |
| Qwen4-35B-A3B (high) · Mistral Vibe | 19 | 0.813 | 23 | 45/47 | 0.058 | 15–27 | 13–27 | 0/26 |
| DeepSeek V4.1 Flash (low) · Cline | 20 | 0.814 | 26 | 55/57 | 0.052 | 16–28 | 17–28 | 0/26 |
| Qwen4-35B-A3B (high) · Cline | 21 | 0.817 | 25 | 45/48 | 0.053 | 17–26 | 17–26 | 0/26 |
| GLM-5.3 Flash (low) · Claude Code | 22 | 0.818 | 25 | 55/55 | 0.054 | 17–33 | 17–34 | 0/26 |
| GLM-5.3 Flash (low) · OpenClaw | 23 | 0.821 | 25 | 51/52 | 0.055 | 16–30 | 16–31 | 0/26 |
| GLM-5.3 Flash (high) · Kimi Code | 24 | 0.822 | 29 | 61/63 | 0.047 | 18–31 | 18–35 | 0/26 |
| DeepSeek V4.1 Flash (high) · Cline | 25 | 0.823 | 25 | 60/61 | 0.053 | 18–32 | 18–32 | 0/26 |
| DeepSeek V4.1 Flash (high) · Kimi Code | 26 | 0.824 | 29 | 59/61 | 0.048 | 19–33 | 19–31 | 0/26 |
| GLM-5.3 Flash (low) · Cline | 26 | 0.824 | 25 | 42/43 | 0.054 | 18–30 | 18–33 | 0/26 |
| GLM-5.3 Flash (low) · OpenCode | 28 | 0.825 | 25 | 51/53 | 0.053 | 18–31 | 18–33 | 0/26 |
| GLM-5.3 Flash (high) · ZCode | 29 | 0.828 | 28 | 58/58 | 0.050 | 25–35 | 25–35 | 0/26 |
| GLM-5.3 Flash (low) · Antigravity | 30 | 0.833 | 24 | 43/44 | 0.056 | 20–37 | 20–39 | 0/26 |
| Qwen4-35B-A3B (high) · ZCode | 31 | 0.836 | 25 | 55/58 | 0.053 | 20–39 | 19–39 | 0/26 |
| DeepSeek V4.1 Flash (high) · Codex | 32 | 0.837 | 28 | 61/65 | 0.048 | 22–41 | 22–41 | 0/26 |
| Qwen4-35B-A3B (high) · Qwen Code | 32 | 0.837 | 25 | 52/55 | 0.054 | 21–40 | 16–45 | 0/26 |
| DeepSeek V4.1 Flash (high) · Qwen Code | 34 | 0.838 | 27 | 55/58 | 0.052 | 25–41 | 30–41 | 0/26 |
| GLM-5.3 Flash (high) · oh-my-pi | 35 | 0.841 | 27 | 58/59 | 0.050 | 24–41 | 26–44 | 0/26 |
| Qwen4-35B-A3B (high) · pi | 35 | 0.841 | 20 | 34/37 | 0.068 | 23–45 | 23–51 | 0/26 |
| GLM-5.3 Flash (high) · OpenCode | 37 | 0.844 | 28 | 61/62 | 0.048 | 32–47 | 32–47 | 0/26 |
| DeepSeek V4.1 Flash (low) · Reasonix | 38 | 0.846 | 25 | 46/49 | 0.054 | 22–51 | 22–52 | 0/26 |
| DeepSeek V4.1 Flash (high) · Mistral Vibe | 39 | 0.849 | 26 | 59/61 | 0.053 | 29–50 | 23–51 | 0/26 |
| GLM-5.3 Flash (high) · Qwen Code | 39 | 0.849 | 28 | 59/60 | 0.048 | 29–46 | 29–59 | 0/26 |
| DeepSeek V4.1 Flash (low) · Claude Code | 41 | 0.850 | 27 | 64/66 | 0.049 | 26–51 | 33–51 | 0/26 |
| DeepSeek V4.1 Flash (low) · Hermes | 42 | 0.852 | 26 | 54/57 | 0.051 | 35–53 | 35–53 | 0/26 |
| DeepSeek V4.1 Flash (high) · oh-my-pi | 43 | 0.853 | 28 | 50/51 | 0.049 | 33–48 | 36–52 | 0/26 |
| DeepSeek V4.1 Flash (high) · Reasonix | 43 | 0.853 | 25 | 49/52 | 0.054 | 35–50 | 36–48 | 0/26 |
| DeepSeek V4.1 Flash (high) · OpenCode | 45 | 0.855 | 27 | 53/55 | 0.050 | 36–52 | 36–59 | 0/26 |
| DeepSeek V4.1 Flash (high) · Claude Code | 46 | 0.856 | 28 | 67/68 | 0.048 | 39–53 | 39–55 | 0/26 |
| DeepSeek V4.1 Flash (low) · Copilot CLI | 47 | 0.857 | 23 | 53/56 | 0.059 | 38–58 | 31–56 | 0/26 |
| DeepSeek V4.1 Flash (low) · OpenHands SDK | 48 | 0.858 | 27 | 49/50 | 0.051 | 36–52 | 36–51 | 0/26 |
| GLM-5.3 Flash (high) · Antigravity | 49 | 0.863 | 28 | 63/64 | 0.048 | 37–57 | 37–59 | 0/26 |
| GLM-5.3 Flash (high) · Hermes | 50 | 0.864 | 26 | 53/53 | 0.052 | 37–60 | 42–60 | 0/26 |
| GLM-5.3 Flash (high) · Mistral Vibe | 50 | 0.864 | 27 | 57/57 | 0.050 | 37–60 | 38–66 | 0/26 |
| DeepSeek V4.1 Flash (low) · Codex | 52 | 0.866 | 27 | 53/55 | 0.051 | 43–63 | 43–64 | 0/26 |
| GLM-5.3 Flash (high) · Claude Code | 52 | 0.866 | 27 | 64/65 | 0.050 | 39–61 | 39–68 | 0/26 |
| DeepSeek V4.1 Flash (low) · OpenClaw | 54 | 0.869 | 25 | 48/51 | 0.054 | 31–62 | 31–62 | 0/26 |
| DeepSeek V4.1 Flash (high) · OpenHands SDK | 55 | 0.870 | 26 | 60/63 | 0.052 | 47–68 | 46–66 | 0/26 |
| GLM-5.3 Flash (high) · Copilot CLI | 55 | 0.870 | 28 | 60/60 | 0.049 | 35–64 | 35–75 | 0/26 |
| DeepSeek V4.1 Flash (high) · Grok Build | 57 | 0.872 | 29 | 58/60 | 0.047 | 46–66 | 44–63 | 0/26 |
| Inkling 2 Mini (max) · OpenClaw | 57 | 0.872 | 18 | 28/30 | 0.072 | 44–69 | 44–69 | 0/26 |
| DeepSeek V4.1 Flash (high) · Antigravity | 59 | 0.873 | 26 | 62/63 | 0.052 | 49–72 | 49–72 | 0/26 |
| DeepSeek V4.1 Flash (high) · ZCode | 60 | 0.874 | 30 | 64/67 | 0.045 | 49–67 | 49–68 | 0/26 |
| DeepSeek V4.1 Flash (high) · Copilot CLI | 61 | 0.877 | 28 | 62/64 | 0.048 | 54–71 | 54–74 | 0/26 |
| DeepSeek V4.1 Flash (low) · Antigravity | 62 | 0.879 | 30 | 68/70 | 0.045 | 55–74 | 55–72 | 0/26 |
| DeepSeek V4.1 Flash (low) · Grok Build | 63 | 0.881 | 27 | 63/64 | 0.050 | 47–75 | 51–75 | 0/26 |
| GLM-5.3 Flash (high) · pi | 64 | 0.882 | 27 | 62/62 | 0.049 | 55–77 | 55–79 | 0/26 |
| GLM-5.3 Flash (high) · Grok Build | 65 | 0.884 | 29 | 68/69 | 0.047 | 51–74 | 56–74 | 0/26 |
| GLM-5.3 Flash (high) · OpenClaw | 65 | 0.884 | 28 | 61/62 | 0.049 | 51–79 | 51–91 | 0/26 |
| DeepSeek V4.1 Flash (low) · DeepSeek Harness | 67 | 0.886 | 25 | 52/53 | 0.054 | 52–84 | 49–87 | 0/26 |
| DeepSeek V4.1 Flash (low) · oh-my-pi | 67 | 0.886 | 26 | 52/54 | 0.054 | 53–86 | 53–86 | 0/26 |
| Qwen4-35B-A3B (high) · OpenCode | 67 | 0.886 | 23 | 56/58 | 0.058 | 53–81 | 54–81 | 0/26 |
| Qwen4-35B-A3B (high) · Reasonix | 70 | 0.887 | 22 | 41/44 | 0.059 | 55–79 | 59–79 | 0/26 |
| GLM-5.3 Flash (high) · Reasonix | 71 | 0.888 | 29 | 54/54 | 0.047 | 56–81 | 56–87 | 0/26 |
| Qwen4-35B-A3B (high) · OpenClaw | 71 | 0.888 | 27 | 58/61 | 0.049 | 61–80 | 61–79 | 0/26 |
| DeepSeek V4.1 Flash (low) · Kimi Code | 73 | 0.889 | 26 | 60/62 | 0.052 | 59–82 | 59–82 | 0/26 |
| DeepSeek V4.1 Flash (low) · OpenCode | 73 | 0.889 | 27 | 60/62 | 0.050 | 61–78 | 61–84 | 0/26 |
| Inkling 2 Mini (max) · Claude Code | 73 | 0.889 | 17 | 31/33 | 0.075 | 53–89 | 39–96 | 0/26 |
| Qwen4-35B-A3B (high) · Codex | 76 | 0.891 | 21 | 42/43 | 0.063 | 57–85 | 57–85 | 0/26 |
| DeepSeek V4.1 Flash (high) · fx | 77 | 0.892 | 26 | 57/60 | 0.051 | 64–84 | 64–85 | 0/26 |
| DeepSeek V4.1 Flash (low) · ZCode | 77 | 0.892 | 27 | 60/62 | 0.051 | 55–83 | 55–86 | 0/26 |
| Qwen4-35B-A3B (high) · Antigravity | 77 | 0.892 | 25 | 50/53 | 0.054 | 60–86 | 60–86 | 0/26 |
| GLM-5.3 Flash (high) · fx | 80 | 0.895 | 29 | 66/67 | 0.047 | 63–86 | 68–87 | 0/26 |
| Qwen4-35B-A3B (high) · oh-my-pi | 81 | 0.896 | 24 | 57/59 | 0.055 | 64–88 | 64–91 | 0/26 |
| Qwen4-35B-A3B (high) · OpenHands SDK | 82 | 0.899 | 28 | 61/63 | 0.047 | 63–90 | 63–90 | 0/26 |
| GLM-5.3 Flash (high) · Cline | 83 | 0.900 | 29 | 56/57 | 0.046 | 75–88 | 75–88 | 0/26 |
| Inkling 2 Mini (max) · pi | 84 | 0.901 | 18 | 34/35 | 0.073 | 63–95 | 49–103 | 0/26 |
| DeepSeek V4.1 Flash (high) · OpenClaw | 85 | 0.903 | 27 | 58/61 | 0.050 | 69–90 | 79–90 | 0/26 |
| Qwen4-35B-A3B (high) · fx | 85 | 0.903 | 27 | 52/55 | 0.049 | 69–91 | 70–98 | 0/26 |
| DeepSeek V4.1 Flash (high) · Hermes | 87 | 0.904 | 27 | 55/58 | 0.051 | 72–91 | 73–92 | 0/26 |
| GLM-5.3 Flash (low) · DeepSeek Harness | 88 | 0.906 | 27 | 55/55 | 0.050 | 75–95 | 76–95 | 0/26 |
| DeepSeek V4.1 Flash (low) · fx | 89 | 0.908 | 26 | 57/58 | 0.052 | 73–94 | 59–99 | 0/26 |
| Qwen4-35B-A3B (high) · Kimi Code | 90 | 0.916 | 27 | 50/53 | 0.050 | 81–97 | 83–97 | 0/26 |
| GLM-5.3 Flash (high) · OpenHands SDK | 91 | 0.918 | 23 | 52/53 | 0.058 | 70–100 | 70–99 | 0/26 |
| DeepSeek V4.1 Flash (low) · pi | 92 | 0.920 | 23 | 51/52 | 0.059 | 71–99 | 71–99 | 0/26 |
| GLM-5.3 Flash (high) · DeepSeek Harness | 93 | 0.921 | 29 | 71/71 | 0.047 | 86–99 | 86–103 | 0/26 |
| Inkling 2 Mini (max) · OpenCode | 94 | 0.923 | 19 | 34/37 | 0.071 | 84–102 | 84–99 | 0/26 |
| DeepSeek V4.1 Flash (high) · DeepSeek Harness | 95 | 0.924 | 28 | 63/66 | 0.048 | 89–100 | 87–100 | 0/26 |
| Inkling 2 Mini (max) · ZCode | 95 | 0.924 | 16 | 25/26 | 0.085 | 85–105 | 85–102 | 1/26 |
| Inkling 2 Mini (max) · oh-my-pi | 97 | 0.926 | 17 | 32/34 | 0.081 | 75–105 | 75–106 | 0/26 |
| Qwen4-35B-A3B (high) · Claude Code | 98 | 0.930 | 26 | 53/56 | 0.052 | 88–104 | 91–105 | 0/26 |
| DeepSeek V4.1 Flash (high) · pi | 99 | 0.931 | 23 | 52/54 | 0.059 | 93–103 | 89–103 | 0/26 |
| Inkling 2 Mini (max) · Grok Build | 99 | 0.931 | 17 | 32/33 | 0.076 | 78–106 | 78–109 | 1/26 |
| GLM-5.3 Flash (low) · mini-SWE-agent | 101 | 0.934 | 27 | 62/62 | 0.050 | 91–106 | 91–104 | 0/26 |
| Qwen4-35B-A3B (high) · Hermes | 101 | 0.934 | 23 | 47/50 | 0.059 | 91–105 | 82–105 | 0/26 |
| Inkling 2 Mini (max) · mini-SWE-agent | 103 | 0.938 | 16 | 26/27 | 0.084 | 88–108 | 88–106 | 2/26 |
| DeepSeek V4.1 Flash (high) · mini-SWE-agent | 104 | 0.943 | 25 | 65/67 | 0.053 | 94–108 | 82–112 | 0/26 |
| Ripple-65B Preview · OpenClaw | 105 | 0.948 | 22 | 27/28 | 0.059 | 94–111 | 94–111 | 0/26 |
| Qwen4-35B-A3B (high) · Grok Build | 106 | 0.958 | 27 | 54/58 | 0.050 | 100–112 | 105–112 | 0/26 |
| Ripple-65B Preview · fx | 107 | 0.959 | 20 | 37/40 | 0.066 | 101–114 | 101–114 | 0/26 |
| Inkling 2 Mini (max) · Codex | 108 | 0.961 | 18 | 29/30 | 0.081 | 96–117 | 96–122 | 0/26 |
| Inkling 2 Mini (max) · Cline | 109 | 0.966 | 17 | 32/33 | 0.079 | 104–114 | 104–115 | 0/26 |
| Ripple-65B Preview · pi | 110 | 0.968 | 22 | 43/46 | 0.059 | 100–117 | 100–118 | 0/26 |
| Ripple-65B Preview · Kimi Code | 111 | 0.970 | 23 | 47/49 | 0.058 | 102–117 | 102–117 | 0/26 |
| Inkling 2 Mini (max) · DeepSeek Harness | 112 | 0.971 | 20 | 39/41 | 0.066 | 95–117 | 87–118 | 0/26 |
| Ripple-65B Preview · Qwen Code | 112 | 0.971 | 20 | 28/31 | 0.066 | 105–119 | 106–118 | 0/26 |
| Inkling 2 Mini (max) · Hermes | 114 | 0.972 | 17 | 28/30 | 0.080 | 103–118 | 107–117 | 0/26 |
| Ripple-65B Preview · Mistral Vibe | 114 | 0.972 | 16 | 26/27 | 0.083 | 101–121 | 100–121 | 0/26 |
| Inkling 2 Mini (max) · Kimi Code | 116 | 0.981 | 16 | 28/30 | 0.087 | 107–122 | 107–122 | 1/26 |
| Ripple-65B Preview · oh-my-pi | 117 | 0.982 | 19 | 35/37 | 0.072 | 107–121 | 106–121 | 0/26 |
| DeepSeek V4.1 Flash (low) · mini-SWE-agent | 118 | 0.987 | 26 | 54/55 | 0.052 | 109–121 | 109–121 | 0/26 |
| Ripple-65B Preview · Antigravity | 119 | 0.988 | 19 | 41/43 | 0.069 | 113–122 | 111–123 | 0/26 |
| Ripple-65B Preview · OpenCode | 120 | 0.989 | 24 | 43/45 | 0.056 | 112–122 | 113–122 | 0/26 |
| Inkling 2 Mini (max) · Antigravity | 121 | 0.993 | 17 | 26/27 | 0.076 | 107–123 | 93–123 | 0/26 |
| Qwen4-35B-A3B (high) · DeepSeek Harness | 122 | 1.002 | 27 | 59/62 | 0.050 | 118–125 | 116–124 | 0/26 |
| Inkling 2 Mini (max) · Copilot CLI | 123 | 1.007 | 20 | 35/38 | 0.068 | 114–125 | 114–125 | 0/26 |
| Ripple-65B Preview · OpenHands SDK | 124 | 1.021 | 19 | 26/28 | 0.069 | 117–127 | 117–127 | 0/26 |
| Ripple-65B Preview · Reasonix | 125 | 1.024 | 19 | 29/31 | 0.073 | 122–129 | 122–129 | 0/26 |
| Ripple-65B Preview · Hermes | 126 | 1.039 | 23 | 49/51 | 0.058 | 125–128 | 123–128 | 0/26 |
| Ripple-65B Preview · Cline | 127 | 1.042 | 19 | 32/34 | 0.070 | 124–129 | 120–129 | 0/26 |
| Ripple-65B Preview · Grok Build | 128 | 1.048 | 21 | 42/45 | 0.064 | 125–129 | 125–129 | 0/26 |
| GLM-5.3 Flash (high) · mini-SWE-agent | 129 | 1.065 | 27 | 61/64 | 0.050 | 126–131 | 126–131 | 0/26 |
| Ripple-65B Preview · Claude Code | 130 | 1.071 | 21 | 42/44 | 0.062 | 126–131 | 126–131 | 0/26 |
| Ripple-65B Preview · Codex | 131 | 1.082 | 24 | 46/48 | 0.054 | 128–131 | 127–131 | 0/26 |
| Ripple-65B Preview · DeepSeek Harness | 132 | 1.113 | 18 | 34/36 | 0.078 | 131–133 | 129–133 | 0/26 |
| Ripple-65B Preview · Copilot CLI | 133 | 1.114 | 24 | 47/50 | 0.055 | 131–133 | 130–133 | 0/26 |
| Ripple-65B Preview · mini-SWE-agent | 134 | 1.319 | 19 | 29/31 | 0.069 | 134–134 | 131–134 | 0/26 |
| Inkling 2 Mini (max) · fx | — | 0.804 | 3 | 3/3 | 0.381 | — | — | 26/26 |
| Inkling 2 Mini (max) · Mistral Vibe | — | — | 0 | 0/0 | — | — | — | 26/26 |
| Inkling 2 Mini (max) · OpenHands SDK | — | 0.877 | 14 | 24/25 | 0.093 | — | — | 26/26 |
| Inkling 2 Mini (max) · Qwen Code | — | 0.914 | 9 | 10/10 | 0.143 | — | — | 26/26 |
| Inkling 2 Mini (max) · Reasonix | — | 0.786 | 9 | 14/16 | 0.139 | — | — | 26/26 |
| Ripple-65B Preview · ZCode | — | — | 0 | 0/32 | — | — | — | 26/26 |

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
