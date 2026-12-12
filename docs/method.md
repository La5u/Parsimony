# Method and command-line reference

How Parsimony measures a patch, and the commands behind every published number. Start with the [README](../README.md) for the overview.

## How a patch is measured

The parsing and scope details below describe Python. Other language tracks have separate rules; see [language tracks](language-tracks.md).

1. **Correctness gate.** Only attempts listed as resolved in the published results enter the website's solved-footprint comparison. The resolve rate uses the benchmark's full task/attempt population (500 for SWE-bench Verified), not just measured attempts. Parsimony trusts published evaluation and does not revalidate correctness.
2. **Before vs. after.** Each touched implementation file is fetched at the dataset's exact `base_commit`, and the patch is applied in memory with strict position/context validation. Unapplicable patches are recorded as errors, never scored as zero. Network failures are recorded as retryable `fetch_error`.
3. **Coding units.** Each side is parsed with `ast` (docstrings removed) and walked in source order. A unit is one syntactic element: a statement (`if`, `return`, assignment, `def`), an expression (call, attribute access, arithmetic or boolean operation), each comparison, a name or a literal. Each statement block also ends with one `EndBlock` unit, so nesting and moving code into or out of a block count. Punctuation, brackets, commas, load/store markers, comments, formatting and name length are not units: `if x.count(y) > 0: foo(a, b)` is 12 units. Units are unknown (null), never zero, when a file does not parse on both sides (`lexical_files`).
4. **Alignment.** Unit counts come from an exact minimum edit script (Myers diff) over the unit sequence. Rewrites needing more than 500 edits use a line-anchored approximation and are flagged (`approximate_files`).
5. **Footprint.** `net_units = added − deleted`, `churn = added + deleted`. Negative net is genuine shrinking. A renamed name or changed literal is one changed unit; the `structural_churn` diagnostic ignores identifier/literal values. The pre-0.5 metric, normalized lexical tokens (`net_tokens`, `token_churn`), remains a diagnostic. `files_changed` counts implementation files whose normalized code differs.
6. **Scope.** Only `.py` implementation files count. Excluded: test/doc/example/benchmark directories, test filenames, `setup.py`/`conftest.py`, generated files (a header comment in the base commit), protobuf output, migration scripts, vendored and build output. Django's `db/migrations/` and `test/` framework packages count as implementation. Newly added root-level Python files are also excluded as presumed scratch scripts; this heuristic can omit legitimate implementation. Every record lists `touched_files` and `excluded_files`. See `implementation()` and `measure()` in `parsimony/analysis.py` for the exact rules.
7. **Structure (diagnostic).** Full-file AST-node delta and a simple cyclomatic proxy delta (functions/lambdas, branches, loops, handlers, extra boolean operands, comprehension loops/filters, non-default match cases). These are null if either side does not parse.
8. **Human comparison.** The dataset's human `patch` (not `test_patch`) is measured identically. `model_human_ratio` = model churn / human churn, or null when the human churn is zero.

`leaderboard` reports medians (net, churn, human ratio, files, AST and complexity deltas), sample counts and resolve rate, sorted by median net units. `--shared` uses the intersection of resolved **and** analyzable tasks, which avoids task-mix confounding but can favor easy tasks.

## Website ranking: same-task net ratio v1

The website measures **net growth on successful repairs**. The CLI median leaderboard and archived experimental score answer different questions. See [site.py](../parsimony/site.py) for the calculation.

First keep solved, measured, in-scope full-file attempts and average net units within each setup and base task. Then select one reference for the entire board.

- **Human reference** (`human-task-net-ratio-v1`). DeepSWE, the harness comparison, Verified, Multilingual and SWE-Milestone use the measured human fix on each of the setup’s solved tasks. No peer gate applies. A setup without a usable human comparison remains unranked.
- **Peer reference** (`same-task-net-ratio-v1`). When no human ratio is defined on the board, each task needs at least three other eligible setups. The reference is the mean of their per-task means. Remove setups below the minimum or with a nonpositive reference total and recompute until the peer pool stops changing.

Divide the sum of setup means by the sum of reference values. Individual shrinking fixes count. A nonpositive reference total makes the ratio undefined. Larger fixes carry more weight. A human fix is one reference, never an assumed optimum.

A rank needs at least 15 comparable base tasks or half the board’s tasks rounded up, whichever is smaller. Rank uses the active ratio rounded to three decimal places, smallest first, with ties sharing rank. Removing tasks or adding peers can change the comparison. A lower solve rate carries no penalty.

