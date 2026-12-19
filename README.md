# Parsimony

Parsimony measures how much code AI agents add when they solve programming tasks.

[Harnesses](https://parsimony.lasu.dev) · [Models](https://parsimony.lasu.dev/models) · [Data](examples/README.md) · [Method](docs/method.md)

[![DeepSWE scatterplot of solve rate against net code added relative to human fixes, averaged by harness.](site/og-harnesses.png)](https://parsimony.lasu.dev)

Each dot is a coding harness averaged across its ranked model settings. Further left means less code added. Higher means more tasks solved. The [interactive chart](https://parsimony.lasu.dev) lets you compare two harnesses on tasks both solved with the same model settings.

## What counts as code?

Parsimony parses each patch and counts syntax units (calls, names, literals, etc.) added minus those removed. It ignores comments, formatting, tests, docs and generated files.

A score of **0.9×** means the agent added 10% less net code than the human fixes on the same tasks. Where human fixes are missing, the comparison uses other models.

Solve rates come from the benchmarks. Parsimony doesn't rerun patches. The chart uses [DeepSWE results](examples/hlb-deepswe/README.md) from [Joel Niklaus's Harness Leaderboard](https://huggingface.co/spaces/harness-hub/harness-leaderboard).

## Run locally

Requires Python 3.12+.

```sh
git clone --depth 1 https://github.com/La5u/Parsimony && cd Parsimony
scripts/check.sh

# Measure five patches from a SWE-bench submission
python -m parsimony dataset --output verified.jsonl
python -m parsimony analyze 20250522_sweagent_claude-4-sonnet-20250514 --dataset verified.jsonl --limit 5 --output results.jsonl
```

<details>
<summary>Other languages and site builds</summary>

For JavaScript and TypeScript, run `npm ci`. For Go, install a C compiler and run `pip install '.[languages]'`. Tests skip missing extras.

Run `scripts/rebuild-site.sh` for the full site. Add `--offline` to skip the Go data download and leave Go-dependent pages, including the homepage and model leaderboard, unchanged or absent.

</details>

## Contributing

Issues, critiques and data are welcome. A link to public per-attempt patches and outcomes is especially useful. See [CONTRIBUTING.md](CONTRIBUTING.md), the [documentation index](docs/README.md) and [changelog](CHANGELOG.md). Contact: [lasushin@proton.me](mailto:lasushin@proton.me).

Licensed under the [MIT License](LICENSE).
