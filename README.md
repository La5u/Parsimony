# Parsimony

**Same models, different harnesses.** On 403 matched DeepSWE repairs across six model and reasoning settings, Mistral Vibe added **0.82×** the net code of the human fix and mini-SWE-agent **0.96×**. Vibe added less in 315 matches, but solved fewer attempts overall on these settings (51.0% vs 55.3%). [Compare any two of 20 harnesses](https://parsimony.lasu.dev) on tasks both solved.

**[See the harness comparison](https://parsimony.lasu.dev)** · [model leaderboards](https://parsimony.lasu.dev/models)

[![Parsimony: net code added by the same models in 20 coding harnesses on DeepSWE](site/og-harnesses.png)](https://parsimony.lasu.dev)

Solve rate and cost are measured everywhere; excess code isn't, though every extra line is something to review and maintain. Parsimony parses code before and after each patch and counts **coding units** added and removed. It does not run the patches, so anyone can recompute the numbers from the published data.

## How to read it

Each setup is ranked by its net code growth relative to the human fixes on the tasks it solved. Boards without human comparisons use the mean of at least three eligible peers per task. A ratio of 0.8× means 20% less net growth. Smaller ratios rank first.

Language tables also show additions and churn on successful attempts, solve rate and measurement coverage. Rank ranges on human-reference boards resample tasks across setups together. The front-page comparison matches both harnesses on the same settings and tasks. Its results can differ from the chart averages.

A coding unit is a syntax element such as a statement, call, comparison, name or literal. Comments, formatting, punctuation and name length do not count. Tests, docs and generated files are excluded. See the [counting and ranking methods](docs/method.md).

## Boards

Each benchmark and language has its own board: unit counts cannot be compared across them. The [front page](https://parsimony.lasu.dev/) compares harnesses: seven model setups from [Joel Niklaus's Harness Leaderboard](https://huggingface.co/spaces/harness-hub/harness-leaderboard), each run in 20 harnesses. The [model leaderboard](https://parsimony.lasu.dev/models) combines the four DeepSWE language ratios, weighted by shared tasks per language; it does not add units across languages. Browse all boards on the site and find their data and reproduction notes in [examples](examples/README.md). Each data directory has per-attempt measurements, artifact hashes and a frozen task population. A few [self-runs](examples/self-run/README.md) appear faded and unranked on the model leaderboard and DeepSWE Python board.

## Quick start

Python 3.12 or newer is required; the Python analyzer has no dependencies.

```sh
git clone --depth 1 https://github.com/La5u/Parsimony && cd Parsimony
scripts/check.sh                    # tests and page checks, offline
scripts/rebuild-site.sh --offline   # rebuild all except the pages that need Go data
```

The offline rebuild leaves the Go-dependent pages (`site/index.html`, `models.html`, `go.html`, `harnesses-go.html`, `multilingual-go.html`) unchanged or absent. Omit `--offline` to rebuild them too; this downloads a checksum-bound DeepSWE Go data asset. JavaScript and TypeScript tests need Node.js and `npm ci`; Go tests need `pip install '.[languages]'` and a C compiler. Missing extras skip those tests.

Measure a published SWE-bench submission:

```sh
python -m parsimony dataset --output verified.jsonl
python -m parsimony analyze 20250522_sweagent_claude-4-sonnet-20250514 --dataset verified.jsonl --limit 5 --output results.jsonl
```

See [the method](docs/method.md) for more commands, including failed patches, frozen populations, caching and snapshots.

## Limits

- Smaller code is not necessarily better: units do not measure readability or design. Models that write more code also tend to solve more tasks.
- The agent matters. DeepSWE and Verified use mini-SWE-agent except GLM-5.1 on Verified (EvalScope); Live configurations each use their own agent.
- Pass/fail comes from the benchmarks; tests are not rerun. Missing or unparseable attempts are omitted, not treated as zero. Missingness can bias comparisons.
- Rankings describe successful, measured repairs. Models have different comparison tasks and peers; same-task normalization does not remove selection bias. Large patches can dominate the ratio. The 95% ranges cover task resampling, not all uncertainty. See the [ranking specification](docs/method.md#website-ranking-same-task-net-ratio-v1).

## Contributing

Issues, critiques and data are welcome. A link to public per-attempt patches and outcomes is especially useful. See [CONTRIBUTING.md](CONTRIBUTING.md), the [documentation index](docs/README.md) and [changelog](CHANGELOG.md). Contact: [lasushin@proton.me](mailto:lasushin@proton.me).

Licensed under the [MIT License](LICENSE).
