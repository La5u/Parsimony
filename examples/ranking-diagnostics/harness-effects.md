# How much does the harness matter?

## Changing one factor at a time

Only DeepSeek V4.1 Flash and GLM-5.3 Flash ran at both low and high reasoning effort. Keep a harness on a task only when all four settings have successful measured repairs. Keep tasks with at least two such harnesses. This leaves 4,768 task–setup means over 84 tasks in 70 repositories.

For each switch, hold the other two factors fixed. Take the absolute difference divided by the mean of the two absolute footprints (zero for two zeros). Average over all pairs and settings within a task, then weight tasks equally. A 10% gap describes distance, without implying either side is larger. The last column removes each repository in turn and gives the range of harness gap minus model gap, in percentage points.

| Footprint | Harness gap | Model gap | Effort gap | Tasks with larger harness gap | Omission range (pp) |
|---|---:|---:|---:|---:|---:|
| Net units | 12.53% | 14.55% | 12.33% | 27/84 | -2.19 to -1.73 |
| Units added | 12.09% | 14.05% | 11.90% | 26/84 | -2.12 to -1.69 |
| Churn | 12.26% | 14.21% | 12.14% | 25/84 | -2.12 to -1.72 |
| Net tokens | 12.53% | 14.62% | 12.37% | 27/84 | -2.24 to -1.79 |
| Complexity change | 14.58% | 16.64% | 14.01% | 23/84 | -2.21 to -1.80 |

## Which differences carry over to another repository?

All 5 models and 20 harnesses contribute 21,746 successful, in-scope full-file measurements, pooled into 10,616 equally weighted task–setup means on 103 tasks in 85 repositories. This includes sparse configurations. Both analyses use the same five scalars and never impute failures or missing patches.

Transform each cell mean with sign(x) × log(1 + |x|) to limit the influence of large patches. Task share is the fraction of variation within languages accounted for by task means. The other columns use the **remaining within-task variation** as denominator.

Fit additive least squares with task, model and harness indicators and a separate high–low contrast for each model tested at both efforts. Center predictors and outcomes within each task. For each repository, fit on all others and score the held-out within-task differences. Full R² compares pooled squared error against predicting no differences within a task. Each factor column gives the loss in R² when omitted and refitted, in percentage points. Contributions can overlap or be negative and need not sum to full R².

| Footprint | Task share | Full R² | Harness (pp) | Model (pp) | Effort (pp) |
|---|---:|---:|---:|---:|---:|
| Net units | 88.85% | 11.42% | 1.61 | 9.09 | 0.61 |
| Units added | 92.05% | 19.76% | 2.76 | 15.29 | 1.50 |
| Churn | 91.38% | 19.92% | 2.66 | 15.38 | 1.68 |
| Net tokens | 91.73% | 15.53% | 2.33 | 12.07 | 0.97 |
| Complexity change | 90.62% | 18.58% | 2.91 | 14.59 | 0.84 |

## Limits

The first analysis favors tasks solved across many settings and covers a single model pair. The second includes single-effort models whose model and effort effects cannot be separated. Run variability and interactions can increase pairwise gaps without yielding stable additive effects. Selection on success, missing measurements and differences in solve rate preclude causal claims. Omission ranges are sensitivity checks, not confidence intervals.

[Machine-readable results and input hashes](harness-effects.json)
