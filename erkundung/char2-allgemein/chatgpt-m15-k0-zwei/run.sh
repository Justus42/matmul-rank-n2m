#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$ROOT"
export PYTHONDONTWRITEBYTECODE=1
T=$(mktemp -d "${TMPDIR:-/tmp}/m15-k02.XXXXXX")
trap 'rm -rf "$T"' 0
trap 'exit 1' 1 2 15
CXX=${CXX:-g++}
"$CXX" -O3 -std=c++17 src/twomask.cpp -o "$T/twomask"
"$CXX" -O3 -std=c++17 src/moving_final.cpp -o "$T/moving"
"$CXX" -O3 -std=c++17 src/qmerk_final.cpp -o "$T/qmerk"
"$CXX" -O3 -std=c++17 src/qmerk-original.cpp -o "$T/qorig"
"$T/twomask" ref/models.txt > "$T/twomask.txt" 2> "$T/twomask.sum"
cmp "$T/twomask.txt" ref/twomask.txt
cmp "$T/twomask.sum" ref/twomask.sum
# The moving field has a complete fresh register, split over two processes.
"$T/moving" 0 0 2 > "$T/msamp0.txt" 2> "$T/msamp0.sum" & a=$!
"$T/moving" 0 1 2 > "$T/msamp1.txt" 2> "$T/msamp1.sum" & b=$!
wait "$a"; wait "$b"
for i in 0 1; do cmp "$T/msamp$i.txt" "ref/msamp$i.txt"; cmp "$T/msamp$i.sum" "ref/msamp$i.sum"; done
# Fixed field with two normal directions. Every form-class orbit in each surviving mask.
split -l 45 "$T/twomask.txt" "$T/qinput"
"$T/qmerk" u2 < "$T/qinputaa" > "$T/q0.txt" & a=$!
"$T/qmerk" u2 < "$T/qinputab" > "$T/q1.txt" & b=$!
wait "$a"; wait "$b"
cmp "$T/q0.txt" ref/q0.txt; cmp "$T/q1.txt" ref/q1.txt
[ "$(cat "$T/q0.txt" "$T/q1.txt" | grep -c 'survivors 0')" -eq 90 ]
# Regenerate class orbit counts, independent direct sample checks and counterprobes.
{ head -1 "$T/twomask.txt"; grep '^28 3' "$T/twomask.txt" | head -1; } > "$T/sample-input.txt"
cmp "$T/sample-input.txt" ref/sample-input.txt
"$T/qmerk" cover < "$T/sample-input.txt" > "$T/cover.txt"
cmp "$T/cover.txt" ref/cover.txt
"$T/qmerk" sample 2000 < "$T/sample-input.txt" > "$T/all-samples.txt"
grep '^C ' "$T/all-samples.txt" > "$T/qsamples.txt"
cmp "$T/qsamples.txt" ref/qsamples.txt
"$T/qorig" u2 < ref/fixed-control-model.txt > "$T/no-mask-control.txt"
cmp "$T/no-mask-control.txt" ref/no-mask-control.txt
[ "$(grep -c '^S ' "$T/no-mask-control.txt")" -eq 227 ]
python3 "$ROOT/check.py" > "$T/check.txt"
cmp "$T/check.txt" ref/check.txt
cat "$T/twomask.sum" "$T/msamp0.sum" "$T/msamp1.sum" "$T/cover.txt" "$T/check.txt"
echo "Fixed-field class tests: 346608, no full target spans. Without normal mask: 227 classes of first model survive."
echo 'POSIX reference comparison: OK'