Single-language tables also show mean additions and churn on measured successes alongside net growth. Additions equal (churn + net) / 2. A rewrite adding 1,000 units and deleting 993 grows by only 7 units but touches 1,993. These measures describe patch size. They do not establish readability or quality.

### Conditional 95% ranges

With at least **5 eligible base tasks**, each model's range uses 1,000 bootstrap draws of its task-level pairs, with replacement. The comparison footprints are held fixed, and draws with nonpositive comparison totals are discarded. The displayed range is the 2.5th to 97.5th percentile of the remaining ratios. Below 5 tasks no range is given. A range is not a confidence interval for rank or a guarantee that two models differ.

These ranges cover task resampling conditional on the eligible measurements. They do **not** cover missing-measurement bias, peer-panel selection, within-task attempt variability, repository clustering, differing retry policies or incorrect upstream outcomes. Existing `parsimony.stability` reports concern the archived combined score, not this ranking.

On human-reference boards, parentheses beside ranks show the middle 95% of ranks from 1,000 joint bootstrap draws. Each draw uses the same base-task multiplicities for all ranked setups, stratified by language. The ranked cohort stays fixed. Missing observations contribute neither units nor weight. We omit the ranges if any ranked setup has fewer than five comparable tasks or fewer than 950 draws keep all ratios defined. These ranges express rank uncertainty under task resampling. They do not test pairwise significance.

### Combined boards

Combined boards (metric suffix `-merged-v1`) average each model's per-language ratios, weighted by that model's eligible task count in each usable language (positive comparison total). Raw unit counts are never pooled across languages. Ranges resample tasks within each language. Models absent from a language board are shown as partial and not ranked. Because task eligibility differs by model, language weights can differ too.

### Matched harness comparison

On the front page, choose two harnesses. The [comparison](../parsimony/matched.cjs) matches ranked rows by model identifier and reasoning effort. For each matching setup it intersects solved, measured base tasks with a human reference, computes both ratios on that exact intersection and weights languages by matched task count. Languages with nonpositive reference totals and setups with no usable matches drop out. Each retained setup has equal weight in the final means. Solve rates use all attempts for those same setups, including failures.

The difference is left minus right in multiples of the human reference. The win share counts each matched setup-task pair once, retaining ties in the denominator. The 95% range resamples distinct matched tasks 1,000 times within languages, keeping all setups on each sampled task together. It requires five distinct tasks and at least 950 draws with all retained setups represented. These are exploratory comparisons conditional on observed successes, without multiple-comparison adjustment.

The default pair shares 403 matches over 96 distinct tasks and six settings. Inkling has no successful Vibe patch. Vibe averages 0.821× and mini-SWE-agent 0.961×, a difference of −0.140× (paired 95% range −0.166 to −0.116×). Chart averages below the comparison use each harness’s own visible ranked setups, so they can differ.

### Open-weight view filter

The website can hide proprietary or open-weight rows from the chart and table. Rank, same-task ratios and measurements do not change: hidden models remain in the peer set. Classification is by model developer (`parsimony.site.open_weight`): Alibaba, DeepSeek, Meta, MiniMax, Mistral AI, Moonshot AI, Xiaomi and Z.ai count as open-weight, plus gpt-oss; Anthropic, Google, OpenAI (other than gpt-oss) and xAI count as proprietary. API-only lines from open-weight developers are proprietary: Meta's Muse Spark (not Muse Spark Open), Qwen Plus and hosted Qwen Flash (not Flash-Next). Qwen Max, whose weight status sources dispute, and unknown developers appear only in the all-models view. `?weights=open` and `?weights=closed` restore the view. The control is omitted when a board has only one class.

### Pairwise matched-task view

Language boards offer **On tasks both solved**: two models' mean net units on the intersection of their solved, measured, full-file, in-scope base tasks. DeepSWE's repeated attempts are averaged first. The ratio is a ratio of sums when the second model's total is positive. This view uses no peer gate. The combined harness comparison above instead matches settings across languages. `?a=` and `?b=` (agent identifiers) restore the pair. Rank is unchanged. This is the same comparison the [offline diagnostics](../examples/ranking-diagnostics/README.md) record as matched pairs.

### Offline ranking diagnostics

