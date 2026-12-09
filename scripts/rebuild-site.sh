#!/usr/bin/env bash
# Rebuild the website pages from frozen data. No patch analysis, no model calls.
#
#   scripts/rebuild-site.sh [OUT_DIR] [--offline]
#
# OUT_DIR defaults to site/. The Go page needs a checksum-bound scalar asset that is downloaded
# from a GitHub release; --offline skips that page and the all-languages DeepSWE page (models.html) built from it,
# and likewise the harness comparison's Go and all-languages pages (harnesses-go.html and the front page, index.html). After rebuilding into site/, `git status`
# should show no changes unless the template, site.py or data changed.
set -euo pipefail
cd "$(dirname "$0")/.."

OUT=site OFFLINE=0
for arg in "$@"; do
  case "$arg" in
    --offline) OFFLINE=1 ;;
    *) OUT=$arg ;;
  esac
done
mkdir -p "$OUT"

NAV=(--nav 'Harness comparison|All languages=index.html' --nav 'Harness comparison|Python=harnesses-python.html'
     --nav 'Harness comparison|JavaScript=harnesses-javascript.html' --nav 'Harness comparison|TypeScript=harnesses-typescript.html'
     --nav 'Harness comparison|Go=harnesses-go.html'
     --nav 'DeepSWE, all languages=models.html' --nav 'DeepSWE Python=python.html' --nav 'DeepSWE JavaScript=javascript.html'
     --nav 'DeepSWE TypeScript=typescript.html' --nav 'DeepSWE Go=go.html' --nav 'SWE-bench Verified=verified.html' --nav 'Live Python=live.html'
     --nav 'Live JavaScript=live-javascript.html' --nav 'Live TypeScript=live-typescript.html' --nav 'Live Go=live-go.html' --nav 'SWEeper PHP=sweeper-php.html'
     --nav 'SWE-Milestone, features=swe-milestone.html' --nav 'PolyBench Python=polybench-python.html'
     --nav 'Multilingual|Go=multilingual-go.html' --nav 'Multilingual|JavaScript=multilingual-javascript.html'
     --nav 'Multilingual|TypeScript=multilingual-typescript.html' --nav 'Multilingual|PHP=multilingual-php.html')
AA=examples/external/artificial-analysis-2026-10-22.json
# Newer Intelligence Index version (v5.0), shown as an extra axis until it has scored most models.
AA_LATEST=examples/external/artificial-analysis-2026-11-08.json

