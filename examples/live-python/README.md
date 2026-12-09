# SWE-bench Live Lite — Python

Website: **[parsimony.lasu.dev/live.html](https://parsimony.lasu.dev/live.html)**.
One published board, using the same layout as the other benchmarks; no preview
page or alternative solved-only ranking.

> **Withheld runs (2026-11-08).** Two configurations are off the board because their agents
> read the task's own upstream fix (the "oracle"): **Claude Opus 5.5 (xhigh) · AiWork.Code**,
> which SWE-bench-Live merged on 2026-10-30 and then withdrew on 2026-11-03 as
> oracle-contaminated ([revert PR #73](https://github.com/SWE-bench-Live/submission/pull/73)),
> and **DeepSeek V4.1 Flash · TianxiCode 0.1.423**, still merged upstream, whose own trajectories
> fetch the task's upstream pull request in 128 of 300 tasks (101 of them reported solved), the
> same behaviour upstream rejected in its JavaScript/TypeScript run. A copied fix measures the
> human's footprint, not the model's. Their records stay in [`withheld/`](withheld/) with
> unchanged hashes; the sections below describe them as they were published. In 2 of the 14
> sample trajectories that **GPT-5.6 Sol · Slingshot 3.4.0** publishes, it fetches the task's own
> pull request too; its other trajectories are not public, so it stays, with a notice.
> Claude Opus 4.8 · AiWork.Code (GitHub blocked) fetched no task pull request in any of its 300
> trajectories. Audit: [`../benchmark-discovery/oracle-audit-2026-11-08.json`](../benchmark-discovery/oracle-audit-2026-11-08.json).
>
> With three configurations left, no task has the three other solvers the same-task ratio
> needs, so the board lists the plain means unranked until a fourth clean run arrives.

> **Open-network run (withheld since 2026-11-08).** Claude Opus 5.5 (xhigh) · AiWork.Code ran with **open network
> access**: its submission README says the agent could search the web and read the
> project's upstream repository, issues, pull requests and commits, and adapt an upstream
> fix (an in-container probe recorded `github = OPEN`). The same harness's Claude Opus 4.8
> run on this board ran with GitHub blocked. Its Solved rate and footprint may reflect
> copied upstream fixes, so it is not a like-for-like comparison with the other rows. It
> is labelled `(open network)` on the website, and the board notice says so.
> It also comes from an **unmerged** pull request
> ([SWE-bench-Live/submission#60](https://github.com/SWE-bench-Live/submission/pull/60)),
> pinned at its head commit `36022565d01a5f828d65e7ef9a541d056c579beb` (fork
> `x4vierli/submission`); the benchmark maintainers have not accepted it.

## Fixed population and configurations

All **300** tasks in the immutable Lite candidate file are retained, independently
of candidate success, reference availability, or footprint measurement coverage.
`population.jsonl` contains only task IDs, repositories, full base commits and
language, not issue text, gold code or tests. Its frozen manifest binds those
bytes and the underlying HF provenance.

| Source-declared model + agent | Upstream solved / 300 | Eligible footprints / 300 |
|---|---:|---:|
| DeepSeek V4.1 Flash / TianxiCode 0.1.423 | 204 | 287 (202 successful, 85 failed) |
| GPT-5.6 Sol / Slingshot 3.4.0 | 211 | 288 (205 successful, 83 failed) |
| Claude Opus 4.8 / AiWork.Code | 102 | 276 (102 successful, 174 failed) |
| GPT-5.5 / agav0.2.0-beta.2 | 186 | 262 (185 successful, 77 failed) |
| Claude Opus 5.5 (xhigh) / AiWork.Code, open network, unmerged PR | 215 | 287 (213 successful, 74 failed) |

The unchanged static measurements were made from clean analyzer commit
`de633004011e1b6c8dda81d234baefc024a88b75`, analyzer **0.6.0-beta**, Python
**3.14.7**, source SHA-256
`b2b45c86d1cb6ea6b035e697f7191ceaa00bf071f84eb47d1302ab7f2ac21b44`.
The JSONLs are byte-for-byte copies of the archived external measurements. No
record is relabelled to the newer scoring/site implementation commit.

## Current website: same-task ranking

As on the website: a model's net units added on the tasks it solved, divided by what the other ranked models added on those same tasks (0.8× = 20% less code). Only tasks solved by at least 3 other models count (*Tasks*); there is no 95% range below 5 tasks. This ranks the smallest measured footprint, not the best coding model.

| Rank | Model | Vs. others, same tasks | 95% range | Tasks | Net units, solved (mean) | Net units, all measured (mean) | Solved | Measured |
|---:|---|---:|---|---:|---:|---:|---:|---:|
| — | GPT-5.5 · agav 0.2.0-beta.2 | — | — | — | +57.5 | +50.4 | 62.0% | 185/186 |
| — | Claude Opus 4.8 · AiWork.Code | — | — | — | +58.6 | +54.0 | 34.0% | 102/102 |
| — | GPT-5.6 Sol · Slingshot 3.4.0 | — | — | — | +68.2 | +58.1 | 70.3% | 205/211 |

Since 2026-11-08 the board has three configurations, so no model has the three other solvers per task that a same-task ratio needs, and the table above lists plain means only. (With five configurations, from 2026-10-27 to 2026-11-08, ratios were 0.84× agav, 0.89× TianxiCode, 0.96× Sol · Slingshot, 0.98× Opus 4.8 and 1.33× Opus 5.5.) The figures below are from the five-configuration board. The all-measured mean includes 85 DeepSeek failures, 83 Slingshot failures, 174 Opus 4.8 AiWork failures, 77 agav failures and 74 Opus 5.5 AiWork failures. Upstream Solved % is separate context. Eligible/population coverage is 287/300, 288/300, 276/300, 262/300 and 287/300. Claude Opus 5.5 / AiWork has mean net units **68.25087108013938** across eligible attempts and **77.45539906103286** over eligible solved attempts; its 295 completed analyses include 8 excluded-only attempts (2 successes, 6 failures), and its 5 empty-patch records have unknown correctness, not failures. GPT-5.5 / agav has mean net units **50.38549618320611** across eligible attempts and **57.52972972972973** over eligible solved attempts only. Its 271 completed full-file analyses (`analysis_status=ok`) include 9 excluded-only attempts (1 success, 8 failures), which are not ranking inputs: successful analysis does not guarantee an in-scope footprint. The 29 empty-patch-only records have unknown correctness and no footprint metrics. Missing footprints are never zero; models without measurements are unranked. Equal values tie.

Passing references and their absence do not restrict footprint data. Task views
show all recorded tasks and their actual net changes when eligible. The 80/20
score calculations and uncertainty below remain archived optional diagnostics,
not the website's ranking inputs. Raw records and source-reported outcomes are
unchanged.

## Archived all-task combined-score bounds

The frozen pool contains **509 passing reference measurements on 238 tasks**.
The other **62 tasks remain in the denominator**, rather than becoming a
success-derived subset or invented zero contributions.

The point formulas are exactly `parsimony-80-20-v0.5`: 80% net / 20% churn,
success credit 1–100 and failed-attempt penalty −25–0. This panel opts into
`full-population-uncalibrated-bounds-v1`: when calibration is absent, an otherwise
eligible published success has bounds **[1, 100]**, an explicit failure
**[−25, 0]**. Unknown correctness has **[−25, 100]**. Missing/out-of-scope footprints
retain the existing outcome-conditioned bounds. These enclose every admissible
unchanged score; they do not create metrics, references or point estimates.

Thus every configuration has **300 contributions** and a bounded overall Score.
Archived score diagnostics order by score-bound midpoint; the website's default
ordering is the same-task ratio of net units (see the table above), not the archived score.
**There is no fabricated point score.** Known in-scope passing and failed
footprints both contribute to the displayed net units, including measured
failures whose reference calibration is missing.

Rank ranges use conservative lower/upper rank envelopes within **2,000 paired
full-population task resamples**, not just the order of bound midpoints. Both adjacent pairs among the top three
configurations overlap in archived score rank. Bootstrap score CI/graph endpoints remain
computed separately; there is no dedicated CI table column. Removing a reference
model in sensitivity analysis retains all 300 tasks with enlarged uncertainty.
Reference/task membership does not drift with candidate success or UI filtering.

## Reporting scope and limitations

This release publishes **independently computed numerical measurements and
integrity/provenance metadata**, not model patches, target code, prompts,
trajectories, test output or training corpora. It does not grant rights to those
underlying artifacts. Public dataset/harness licence declarations do not relicense
embedded target source or other users' model outputs. No provider/customer output
assignment or model-weight licence is treated as a grant to Parsimony.

The reporting decision is limited to attributed numerical facts, not a blanket
legal clearance. We made no model/API evaluations, contacts, paid requests or
claims of consent. Plain model/agent names identify the reported configurations;
they do not imply provider, submitter or benchmark endorsement.

All models are **source-declared**, all pass/fail labels **source-reported**.
This is a model + agent comparison, not a controlled model-only experiment.
Historical HF evaluator inputs, image digests and protocol compliance are not
independently certified. Before-file blob-prefix/hunk matches corroborate touched
files, not entire historical checkouts. Failed/empty/error/incomplete states remain
distinct and missing data do not become zero-footprint failures.

Specific caveats retained from the source review:

- DeepSeek: full 300-task patch/metadata/report agreement; routing alias does not
  authenticate the provider backend. Grading retries are not extra model attempts.
- Slingshot: generic prediction model labels, sampled operational provenance,
  persistent memory/live clones and future-commit inspection concerns. Do not
  certify its adherence to the benchmark container protocol.
- AiWork: adaptive reasoning effort, submitted-patch transformations and grader
  errors/empty-only outcome. Do not label this a constant-xhigh run or independently
  certify absence of future-fix contamination.
- Opus 5.5 AiWork (`submissions/lite/aiwork-code/20261021-opus-5-5-xhigh`): **open
  network** (see the note at the top) and an **unmerged** pull request pinned at its head
  commit `3602256`; `results.json` is the submitter's own run of the official harness, not
  the maintainers'. All 300 IDs match the population: 215 success, 80 failure, 5 empty
  patches (unknown, not failures). All 295 nonempty patches match old blobs and hunks
  ([preimage audit](../priority-live/claude_opus_5_5.preimages.json.gz)). The submission has
  no separate patch file; `trajs/<id>.md` are event streams whose tool outputs are often
  truncated. 183 of 295 trajectories show exactly the `preds.json` patch in their last diff
  output, 1 in an earlier one, 111 show no complete copy, and none shows a conflicting
  complete final copy, so no task is set aside. 296 trajectories name
  `primary/claude-opus-5-5` with effort `xhigh`; 5 end without a completion event.
  Measured at the board's analyzer identity (clean `de63300` worktree on `PYTHONPATH`, the
  current driver), so it is directly comparable with the other rows; no relabelling.
- agav: GPT-5.5 and agav0.2.0-beta.2 are source-declared labels, not provider
  authentication or independent grading. The 29 empty-patch-only outcomes remain
  unknown, not failed no-ops. The targeted release review does not establish that
  every detailed report was audited or certify historical protocol compliance.

Detailed evidence: [Opus 5.5 AiWork release summary](../benchmark-discovery/aiwork-opus55-release.json)
(from `review-aiwork-opus55-live.py`), [targeted GPT-5.5 / agav review](../../docs/archive/agav-gpt55-live-release-review.md),
[agav discovery metadata](../benchmark-discovery/agav-gpt55-release.json),
[targeted DeepSeek review](../../docs/archive/deepseek-v4.1-live-release-review.md),
[full source/protocol/terms audit](../../docs/archive/priority-live-provenance.md),
[preimage/coverage archive](../priority-live/README.md),
[coverage audit](coverage.json), [sensitivity](stability.md).

## Rebuild offline

The population and panel are frozen; do not overwrite them when adding entrants.
A new reference pool requires a separately named snapshot.

```sh
RECORDS='examples/live-python/withheld/deepseek-v4.1-flash.jsonl examples/live-python/gpt-5.6-sol.jsonl examples/live-python/claude-opus-4.8.jsonl examples/live-python/gpt-5.5-agav.jsonl examples/live-python/withheld/claude-opus-5.5-xhigh.jsonl'
python -m parsimony.scoring score examples/live-python/score-panel.json $RECORDS \
  --output /tmp/live-scores.json
cmp examples/live-python/scores.json /tmp/live-scores.json
python -m parsimony.stability examples/live-python/score-panel.json $RECORDS \
  --output examples/live-python/stability.json
python -m parsimony.site examples/live-python/score-panel.json $RECORDS \
  --benchmark live --sensitivity examples/live-python/stability.json \
  --output site/live.html --data examples/live-python/site-data.json \
  --nav 'DeepSWE, all languages=models.html' --nav 'DeepSWE Python=python.html' --nav 'DeepSWE JavaScript=javascript.html' \
  --nav 'DeepSWE TypeScript=typescript.html' --nav 'DeepSWE Go=go.html' \
  --nav 'SWE-bench Verified=verified.html' --nav 'Live Python=live.html'
```

Re-measure Claude Opus 5.5 (the other four cohorts were measured at `de63300` too; the
raw inventory and cache stay external):

```sh
# a clean detached worktree at de63300 provides the board's analyzer identity; Python 3.14.7
D=$PWD/.scratch/live-ml/opus55
for phase in inventory audit measure; do   # measure needs this checkout committed and clean
  PYTHONPATH=/path/to/worktree-at-de63300 python examples/benchmark-discovery/run-priority-live.py \
    --output-dir $D --phase $phase --cohort claude_opus_5_5
done
zcmp $D/claude_opus_5_5.records.jsonl examples/live-python/withheld/claude-opus-5.5-xhigh.jsonl.gz
PYTHONPATH=. python examples/benchmark-discovery/review-aiwork-opus55-live.py --external-dir $D \
  --output examples/benchmark-discovery/aiwork-opus55-release.json
python -m parsimony.release audit examples/live-python/population-manifest.json $RECORDS \
  --output examples/live-python/coverage.json
```

These commands do arithmetic/rendering only. They do not fetch or execute target
code/tests. Existing DeepSWE/Verified measurement/score data are unchanged, apart
from adding navigation to this separate benchmark/language board.

## TianxiCode version note (checked 2026-10-10)

The DeepSeek V4.1 Flash configuration is labelled **TianxiCode 0.1.423**, from the pinned submission
revision `cba8a6d3197cd53da09f8527cccbc689782302a6`. A later upstream commit
(`055881da712762c7e41b9f967e20ad189e3ddfd3`, 2026-10-07) replaced the submission README with one naming
**v0.1.486**, while `preds.json` and `results.json` stayed byte-identical. The run's own records at the
pinned revision support 0.1.423: `logs/rollout-summary.json` records `"version": "0.1.423"` for all 300
tasks, `logs/environment.md` names 0.1.423, and run timestamps fall on 2026-09-21/22. The new README
describes itself as a static description that "does not change with a re-run", and the same commit
removed `rollout-summary.json` and `environment.md`. The label therefore stays 0.1.423; the version has
not been confirmed by the submitter.
