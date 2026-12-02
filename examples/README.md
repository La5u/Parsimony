# Data

Every directory is frozen: records are never edited or relabelled, and changed measurements get a new directory or analyzer version.

## Published boards

| Directory | Board | Analyzer |
|---|---|---|
| [deepswe-python](deepswe-python/README.md) | DeepSWE Python, 38 models (26 v1.1 + 12 v1.0) × 34 tasks × 4 attempts | 0.5.2-beta |
| [deepswe-javascript](deepswe-javascript/README.md) | DeepSWE JavaScript, 38 × 5 × 4 | 0.7.0-beta |
| [deepswe-typescript](deepswe-typescript/README.md) | DeepSWE TypeScript, 38 × 35 × 4 | 0.11.0-beta |
| [deepswe-go-v2](deepswe-go-v2/README.md) | DeepSWE Go, 38 × 34 × 4; per-model v1.1 files in a checksummed release asset | 0.8.0-beta |
| [mini-swe-agent-500](mini-swe-agent-500/README.md) | SWE-bench Verified, 35 configurations × 500 tasks | 0.5.2-beta |
| [live-python](live-python/README.md) | SWE-bench Live Lite Python, 3 published configurations (2 withheld) × 300 tasks | 0.6.0-beta |
| [live-javascript](live-javascript/README.md) | SWE-bench Live MultiLang JavaScript, 5 published configurations (1 withheld) × 108 tasks | 0.10.0-beta |
| [live-typescript](live-typescript/README.md) | SWE-bench Live MultiLang TypeScript, 5 published configurations (1 withheld) × 111 tasks | 0.10.0-beta |
| [live-go](live-go/README.md) | SWE-bench Live MultiLang Go, 6 AMI Agent configurations + GPT-6 Astra (high) · HarnessOpt-Codex × 138 tasks | 0.10.0-beta |
| [live-multilang](live-multilang/README.md) | Before-state audits for the Live JS/TS/Go boards (metadata only) | — |
| [sweeper-php](sweeper-php/README.md) | SWEeper-Bench PHP, 15 model + agent configurations × 128 tasks | 0.10.0-beta |
| [polybench-python](polybench-python/README.md) | SWE-PolyBench Verified Python, 4 published configurations (1 withheld) × 113 tasks | 0.10.0-beta |
| [swe-milestone-go](swe-milestone-go/README.md) (+ `swe-milestone-{typescript,python}`) | SWE-Milestone feature work (Go, TypeScript, Python), 10 configurations × 60 tasks | 0.10.0-beta |
| [multilingual-go](multilingual-go/README.md) | SWE-bench Multilingual Go, 17 model + agent setups × 42 tasks | 0.11.0-beta |
| [multilingual-javascript](multilingual-javascript/README.md) | SWE-bench Multilingual JavaScript, 17 model + agent setups × 28 tasks | 0.11.0-beta |
| [multilingual-typescript](multilingual-typescript/README.md) | SWE-bench Multilingual TypeScript, 17 model + agent setups × 15 tasks | 0.11.0-beta |
| [multilingual-php](multilingual-php/README.md) | SWE-bench Multilingual PHP, 17 model + agent setups × 43 tasks | 0.11.0-beta |
| [hlb-deepswe](hlb-deepswe/README.md) (+ `hlb-deepswe-{python,javascript,typescript,go}`) | DeepSWE harness comparison (Harness Leaderboard v0.1.13): 4 models, 17 harnesses, 102 setups, 106 tasks × 3 attempts | 0.11.0-beta |
| [self-run](self-run/README.md) | Maintainer-run and self-graded newer models on 10 DeepSWE Python tasks (unranked) | 0.5.2-beta |
| [external](external/) | Pinned Artificial Analysis snapshot and model mapping for the DeepSWE chart axis | – |

Each board directory has one JSONL per model (one record per attempt: metrics, outcome, artifact URLs and SHA-256 hashes), `population.json` (the frozen task set; `population.jsonl` for Live), `coverage.json` and a README with the exact import commands.

## Measured but not published

- [priority-live](priority-live/README.md): GPT-5.6 Sol Live JS/TS and PolyBench Opus 4.8 metadata, pending release review.
- [livecodebench-pilot](livecodebench-pilot/README.md): 18 configurations on 1,055 LiveCodeBench tasks, pending provenance review.
- [benchmark-discovery](benchmark-discovery/): source censuses, release evidence and the scripts that produced them.

## Historical

Superseded cohorts, kept so older reports stay reproducible: [deepswe-go](deepswe-go/README.md) (Go v1), [ten-model-500](ten-model-500/README.md), [beta-500](beta-500/README.md) to [beta-500-v5](beta-500-v5/README.md), [three-task-sample](three-task-sample/), the root `ten-model-*` and `smoke-results.jsonl` files and [ten-model-report.md](ten-model-report.md).
