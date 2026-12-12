# Same-task ranking diagnostics

These reports check how rankings change with repository selection and footprint metric. Each board uses the **human fix** when any setup has a defined human ratio. Otherwise it uses the **peer mean**. The choice applies to every row, even when a setup lacks a comparable human fix. Only successful, measured, full-file, in-scope repairs contribute to a setup's footprint.

## Combined boards

| Board | Repository omissions changing first place | Rank correlation with net units across four alternatives |
|---|---:|---:|
| Harness setups | [0 of 85](merged-index.md) | [0.983–0.999](metric-index.md) |
| DeepSWE models | [0 of 86](merged-models.md) | [0.970–0.998](metric-models.md) |
| SWE-Milestone | [2 of 4](merged-swe-milestone.md) | [0.029–0.943](metric-swe-milestone.md) |

The two DeepSWE leaders held first place in every omission. Other harness setups moved as many as 26 places. Each check removes a repository across all languages, recalculates the weights and records any loss or gain of eligibility.

Correlations use Spearman ranks on each setup’s common tasks across net units, additions, churn, net tokens and complexity. The reports also compare each alternative with net units using just those two metrics. On SWE-Milestone only six setups rank. GPT-5.3 Codex loses eight Go tasks when requiring positive human complexity totals, moving it from fourth to first on net growth alone. Even with only net and churn required, their rank correlation is just 0.232.

## Harness, model and reasoning effort

[Matched comparisons and held-out repository results](harness-effects.md) show how much patch size differs when one factor changes. Across 84 tasks with both GLM-5.3 Flash and DeepSeek V4.1 Flash at low and high effort, net growth differed by **14.55% between models**, **12.53% between harnesses** and **12.33% between effort levels** on average. These are symmetric distances, not directional savings. The model gap exceeded the harness gap for every metric and after every single-repository omission in this sample.

The full five-model analysis attributes 88.85% of within-language variation in signed log net growth to differences between tasks. On held-out repositories, all three factors together explained 11.42% of the remaining within-task variation. Successful attempts are a selected sample, and only the two models above varied their effort setting.

## Single-language reports

Each Markdown summary has a JSON companion with pairwise comparisons, coverage reasons, source file hashes and up to three influential omissions per check and configuration.

| Benchmark | Reports |
|---|---|
| DeepSWE | [Python](deepswe-python.md), [JavaScript](deepswe-javascript.md), [TypeScript](deepswe-typescript.md), [Go](deepswe-go.md) |
| Harness comparison | [Python](hlb-deepswe-python.md), [JavaScript](hlb-deepswe-javascript.md), [TypeScript](hlb-deepswe-typescript.md), [Go](hlb-deepswe-go.md) |
| SWE-bench Multilingual | [JavaScript](multilingual-javascript.md), [TypeScript](multilingual-typescript.md), [PHP](multilingual-php.md), [Go](multilingual-go.md) |
| SWE-bench Verified | [Verified](verified.md) |
| SWE-bench Live | [Python](live-python.md), [JavaScript](live-javascript.md), [TypeScript](live-typescript.md), [Go](live-go.md) |
| SWEeper | [PHP](sweeper-php.md) |
| SWE-PolyBench Verified | [Python](polybench-python.md) |

Owner-run and contributed configurations are outside this analysis.

Read the rank range alongside the number of unranked omissions. For example, on [DeepSWE JavaScript](deepswe-javascript.md), Claude Opus 4.8 leads on the full board. It drops below the minimum task count in three of four repository omissions and ranks second in the fourth. On [Verified](verified.md), Qwen2.5-Coder 32B stays eligible in all twelve omissions and ranges from first to fourth.

## What the checks mean

- **Coverage:** eligible successful attempts versus published successes, with reasons for excluded successful records and a separate count for published successes absent from resolved records. Attempt coverage is not the same as the number of base tasks used in a ratio.
- **Task influence:** recompute ratios and ranks after removing each base task. DeepSWE's repeated attempts are pooled before removal. Rank ranges are extrema across these omissions, **not confidence intervals**.
- **Repository influence:** repeat after removing each repository. This tests dependence on one repository; it is not a repository-cluster bootstrap. Missing repository identities are grouped explicitly as unknown.
- **Peer influence** applies only to peer ratios. Remove one configuration and rebuild comparison footprints and eligibility. Compare ranks against the original ratios with that candidate absent so removing a competitor alone cannot cause a shift. Human fixes stay fixed, so these boards record `leave_one_peer_out` as null.
- **Largest task share** divides the largest absolute per-task comparison footprint by the total comparison footprint. This can exceed 1 when positive and negative footprints cancel. Use omission checks to see how much the ranking changes.
- **Matched comparisons:** for each pair of configurations, report mean net units on the intersection of their solved, measured base tasks. These do not require three other peers. They remain conditional on both configurations succeeding; no causal or significance claim follows from them.

Each omission holds the original board's metric and minimum task count fixed. Nonpositive denominators produce unavailable ratios (`unavailable_scenarios`). The broader `unranked_scenarios` count also includes setups with a defined ratio but too few tasks. Rank ranges exclude both cases. Ranks use the website's three-decimal ratios and competition ties. Consult the pinned run reports linked from each board's source directory for harness and retry policies.

## Reproduce

Python only; no optional parsers or model calls. The full command downloads the checksum-bound DeepSWE Go scalar release asset, not target code or patches:

```sh
scripts/diagnose-rankings.sh /tmp/ranking-diagnostics
# All locally committed cohorts, skipping DeepSWE Go and the combined DeepSWE model board:
scripts/diagnose-rankings.sh /tmp/ranking-diagnostics --offline
```

To diagnose one cohort:

```sh
python -m parsimony.diagnostics examples/live-go/score-panel.json \
  examples/live-go/*-*.jsonl* --output /tmp/live-go-diagnostics.json
```

Use the exact cohort input patterns in `scripts/diagnose-rankings.sh`; some directories also contain task-population JSONL files that are not measurement records. JSON reports record input basenames and SHA256 hashes (not temporary directories), so identical inputs reproduce identical reports. No timestamps or random sampling are used.

See [method](../../docs/method.md#website-ranking-same-task-net-ratio-v1) for the metric specification. The checks do not resolve selection bias, missing-measurement bias, uncertainty in upstream outcomes, or different harness/retry protocols. They are sensitivity evidence, not benchmark certification.
