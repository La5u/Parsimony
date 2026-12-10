"""Freeze the Harness Leaderboard's own per-setup scores (board-scores.json) for the harness comparison's extra axes.

From its published results/index.json: the headline score (macro: mean pass rate over DeepSWE and Terminal-Bench),
and DeepSWE's solved-in-all-3-attempts rate and cost per solved task. Shown as chart axes only; they never set rank.

usage: hlb-board-scores.py INDEX.json OUT.json
"""
import hashlib, json, sys

index_json, out = sys.argv[1:3]
raw = open(index_json, 'rb').read()
index = json.loads(raw)
key = lambda r: f"{r['model'].split('/')[1].lower()}_{r['effort']}_{r['harness']}"
cells = {key(c): c['board'] for c in index['cells'] if c['benchmark'] == 'deep-swe'}
setups = {}
for s in index['setups']:
    board = cells.get(key(s))
    if board is None or s.get('macro') is None:
        continue
    setups[key(s)] = dict(macro=s['macro'], deepswe_pass_all3=board['pass_all3'], deepswe_cost_per_pass=board['cost_per_pass'])
doc = dict(source=f"Harness Leaderboard public board v{index['release']}, results/index.json (sha256 {hashlib.sha256(raw).hexdigest()})",
           release=index['release'], setups=dict(sorted(setups.items())))
with open(out, 'w') as stream:
    json.dump(doc, stream, indent=1, sort_keys=True)
    stream.write('\n')
print(len(setups), 'setups')
