#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
W=$(mktemp -d)
trap 'rm -rf "$W"' 0 1 2 15
cd "$ROOT"; sha256sum -c ref/input.sha256
mkdir -p "$W/src" "$W/input" "$W/ref"
cp src/*.py src/*.cpp "$W/src/"; cp input/*.jsonl "$W/input/"
cd "$W"
${CXX:-c++} -O3 -std=c++17 src/relations.cpp -o relations
for m in 9 10; do ./relations "$m" > "ref/rel$m.out" 2> "ref/pattern$m.txt"; done
python3 src/relation9.py > ref/relation9.out
python3 src/relation10.py > ref/relation10.out
python3 src/relation_control.py > ref/relation-control.out
python3 src/scalar.py > ref/scalar.out
python3 src/triple.py > ref/triple.out
python3 src/scalar_input.py > ref/scalar-control.in
${CXX:-c++} -O3 -std=c++17 src/scalar_control.cpp -o scalar_control
./scalar_control < ref/scalar-control.in > ref/scalar-control.out
set +e
./scalar_control --false < ref/scalar-control.in > ref/false.out
rc=$?
set -e
[ "$rc" -eq 1 ] || exit 1
python3 src/slots.py > ref/slots.out
python3 src/defect_direct.py > ref/defect-direct.out
python3 src/rank10.py 1 0 > ref/rank10-1-0.out 2>/dev/null
python3 src/rank10.py 0 1 > ref/rank10-0-1.out 2>/dev/null
python3 src/ranklo_fast.py 0 0 > ref/ranklo-fast-0-0.out 2>/dev/null
python3 src/rawlo.py 0 > ref/rawlo-0.out 2>/dev/null
python3 src/rawlofast.py 1 > ref/rawlofast-1.out 2>/dev/null
python3 src/u8.py > ref/u8.out
python3 src/u8raw.py > ref/u8raw.out 2>/dev/null
python3 src/u8joint.py > ref/u8joint.out 2>/dev/null
python3 src/map_control.py > ref/map-control.out
python3 src/final_night.py > ref/final-night.out
# independent rank-nine cross-check with joint width-3/4 quotient equation system
python3 src/qrel_input.py > ref/qrel.in
${CXX:-c++} -O3 -std=c++17 src/qrel.cpp -o qrel
./qrel < ref/qrel.in > ref/qrel.out
for x in ref/*; do cmp "$x" "$ROOT/$x"; done
for x in "$ROOT"/ref/*; do
 case $(basename "$x") in input.sha256|replay.out|replay.time|repo-blobs.txt) continue;; esac
 test -f "ref/$(basename "$x")"
done
cat ref/final-night.out ref/relation-control.out ref/scalar-control.out ref/map-control.out ref/false.out
printf '%s\n' 'All references match; false control exited 1; full run returns 0.'
