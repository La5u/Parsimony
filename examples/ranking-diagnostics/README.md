# Same-task ranking diagnostics

These reports check how sensitive the website's single-language rankings are to the tasks and repositories included. Each board uses the **human fix** when any setup has a defined human ratio. Otherwise it uses the **peer mean**. The choice applies to every row, even when a setup lacks a comparable human fix. Only successful, measured, full-file, in-scope repairs contribute to a setup's footprint.

## Reports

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

Combined-language boards and owner-run or contributed configurations are outside this analysis.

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
# All locally committed cohorts, skipping DeepSWE Go:
scripts/diagnose-rankings.sh /tmp/ranking-diagnostics --offline
```

To diagnose one cohort:

```sh
python -m parsimony.diagnostics examples/live-go/score-panel.json \
  examples/live-go/*-*.jsonl* --output /tmp/live-go-diagnostics.json
```

Use the exact cohort input patterns in `scripts/diagnose-rankings.sh`; some directories also contain task-population JSONL files that are not measurement records. JSON reports record input basenames and SHA256 hashes (not temporary directories), so identical inputs reproduce identical reports. No timestamps or random sampling are used.

See [method](../../docs/method.md#website-ranking-same-task-net-ratio-v1) for the metric specification. The checks do not resolve selection bias, missing-measurement bias, uncertainty in upstream outcomes, or different harness/retry protocols. They are sensitivity evidence, not benchmark certification.
