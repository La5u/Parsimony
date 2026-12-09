# DeepSWE, harness comparison: 4 models × 17 harnesses (102 setups) × 106 tasks × 3 attempts (analyzer 0.11.0)

**Beta research preview, not an official ranking.** Joel Niklaus's [Harness Leaderboard](https://huggingface.co/spaces/joelniklaus/harness-leaderboard) ([article](https://pasqualepillitteri.it/en/news/30849/harness-leaderboard-coding-agent-harness-ranking)) runs the same model in different coding-agent harnesses on the 111 [DeepSWE](https://deepswe.datacurve.ai) v1.1 tasks, at the commit the DeepSWE boards use, three attempts per task, and publishes every trial's final patch and verifier reward in a public [Hugging Face bucket](https://huggingface.co/buckets/joelniklaus/harness-leaderboard). This board measures those patches: **which harness writes less code for the same model.** It is its own board ([all languages](../../site/index.html), [Python](../../site/harnesses-python.html), [JavaScript](../../site/harnesses-javascript.html), [TypeScript](../../site/harnesses-typescript.html), [Go](../../site/harnesses-go.html)) and is never pooled with the DeepSWE boards, which run every model in mini-SWE-agent with four attempts.

## What is measured

- **Setups:** GLM-5.3 Flash and DeepSeek V4.1 Flash at low and high reasoning effort, Ripple-65B Preview (default), and Inkling 2 Mini (max), each in Antigravity 1.5.6, Claude Code 2.1.300, Codex 0.162.1, pi 1.2.0, oh-my-pi 18.18.3, OpenCode 2.2.6, Hermes v0.22.1, mini-SWE-agent 2.4.6, Kimi Code 2.2.0, Qwen Code 0.25.2, OpenClaw 2026.11.1, Grok Build 1.0.77, fx 0.0.16, DeepSeek Harness 0.2.2-rc.1, Mistral Vibe 3.1.2, Reasonix 2.60.0 and ZCode 3.17.2: the 102 full-stage setups of the leaderboard's public board at version 0.1.13 (Space commit 8e160076, 2026-12-02). Flint is left out: it solves 1 to 36 of 333 attempts per harness.
- **Trials and outcomes:** exactly the trials the public board scores, with its pass/fail, as the leaderboard publishes them in `results/trials.csv.gz` (sha256-listed in `results/index.json`): the earliest three scored attempts per task, after its exclusions (infrastructure failures, cancelled trials, other harness versions, providers outside the model's pool) and its answer-key rules (a trial whose model got access to the task's answer is a fail). [trials.json](trials.json.gz) freezes them with each patch's bucket path; [hlb-results-trials.py](../benchmark-discovery/hlb-results-trials.py) builds it. Our own oracle scan of trajectories was not run on these trials; the leaderboard's answer-key detection and trajectory scan apply instead.
- **Languages:** 33 Python, 5 JavaScript, 35 TypeScript and 33 Go tasks are measured, each on its own board; the 5 Rust tasks are not (no Rust analyzer). 32,436 items, 32,109 measured: 9 patches failed to apply or parse and 318 attempts left no patch (318 of those from `inkling-2-mini_max_mistral-vibe`, which solved 0/333).
- **Reference pool:** every passing patch of a task, from any setup and attempt, as on the DeepSWE boards; DeepSWE's own reference solution is the human comparison.

## Ranking, all languages

As on the website: a setup's net units added on the tasks it solved, divided by what the other setups added on those same tasks (0.8× = 20% less code), per language, then averaged over languages weighted by shared tasks. Only tasks solved by at least 3 other setups count; a setup needs 15 such tasks.

This table is the peer ratio. The website now ranks by the ratio to the human fix (`docs/method.md`), so its order differs.

| Rank | Model | Vs. others, same tasks | 95% range | Tasks | Net units, solved (mean) | Net units, all measured (mean) | Solved | Measured |
|---:|---|---:|---|---:|---:|---:|---:|---:|
| 1 | GLM-5.3 Flash (low) · Codex | 0.85× | 0.81–0.89× | 54 | — | — | 27.4% | 82/87 |
| 2 | GLM-5.3 Flash (high) · Codex | 0.89× | 0.86–0.92× | 66 | — | — | 35.8% | 111/114 |
| 3 | GLM-5.3 Flash (low) · Grok Build | 0.89× | 0.87–0.91× | 84 | — | — | 56.0% | 175/178 |
| 4 | GLM-5.3 Flash (low) · Mistral Vibe | 0.91× | 0.89–0.94× | 77 | — | — | 50.3% | 155/160 |
| 5 | GLM-5.3 Flash (low) · Qwen Code | 0.89× | 0.86–0.91× | 80 | — | — | 46.5% | 145/148 |
| 6 | GLM-5.3 Flash (low) · Kimi Code | 0.91× | 0.88–0.94× | 80 | — | — | 51.6% | 161/164 |
| 7 | GLM-5.3 Flash (low) · pi | 0.90× | 0.88–0.92× | 81 | — | — | 51.3% | 157/163 |
| 8 | GLM-5.3 Flash (low) · Hermes | 0.91× | 0.88–0.94× | 79 | — | — | 52.8% | 162/168 |
| 9 | GLM-5.3 Flash (low) · ZCode | 0.90× | 0.88–0.93× | 82 | — | — | 50.9% | 157/162 |
| 10 | GLM-5.3 Flash (low) · Reasonix | 0.91× | 0.88–0.95× | 75 | — | — | 43.7% | 137/139 |
| 11 | GLM-5.3 Flash (low) · oh-my-pi | 0.91× | 0.88–0.94× | 76 | — | — | 44.7% | 138/142 |
| 12 | DeepSeek V4.1 Flash (low) · Mistral Vibe | 0.90× | 0.88–0.92× | 85 | — | — | 57.9% | 180/184 |
| 13 | GLM-5.3 Flash (low) · fx | 0.92× | 0.90–0.94× | 83 | — | — | 54.1% | 168/172 |
| 14 | GLM-5.3 Flash (low) · Claude Code | 0.93× | 0.90–0.95× | 80 | — | — | 54.7% | 171/174 |
| 15 | DeepSeek V4.1 Flash (low) · Reasonix | 0.91× | 0.89–0.94× | 77 | — | — | 53.1% | 161/169 |
| 16 | GLM-5.3 Flash (low) · OpenCode | 0.92× | 0.90–0.94× | 84 | — | — | 55.7% | 172/177 |
| 17 | GLM-5.3 Flash (low) · Antigravity | 0.92× | 0.90–0.95× | 81 | — | — | 49.1% | 151/156 |
| 18 | GLM-5.3 Flash (low) · OpenClaw | 0.92× | 0.90–0.94× | 81 | — | — | 52.2% | 163/166 |
| 19 | DeepSeek V4.1 Flash (low) · Qwen Code | 0.92× | 0.90–0.94× | 84 | — | — | 60.4% | 188/192 |
| 20 | GLM-5.3 Flash (high) · ZCode | 0.96× | 0.94–0.98× | 81 | — | — | 57.9% | 180/184 |
| 21 | DeepSeek V4.1 Flash (low) · Hermes | 0.93× | 0.90–0.96× | 77 | — | — | 53.8% | 165/171 |
| 22 | DeepSeek V4.1 Flash (high) · Qwen Code | 0.94× | 0.91–0.95× | 87 | — | — | 58.8% | 180/187 |
| 23 | DeepSeek V4.1 Flash (high) · Mistral Vibe | 0.94× | 0.91–0.96× | 82 | — | — | 60.1% | 186/191 |
| 24 | DeepSeek V4.1 Flash (low) · Claude Code | 0.95× | 0.92–0.98× | 87 | — | — | 65.1% | 201/207 |
| 25 | GLM-5.3 Flash (high) · Qwen Code | 0.95× | 0.92–0.97× | 79 | — | — | 52.5% | 163/167 |
| 26 | GLM-5.3 Flash (high) · oh-my-pi | 0.94× | 0.92–0.96× | 81 | — | — | 57.2% | 176/182 |
| 27 | DeepSeek V4.1 Flash (high) · Claude Code | 0.95× | 0.93–0.98× | 88 | — | — | 63.8% | 196/203 |
| 28 | DeepSeek V4.1 Flash (high) · Kimi Code | 0.96× | 0.94–0.98× | 93 | — | — | 60.1% | 187/191 |
| 29 | DeepSeek V4.1 Flash (high) · Reasonix | 0.94× | 0.92–0.97× | 80 | — | — | 54.1% | 166/172 |
| 30 | DeepSeek V4.1 Flash (high) · oh-my-pi | 0.96× | 0.93–0.98× | 84 | — | — | 56.0% | 175/178 |
| 31 | DeepSeek V4.1 Flash (low) · OpenClaw | 0.96× | 0.93–1.00× | 86 | — | — | 56.0% | 172/178 |
| 32 | DeepSeek V4.1 Flash (low) · oh-my-pi | 0.93× | 0.91–0.96× | 82 | — | — | 57.2% | 175/182 |
| 33 | DeepSeek V4.1 Flash (low) · Kimi Code | 0.94× | 0.92–0.96× | 88 | — | — | 62.3% | 192/198 |
| 34 | GLM-5.3 Flash (high) · Antigravity | 0.97× | 0.95–1.00× | 84 | — | — | 59.1% | 183/188 |
| 35 | DeepSeek V4.1 Flash (high) · Codex | 0.96× | 0.93–0.99× | 90 | — | — | 65.4% | 201/208 |
| 36 | DeepSeek V4.1 Flash (low) · Codex | 0.97× | 0.95–0.99× | 89 | — | — | 61.9% | 190/197 |
| 37 | DeepSeek V4.1 Flash (low) · fx | 0.94× | 0.92–0.97× | 85 | — | — | 60.1% | 186/191 |
| 38 | GLM-5.3 Flash (high) · Kimi Code | 0.98× | 0.95–1.01× | 87 | — | — | 61.6% | 191/196 |
| 39 | DeepSeek V4.1 Flash (high) · Grok Build | 0.97× | 0.94–1.00× | 89 | — | — | 65.7% | 202/209 |
| 40 | GLM-5.3 Flash (high) · Claude Code | 0.98× | 0.95–1.01× | 82 | — | — | 58.2% | 181/185 |
| 41 | DeepSeek V4.1 Flash (low) · Antigravity | 0.96× | 0.94–0.98× | 88 | — | — | 64.5% | 198/205 |
| 42 | GLM-5.3 Flash (high) · OpenCode | 0.99× | 0.96–1.01× | 89 | — | — | 60.7% | 187/193 |
| 43 | DeepSeek V4.1 Flash (high) · ZCode | 0.97× | 0.95–1.00× | 90 | — | — | 65.1% | 201/207 |
| 44 | DeepSeek V4.1 Flash (low) · ZCode | 0.97× | 0.95–0.99× | 87 | — | — | 64.5% | 198/205 |
| 45 | GLM-5.3 Flash (high) · Mistral Vibe | 0.97× | 0.94–1.00× | 84 | — | — | 59.1% | 185/188 |
| 45 | DeepSeek V4.1 Flash (high) · OpenClaw | 0.97× | 0.95–0.99× | 90 | — | — | 63.5% | 197/202 |
| 47 | GLM-5.3 Flash (high) · Reasonix | 0.97× | 0.95–1.00× | 79 | — | — | 54.1% | 168/172 |
| 48 | DeepSeek V4.1 Flash (low) · Grok Build | 0.96× | 0.94–0.98× | 89 | — | — | 64.8% | 202/206 |
| 49 | DeepSeek V4.1 Flash (high) · fx | 0.98× | 0.95–1.01× | 85 | — | — | 61.0% | 187/194 |
| 50 | GLM-5.3 Flash (high) · Grok Build | 0.97× | 0.95–0.99× | 85 | — | — | 63.8% | 198/203 |
| 51 | DeepSeek V4.1 Flash (high) · OpenCode | 0.97× | 0.95–1.00× | 90 | — | — | 65.1% | 202/207 |
| 52 | GLM-5.3 Flash (low) · DeepSeek Harness | 0.99× | 0.97–1.01× | 82 | — | — | 57.5% | 179/183 |
| 53 | GLM-5.3 Flash (high) · pi | 0.99× | 0.95–1.02× | 81 | — | — | 59.4% | 187/189 |
| 54 | DeepSeek V4.1 Flash (high) · Antigravity | 0.98× | 0.95–1.01× | 88 | — | — | 65.7% | 204/209 |
| 55 | DeepSeek V4.1 Flash (high) · Hermes | 0.98× | 0.95–1.00× | 84 | — | — | 61.9% | 190/197 |
| 56 | DeepSeek V4.1 Flash (low) · OpenCode | 0.99× | 0.96–1.02× | 85 | — | — | 67.9% | 210/216 |
| 57 | GLM-5.3 Flash (high) · OpenClaw | 1.01× | 0.98–1.04× | 81 | — | — | 58.5% | 181/186 |
| 58 | GLM-5.3 Flash (high) · fx | 1.00× | 0.98–1.02× | 88 | — | — | 61.3% | 188/195 |
| 59 | DeepSeek V4.1 Flash (high) · DeepSeek Harness | 1.01× | 0.99–1.03× | 90 | — | — | 69.8% | 215/222 |
| 60 | DeepSeek V4.1 Flash (low) · pi | 0.98× | 0.95–1.00× | 85 | — | — | 61.6% | 190/196 |
| 61 | Ripple-65B Preview · Mistral Vibe | 1.01× | 0.96–1.05× | 54 | — | — | 25.5% | 78/81 |
| 62 | DeepSeek V4.1 Flash (low) · DeepSeek Harness | 1.01× | 0.97–1.06× | 88 | — | — | 66.0% | 205/210 |
| 63 | GLM-5.3 Flash (low) · mini-SWE-agent | 1.04× | 1.01–1.07× | 83 | — | — | 56.3% | 175/179 |
| 64 | GLM-5.3 Flash (high) · Hermes | 1.01× | 0.98–1.05× | 88 | — | — | 58.8% | 184/187 |
| 65 | Ripple-65B Preview · Qwen Code | 1.07× | 1.02–1.11× | 62 | — | — | 30.5% | 92/97 |
| 66 | Ripple-65B Preview · OpenClaw | 1.12× | 1.07–1.17× | 52 | — | — | 24.8% | 76/79 |
| 67 | DeepSeek V4.1 Flash (high) · pi | 1.02× | 0.99–1.05× | 83 | — | — | 63.5% | 194/202 |
| 68 | Inkling 2 Mini (max) · Qwen Code | 1.09× | 1.03–1.14× | 31 | — | — | 12.9% | 41/41 |
| 69 | Ripple-65B Preview · fx | 1.07× | 1.03–1.10× | 66 | — | — | 38.4% | 115/122 |
| 70 | GLM-5.3 Flash (high) · DeepSeek Harness | 1.06× | 1.03–1.09× | 85 | — | — | 63.8% | 200/203 |
| 71 | DeepSeek V4.1 Flash (high) · mini-SWE-agent | 1.06× | 1.03–1.10× | 84 | — | — | 66.7% | 204/212 |
| 72 | Inkling 2 Mini (max) · oh-my-pi | 1.10× | 1.05–1.15× | 62 | — | — | 39.3% | 120/125 |
| 73 | Inkling 2 Mini (max) · Grok Build | 1.11× | 1.07–1.16× | 58 | — | — | 37.1% | 115/118 |
| 74 | DeepSeek V4.1 Flash (low) · mini-SWE-agent | 1.07× | 1.03–1.10× | 87 | — | — | 61.0% | 188/194 |
| 75 | Inkling 2 Mini (max) · Antigravity | 1.11× | 1.07–1.16× | 61 | — | — | 36.2% | 110/115 |
| 76 | Inkling 2 Mini (max) · ZCode | 1.09× | 1.05–1.13× | 60 | — | — | 33.0% | 101/105 |
| 77 | Ripple-65B Preview · oh-my-pi | 1.07× | 1.03–1.11× | 67 | — | — | 36.8% | 114/117 |
| 78 | Inkling 2 Mini (max) · OpenClaw | 1.10× | 1.06–1.14× | 64 | — | — | 39.6% | 121/126 |
| 79 | Ripple-65B Preview · Antigravity | 1.13× | 1.08–1.18× | 74 | — | — | 45.6% | 140/145 |
| 80 | Inkling 2 Mini (max) · OpenCode | 1.10× | 1.06–1.14× | 66 | — | — | 42.5% | 127/135 |
| 81 | Inkling 2 Mini (max) · Claude Code | 1.10× | 1.05–1.14× | 62 | — | — | 33.6% | 101/107 |
| 82 | Ripple-65B Preview · Kimi Code | 1.13× | 1.08–1.18× | 75 | — | — | 49.1% | 149/156 |
| 83 | Inkling 2 Mini (max) · Hermes | 1.11× | 1.06–1.17× | 63 | — | — | 37.1% | 111/118 |
| 84 | Inkling 2 Mini (max) · pi | 1.10× | 1.06–1.14× | 64 | — | — | 38.4% | 117/122 |
| 85 | Inkling 2 Mini (max) · Kimi Code | 1.10× | 1.07–1.13× | 64 | — | — | 39.6% | 119/126 |
| 86 | Ripple-65B Preview · pi | 1.14× | 1.09–1.20× | 73 | — | — | 44.3% | 133/141 |
| 87 | Inkling 2 Mini (max) · Codex | 1.07× | 1.03–1.11× | 62 | — | — | 36.2% | 110/115 |
| 88 | Inkling 2 Mini (max) · Reasonix | 1.09× | 1.05–1.14× | 40 | — | — | 20.1% | 62/64 |
| 89 | GLM-5.3 Flash (high) · mini-SWE-agent | 1.14× | 1.10–1.17× | 88 | — | — | 62.6% | 193/199 |
| 90 | Inkling 2 Mini (max) · mini-SWE-agent | 1.13× | 1.10–1.16× | 62 | — | — | 38.7% | 117/123 |
| 91 | Ripple-65B Preview · Grok Build | 1.10× | 1.07–1.13× | 71 | — | — | 45.6% | 139/145 |
| 92 | Ripple-65B Preview · OpenCode | 1.16× | 1.10–1.23× | 76 | — | — | 46.5% | 141/148 |
| 93 | Inkling 2 Mini (max) · DeepSeek Harness | 1.13× | 1.08–1.19× | 70 | — | — | 45.0% | 136/143 |
| 94 | Ripple-65B Preview · Reasonix | 1.13× | 1.09–1.17× | 57 | — | — | 30.5% | 92/97 |
| 95 | Ripple-65B Preview · DeepSeek Harness | 1.16× | 1.12–1.20× | 59 | — | — | 37.4% | 114/119 |
| 96 | Ripple-65B Preview · Hermes | 1.16× | 1.11–1.20× | 79 | — | — | 48.1% | 147/153 |
| 97 | Ripple-65B Preview · Claude Code | 1.17× | 1.10–1.24× | 64 | — | — | 38.7% | 117/123 |
| 98 | Ripple-65B Preview · Codex | 1.21× | 1.17–1.26× | 77 | — | — | 47.8% | 145/152 |
| 99 | Ripple-65B Preview · mini-SWE-agent | 1.40× | 1.32–1.49× | 55 | — | — | 32.1% | 95/102 |
| — | Inkling 2 Mini (max) · Mistral Vibe | — | — | — | — | — | 0.0% | 0/0 |
| — | Inkling 2 Mini (max) · fx | 1.01× | 0.97–1.05× | 11 | — | — | 3.8% | 12/12 |
| — | Ripple-65B Preview · ZCode | 0.88× | — | 1 | — | — | 42.1% | 1/134 |

Averaged over its ranked setups, each harness's ratio: Mistral Vibe 0.94×, ZCode 0.96×, Qwen Code 0.97×, oh-my-pi 0.98×, fx 0.99×, Codex 0.99×, Reasonix 0.99×, Grok Build 1.00×, Kimi Code 1.00×, Claude Code 1.01×, Antigravity 1.01×, OpenClaw 1.01×, Hermes 1.02×, pi 1.02×, OpenCode 1.02×, DeepSeek Harness 1.06×, mini-SWE-agent 1.14×. Individual setups move further between low and high effort.

## Caveats

- **Four models, all small or open-weight.** The harness order may differ for frontier models.
- **Solve rates differ a lot** (24% to 70%). Ratios compare only shared solved tasks, but a setup that solves few tasks is compared on the easier ones.
- **Outcomes are the leaderboard's,** not rerun here. Its board can change: rebuild trials.json from a newer `results/` release to refresh.

## Reproduce

```sh
B=https://huggingface.co/buckets/joelniklaus/harness-leaderboard/resolve/results
curl -LO $B/trials.csv.gz && curl -LO $B/index.json   # release 0.1.13 (later releases replace these files)
python examples/benchmark-discovery/hlb-results-trials.py trials.csv.gz index.json 8e160076d950 \
  examples/hlb-deepswe/trials.json --skip-model RecursiveSI/flint
git clone https://github.com/datacurve-ai/deep-swe && git -C deep-swe checkout 0b9fabbb63b9104d678fe965e1632f2dd9eaa2ea
for lang in python javascript typescript go; do   # Go needs pip install '.[languages]'; run from a clean checkout
  python -m parsimony.hlb dataset deep-swe --trials examples/hlb-deepswe/trials.json --language $lang --output deepswe-$lang.jsonl
  python -m parsimony.hlb analyze SETUP --trials examples/hlb-deepswe/trials.json --dataset deepswe-$lang.jsonl --output SETUP.jsonl  # per setup
  python -m parsimony.release freeze deepswe-$lang.jsonl --name hlb-deepswe-v1.1-$lang-N --analyzer-commit COMMIT --output population.json
  python -m parsimony.deepswe panel *_*.jsonl* --name hlb-deepswe-v1.1-$lang-102-pooled-80-20 --output score-panel.json
  python -m parsimony.release audit population.json *_*.jsonl* --dataset deepswe-$lang.jsonl --output coverage.json
  python -m parsimony.scoring score score-panel.json *_*.jsonl* --output scores.json
  python -m parsimony.stability score-panel.json *_*.jsonl* --output sensitivity.json --report sensitivity.md
done
```

Pinned inputs: Space commit `8e160076d950` (board version 0.1.13, read 2026-12-02), `results/trials.csv.gz` SHA256 `a850c0b091ee46521dcf49aa0a2217c1a1683f182cd9eb9bd8cb9a2e177c49e9`, [trials.json](trials.json.gz) SHA256 `5d00c00cb5e9e57aa93e448c117d287a15927306566701fd9eae16cb73bb7ffb`, DeepSWE tasks at `0b9fabbb63b9104d678fe965e1632f2dd9eaa2ea`, analyzer `0.11.0-beta` at commit `635dfc1`, Python 3.14.7. Raw patches stay in the bucket.