LANGS=(python javascript typescript)
if [ "$OFFLINE" = 0 ]; then
  GO=$(mktemp -d)
  python examples/benchmark-discovery/fetch-go-v2-release.py --output "$GO"
  # DeepSWE release 1.0 runs are committed beside the checksum-bound v1.1 asset, never inside it.
  cp examples/deepswe-go-v2/release-1.0/*.jsonl* "$GO/"
  # Decompressed over the asset's own sensitivity.json, which this replaces.
  python -c 'import sys; from parsimony import storage; sys.stdout.buffer.write(storage.read_bytes(sys.argv[1]))' \
    examples/deepswe-go-v2/release-1.0/sensitivity.json > "$GO/sensitivity.json"
  LANGS+=(go)
else
  printf '%s\n' 'Offline rebuild: skipping DeepSWE go.html and models.html (and the harness comparison harnesses-go.html and index.html); existing copies are left unchanged, and missing copies are not created.' >&2
fi

for lang in "${LANGS[@]}"; do
  E=examples/deepswe-$lang PAGE=$lang EXTRA=()
  [ "$lang" = python ] && EXTRA=(--self-run examples/self-run/results/*.jsonl*)
  [ "$lang" = go ] && E=$GO EXTRA=(--sensitivity-report examples/deepswe-go-v2/release-1.0/sensitivity.md)
  python -m parsimony.site "$E/score-panel.json" "$E/"*.jsonl* --sensitivity "$E/sensitivity.json" \
    --benchmark deepswe "${NAV[@]}" --output "$OUT/$PAGE.html" --external "$AA" --external-latest "$AA_LATEST" "${EXTRA[@]}"
done

if [ "$OFFLINE" = 0 ]; then
  # Same-task ratios of the four DeepSWE language boards combined; raw units are never pooled.
  python -m parsimony.site --merge python=examples/deepswe-python --merge javascript=examples/deepswe-javascript \
    --merge typescript=examples/deepswe-typescript --merge go="$GO" --benchmark deepswe "${NAV[@]}" \
    --output "$OUT/models.html" --external "$AA" --external-latest "$AA_LATEST" --self-run examples/self-run/results/*.jsonl*
fi

V=examples/mini-swe-agent-500
python -m parsimony.site "$V/score-panel.json" "$V/"*.jsonl* --sensitivity "$V/sensitivity-35.json" \
  --benchmark verified "${NAV[@]}" --output "$OUT/verified.html" \
  --external examples/external/artificial-analysis-2026-10-22-verified.json \
  --external-latest examples/external/artificial-analysis-2026-11-08-verified.json

L=examples/live-python
DATA=$L/site-data.json
[ "$OUT" = site ] || DATA=$OUT/live-data.json  # tests require the committed copy to match site/live.html
# Runs that read their task's upstream fix are in $L/withheld/ and off the board (README).
python -m parsimony.site "$L/score-panel.json" "$L/gpt-5.6-sol.jsonl" \
  "$L/claude-opus-4.8.jsonl" "$L/gpt-5.5-agav.jsonl" --sensitivity "$L/stability.json" --benchmark live \
  "${NAV[@]}" --output "$OUT/live.html" --data "$DATA"

S=examples/sweeper-php
python -m parsimony.site "$S/score-panel.json" "$S/"sweeper-*.jsonl* --sensitivity "$S/stability.json" \
  --benchmark sweeper "${NAV[@]}" --output "$OUT/sweeper-php.html"

P=examples/polybench-python
python -m parsimony.site "$P/score-panel.json" "$P/"polybench-*.jsonl* --sensitivity "$P/stability.json" \
  --benchmark polybench "${NAV[@]}" --output "$OUT/polybench-python.html"

for lang in javascript typescript go; do
  M=examples/live-$lang
  python -m parsimony.site "$M/score-panel.json" "$M/"*-*.jsonl* --sensitivity "$M/stability.json" \
    --benchmark live-multilang "${NAV[@]}" --output "$OUT/live-$lang.html"
done

# SWE-bench Multilingual: 14 mini-SWE-agent runs plus 3 Rusta runs, one board per supported track.
ML_LANGS=(javascript typescript php)
[ "$OFFLINE" = 0 ] && ML_LANGS+=(go)
for lang in "${ML_LANGS[@]}"; do
  M=examples/multilingual-$lang
  python -m parsimony.site "$M/score-panel.json" "$M/"*_*.jsonl* "$M/"rusta-*.jsonl* --sensitivity "$M/stability.json" \
    --benchmark multilingual "${NAV[@]}" --output "$OUT/multilingual-$lang.html"
done

# SWE-Milestone feature work: Go, TypeScript and Python boards combined by same-task ratios, as on models.html.
python -m parsimony.site --merge go=examples/swe-milestone-go --merge typescript=examples/swe-milestone-typescript \
  --merge python=examples/swe-milestone-python --benchmark milestone "${NAV[@]}" --output "$OUT/swe-milestone.html"

# Harness Leaderboard: the same two models in ten harnesses (OpenCode 1.19 and 2.2 counted separately) on the DeepSWE tasks. Its own boards, never pooled
# with the DeepSWE pages above; Go needs the languages extra like the DeepSWE Go page.
HLB_LANGS=(python javascript typescript)
[ "$OFFLINE" = 0 ] && HLB_LANGS+=(go)
for lang in "${HLB_LANGS[@]}"; do
  H=examples/hlb-deepswe-$lang
  python -m parsimony.site "$H/score-panel.json" "$H/"*_*.jsonl* --sensitivity "$H/sensitivity.json" \
    --benchmark hlb "${NAV[@]}" --output "$OUT/harnesses-$lang.html"
done
if [ "$OFFLINE" = 0 ]; then
  python -m parsimony.site --merge python=examples/hlb-deepswe-python --merge javascript=examples/hlb-deepswe-javascript \
    --merge typescript=examples/hlb-deepswe-typescript --merge go=examples/hlb-deepswe-go --benchmark hlb "${NAV[@]}" \
    --output "$OUT/index.html"
fi

# Ranking diagnostics come from the same scalars; rebuild them with the pages so the two never drift apart.
if [ "$OUT" = site ]; then
  if [ "$OFFLINE" = 1 ]; then scripts/diagnose-rankings.sh --offline; else scripts/diagnose-rankings.sh; fi
fi