[Published diagnostics](../examples/ranking-diagnostics/README.md) use the active reference on each single-language board. They report the impact of removing each task and repository, pairwise matched-task means, denominator concentration and missing-success coverage. Peer boards also drop each peer in turn. Omission ranges describe sensitivity and carry no confidence level.

[Combined-board reports](../examples/ranking-diagnostics/README.md#combined-boards) verify the original ratios, ranks and eligibility, then remove a repository from every language together. Each omission recomputes task counts, positive reference totals and language weights using the original minimum task count. The metric comparison reranks setups on net units, additions, churn, net tokens and complexity change. It reports both the intersection across all five metrics and each metric’s intersection with net units.

[Harness effects](../examples/ranking-diagnostics/harness-effects.md) compares one change at a time on tasks with complete model and effort combinations. A separate additive fit checks which differences predict variation within tasks in held-out repositories. These analyses use successful measurements only and leave the site ranking unchanged.

```sh
scripts/diagnose-rankings.sh /tmp/ranking-diagnostics --offline
# Omit --offline to also download the checksum-bound DeepSWE Go scalars and diagnose the Go board and combined DeepSWE model board.
```

JSON reports include exact input hashes, unavailable perturbations and top influences; Markdown summaries show coverage and rank-sensitivity ranges. No target code is fetched or run. Harness/retry differences remain source-reported limitations, not inferred corrections.

## Command line

Python 3.12+, **no runtime dependencies for Python analysis**. Optional tracks: JavaScript/TypeScript use Node.js and the official TypeScript parser (`npm ci` installs the pinned `typescript`), Go uses `pip install '.[languages]'` (the current checksum-pinned grammar builds from source, requiring a C compiler and Python development headers); see [language tracks](language-tracks.md) for pinned parsers, scope and reproducible commands. Analyzer 0.8 introduced a versioned Go grammar/EOF fix and 0.9 rejects malformed hunk headers and duplicate file sections instead of skipping or double-counting them; published historical cohorts keep their recorded analyzer identities. Run from this checkout (`pip install -e .` is optional). Measurements depend on the interpreter's tokenizer, so use one pinned Python version for anything you compare.

```sh
# Metadata, base commits and human patches for all 500 Verified tasks.
python -m parsimony dataset --output verified.jsonl

# Analyze five successful tasks per submission (alphabetical, NOT a representative sample).
python -m parsimony analyze \
  20250522_sweagent_claude-4-sonnet-20250514 \
  20250225_sweagent_claude-3-7-sonnet \
  --dataset verified.jsonl --limit 5 --output results.jsonl

# Compare only tasks solved AND analyzed by every selected agent.
python -m parsimony leaderboard results.jsonl --shared > leaderboard.json

python -m unittest discover -s tests -v
```

Useful `analyze` options:

- `--limit N` only limits analysis attempts. It never changes the resolve-rate denominator.
- `--task TASK_ID` (repeatable) analyzes a chosen cohort while keeping all 500 records.
- `--include-failed` also measures explicitly failed patches (see [failed patches](#failed-patches)).
- `--resume` appends missing records to an interrupted full single-submission run and retries `fetch_error` records. It verifies agent, results hash, ref and analyzer/Python versions first.
- `--patch-only` gives hunk-only estimates without fetching sources. These are a separate, less reliable mode that is never pooled with full-file results.

Output has one record per agent/task, including failures, unavailable analyses and skipped tasks. `leaderboard` rejects duplicate agent/task records. `--agent NAME` selects agents.

## Beta release tooling: frozen population and coverage

Freeze the task population **before** looking at candidate scores:

```sh
# Commit analyzer changes first; freeze requires a clean checkout unless --analyzer-commit is given.
python -m parsimony.release freeze verified.jsonl --name verified-500-beta-v1 --output population.json
python -m parsimony analyze SUBMISSION --dataset verified.jsonl --ref EXPERIMENTS_COMMIT \
  --include-failed --output all-results.jsonl
python -m parsimony.release audit population.json all-results.jsonl \
  --dataset verified.jsonl --output coverage.json
```

The manifest pins dataset bytes, task IDs/base commits, Python version and analyzer commit. `audit` checks records against it: population, duplicates, base commits, resolve totals and the `analyzer_commit` every record carries since 0.4.0. It reports coverage, statuses, exclusions, zero-footprint, value-only, out-of-scope, lexical and approximate records. This is **coverage reporting, not authenticity certification**. An official score additionally needs a preregistered, deduplicated successful-reference panel covering every frozen task.

## Artifacts, failed patches and caching

**Legacy layout.** Predictions come from the public `swe-bench-submissions` S3 bucket (`verified/<submission>/all_preds.jsonl`), and `results/results.json` from [SWE-bench/experiments](https://github.com/SWE-bench/experiments/tree/main/evaluation/verified) on GitHub. **Current mini-SWE-agent layout** (used on 404): `per_instance_details.json` supplies per-task booleans, and patches come from `logs/<task>/patch.diff` via `metadata.yaml`. Unsupported layouts fail explicitly. For custom or local artifacts, write a JSON manifest:

```json
{"agent": "unique-agent-name", "submission_url": "https://example.org/submission",
 "prediction_url": "all_preds.jsonl", "results_url": "results.json"}
```

```sh
python -m parsimony analyze --manifest submission.json --dataset verified.jsonl --output results.jsonl
```

### Failed patches

Mere absence from `resolved` is never treated as failure. With `--include-failed`, failures must come from explicit evidence:

- The current layout uses `resolved: false` per instance.
- Legacy submissions (whose `results.json` has no failure list) use per-task `logs/<task>/report.json` with `resolved: false` and an applied patch.

Missing logs or reports remain unknown, and a warning is printed when a submission publishes no explicit failures.

### Provenance and caching

`--ref COMMIT` pins GitHub results (S3 is not versioned by it). Records keep SHA256 hashes of predictions, results and each patch, artifact URLs, base commit, reference patch hash, analyzer version/commit/source hash and Python version. Downloads are cached atomically by URL under `.parsimony-cache/` (`--cache PATH` goes *before* the subcommand). Cached URLs are never refreshed, so use a new cache for mutable upstream changes. Keep the metadata JSONL and cache alongside results for reproducibility. To share exactly the bytes a result set depends on, pack a verified snapshot:

```sh
python -m parsimony.snapshot create examples/beta-500-v4/*-results.jsonl* --output cache-v4.tar.gz
python -m parsimony.snapshot restore cache-v4.tar.gz --cache .parsimony-cache  # checks every SHA256 first
```

## Archived experimental score (80% net / 20% churn; not the website default)

See [the scoring specification](archive/scoring.md). Per-task percentiles against a frozen reference panel are blended 80/20 and averaged with equal task weights. Successes score 1 to 100. Explicitly failed attempts get a bounded nonpositive growth/churn penalty down to −25. Missing measurements, unknown outcomes and **out-of-scope successes** (every touched file excluded) produce bounds, not invented scores.

```sh
python -m parsimony.scoring score examples/ten-model-score-panel.json \
  examples/ten-model-results.jsonl --output /tmp/parsimony-scores.json
python -m parsimony.sensitivity examples/ten-model-score-panel.json \
  examples/ten-model-results.jsonl --output /tmp/sensitivity.json
```

`sensitivity` runs a paired-task bootstrap and a grid over net weight, failure cap and a `net_floor=0` anti-deletion variant. It covers neither panel composition nor task-selection bias.

## Limits

See the [repository audit and release-readiness review](archive/repository-audit.md) for engineering fixes, validation commands and outstanding release gates, and the [browser/accessibility audit](archive/site-audit.md) for tested behavior and remaining gaps. These audits are not independent benchmark certification or an accessibility-conformance claim.

**Code footprint is not technical debt.** Small code can be cryptic, incorrect beyond the benchmark tests, insecure or hard to maintain. Larger changes may add valuable validation. Human patches are a baseline, not an optimum. Net-weighted scores reward deletion, and SWE-bench tests do not protect untested code, so check the `net_floor` sensitivity variant.

The existing Python boards measure Python only. Optional [JavaScript/TypeScript and Go tracks](language-tracks.md) (introduced in analyzer 0.6.0; JavaScript/TypeScript moved to the official TypeScript parser in 0.7.0, Go to a versioned corrected grammar/EOF policy in 0.8.0) are kept separate from Python and each other; raw counts are not cross-language comparable. Scope is unified text diffs only: binary/rename-only diffs, quoted paths, malformed hunk headers and repeated sections for one implementation file are unsupported (recorded as errors, never scored). There is no call-graph, runtime, maintainability or behavioral-equivalence modeling. Path and generated-file filters are heuristic. Interpreter tokenizer/AST changes (notably f-strings) change results. Coding units measure size and nesting, not readability: a test-specific hardcoded branch can cost fewer units than a general fix.
