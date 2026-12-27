#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONPATH="$(pwd)/src"
export PYTHONHASHSEED=0
export PYTHONSAFEPATH=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
sha256sum -c ref/input.sha256
diag() {
 u=$1
 python3 src/blocks.py "input/diag-y$u.jsonl" "$work/block$u.jsonl" "$u" >"$work/block$u.log"
 python3 src/fullsupportall.py "$work/block$u.jsonl" "$work/final$u.jsonl" "$u" >"$work/final$u.log"
 tail -1 "$work/block$u.log"
 tail -1 "$work/final$u.log"
}
structural() {
 python3 src/single.py >"$work/single.txt"
 python3 src/liftline.py "$work/liftline.jsonl" >"$work/liftline.txt"
 python3 src/lifttables.py "$work/liftline.jsonl" "$work/lifttables.jsonl" >"$work/lifttables.txt"
 python3 src/isotables.py "$work/lifttables.jsonl" "$work/liftiso.jsonl" >"$work/liftiso.txt"
 python3 src/singular.py "$work/singular.jsonl" >"$work/singular.txt"
 python3 src/curvepilot.py "$work/liftiso.jsonl" "$work/curvepilot.jsonl" >"$work/curvepilot.txt"
 python3 src/audits.py "$work/singular.jsonl" >"$work/audits.txt"
 python3 src/projection_control.py >"$work/projection_control.txt"
 python3 src/polefilter.py "$work/lifttables.jsonl" "$work/liftpole.jsonl" >"$work/liftpole.log"
 python3 src/poleblocks.py "$work/liftiso.jsonl" "$work/poleblocks.jsonl" >"$work/poleblocks.log"
 python3 src/six.py input/nr23-r15.txt "$work/nr23-15.jsonl" >"$work/nr23-15.log"
 python3 src/six.py input/nr23-r14.txt "$work/nr23-14.jsonl" >"$work/nr23-14.log"
 python3 src/sixdual.py "$work/nr23-15.jsonl" "$work/nr23-sixdual.jsonl" >"$work/sixdual.txt"
}
# two simultaneous jobs, never three. Each job is single-thread Python.
diag 1 & p=$!
diag 2 & q=$!
wait "$p"
wait "$q"
diag 3 & p=$!
structural & q=$!
wait "$p"
wait "$q"
# Deliberate weakening of the full support test, first model only.
python3 src/simdual.py "$work/block1.jsonl" "$work/weakened.jsonl" 1 1 >"$work/weakened.log"
python3 - "$work/weakened.jsonl" "$work/final1.jsonl" <<'PY'
import sys,json
weak=[x for x in map(json.loads,open(sys.argv[1])) if x['simresult']]
assert len(weak)==1
x=weak[0]
key=lambda t:(t['P'],t['rows'],t['d'],t['e'])
assert not any(key(t)==key(x) for t in map(json.loads,open(sys.argv[2])))
print('intentional weakening (single dual only) detected:',len(x['simresult']),'survivors')
PY
# compare exact reference bytes of all structural and final registers;
# intermediate block registers are compared by independent SHA256 file.
for f in single.txt liftline.jsonl liftline.txt lifttables.jsonl lifttables.txt liftiso.jsonl liftiso.txt curvepilot.jsonl curvepilot.txt singular.jsonl singular.txt audits.txt projection_control.txt liftpole.jsonl poleblocks.jsonl nr23-15.jsonl nr23-14.jsonl nr23-sixdual.jsonl sixdual.txt final1.jsonl final2.jsonl final3.jsonl; do
 cmp "$work/$f" "ref/$f"
 echo "identical $f"
done
root=$(pwd); (cd "$work"; sha256sum -c "$root/ref/blocks.sha256")
echo 'all comparisons successful'
