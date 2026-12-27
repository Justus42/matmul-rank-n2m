#!/bin/sh
set -eu
export LC_ALL=C PYTHONSAFEPATH=1
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
cd "$TMP"
ln -s "$ROOT/input-cuts.txt" input-cuts.txt
c++ -std=c++17 -O3 "$ROOT/src/symcut.cpp" -o symcut
./symcut input-cuts.txt 1 > result.txt 2> result.log
cmp result.txt "$ROOT/ref/result.txt"
cmp result.log "$ROOT/ref/result.log"
python3 -I "$ROOT/src/independent.py" > independent.txt
cmp independent.txt "$ROOT/ref/independent.txt"
python3 -I "$ROOT/src/orbitcheck.py" result.txt > orbitcheck.txt
cmp orbitcheck.txt "$ROOT/ref/orbitcheck.txt"
python3 - <<'PY'
from pathlib import Path
L=[l.split() for l in Path('result.txt').read_text().splitlines()]
reps=[x for x in L if x[0]=='representative']; orbit=[x for x in L if x[0]=='orbit']; calc=[x for x in L if x[0]=='case']
assert len(reps)==len(calc)==48 and len(orbit)==224
assert {x[1] for x in reps}=={x[1] for x in calc}
assert all(x[x.index('pass')+1]=='0' and x[x.index('CAP')+1]=='0' for x in calc)
print('272 -> 48 -> 0; CAP 0')
PY
cat result.log independent.txt orbitcheck.txt
echo 'Reference comparisons OK'
