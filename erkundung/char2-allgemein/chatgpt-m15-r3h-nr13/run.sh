#!/bin/sh
set -eu
export LC_ALL=C PYTHONSAFEPATH=1
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
(cd "$ROOT"; sha256sum -c ref/input.sha256)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
cd "$TMP"
for f in input-cuts.txt input-marks.txt 11-r15-B26.txt 17-r15-B26.txt; do ln -s "$ROOT/$f" "$f"; done
c++ -std=c++17 -O3 "$ROOT/src/symcut.cpp" -o symcut
c++ -std=c++17 -O3 "$ROOT/src/pilot.cpp" -o pilot
./symcut input-cuts.txt 1 > result.txt 2> result.log &
P=$!
./pilot 11 11-r15-B26.txt > optional11.txt 2> optional11.log
./pilot 17 17-r15-B26.txt > optional17.txt 2> optional17.log
wait "$P"
python3 -I "$ROOT/src/coverage.py" > coverage.txt
python3 -I "$ROOT/src/independent.py" > independent.txt
python3 -I "$ROOT/src/orbitcheck.py" result.txt > orbitcheck.txt
python3 -I "$ROOT/src/summary.py" > summary.txt
for f in result.txt result.log optional11.txt optional11.log optional17.txt optional17.log coverage.txt independent.txt orbitcheck.txt summary.txt; do cmp "$f" "$ROOT/ref/$f"; done
cat result.log coverage.txt independent.txt orbitcheck.txt summary.txt optional11.log optional17.log
echo 'REFERENCE_MATCH_OK'
