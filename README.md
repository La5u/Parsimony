# Parsimony

How much code do AI coding agents add when they fix a bug? Parsimony compares their patches with human fixes on the same tasks.

[Compare 20 coding harnesses](https://parsimony.lasu.dev) · [Compare models](https://parsimony.lasu.dev/models) · [Browse the data](examples/README.md)

[![On 403 matched DeepSWE repairs, Mistral Vibe added 0.82× the net code of the human fix and mini-SWE-agent added 0.96×. Overall solve rates were 51.0% and 55.3%.](site/og-harnesses.png)](https://parsimony.lasu.dev)

On tasks both solved with the same model and reasoning settings, Mistral Vibe added less code in **315 of 403 matches**. Across all attempts with those settings, mini-SWE-agent solved more.

## How to read the scores

**0.82× means 18% less net code than the human fix.** Parsimony counts syntax units such as calls, names and literals added minus those removed. It skips comments, formatting, tests, docs and generated files.

Smaller patches can still be worse. Check the solve rate too. Rankings use only successful patches we can measure, and different agents solve different tasks. When human fixes are unavailable, the baseline comes from other models.

Parsimony uses published benchmark results without rerunning patches. See [how scoring works](docs/method.md) and [the DeepSWE harness data](examples/hlb-deepswe/README.md) from [Joel Niklaus’s Harness Leaderboard](https://huggingface.co/spaces/harness-hub/harness-leaderboard).

## Run locally

Use Python 3.12 or newer. The Python analyzer has no dependencies.

```sh
git clone --depth 1 https://github.com/La5u/Parsimony && cd Parsimony
scripts/check.sh
```

To measure a published SWE-bench submission, run

```sh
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
