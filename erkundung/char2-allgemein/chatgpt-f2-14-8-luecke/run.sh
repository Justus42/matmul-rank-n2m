#!/bin/sh
set -eu
cd "$(dirname "$0")"
ROOT=$(pwd)
sha256sum -c SHA256SUMS >/dev/null
export PYTHONPATH="$ROOT${PYTHONPATH:+:$PYTHONPATH}"
export PYTHONSAFEPATH=1
# all calculations run in a private temporary directory
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
cp "$ROOT"/*.py "$ROOT"/*.cpp "$ROOT"/*.hpp "$TMP"/
cd "$TMP"
cmpref() { cmp "$1" "$ROOT/ref/$2.txt"; printf '%s: identisch\n' "$2"; }
CXX=${CXX:-c++}
"$CXX" -O3 -std=c++17 phitest.cpp -o phitest
"$CXX" -O3 -std=c++17 full.cpp -o full
"$CXX" -O3 -std=c++17 key.cpp -o key
"$CXX" -O3 -std=c++17 h6ypure.cpp -o h6ypure
python3 h6search.py > h6search.out
cmpref h6search.out h6search
./h6ypure > h6ypure.out
cmpref h6ypure.out h6ypure
python3 normalcheck.py > normalcheck.out
cmpref normalcheck.out normalcheck
python3 counter.py > counter.out
cmpref counter.out counter
./phitest > phitest.out
cmpref phitest.out phitest
python3 phi.py > phi.out
cmpref phi.out phi
# two independent single-threaded jobs; no third concurrent job.
python3 sat8.py > sat8.out & P=$!
python3 fullgen.py 31 40 41 > fullgen.out & Q=$!
wait "$P"
wait "$Q"
cmpref sat8.out sat8
cmpref fullgen.out fullgen
./full 2 0 > full0.out 2> full0.log & P=$!
./full 2 1 > full1.out 2> full1.log & Q=$!
wait "$P"
wait "$Q"
cmpref full0.out full0
cmpref full1.out full1
python3 refine.py > refine.out
cmpref refine.out refine
./key > key.out
cmpref key.out key
./key weak-b > mutant.out
cmpref mutant.out mutant
python3 witness.py > witness.out
cmpref witness.out witness
if grep -q '^PASS' key.out; then echo 'Nichtleerer Endrest' >&2; exit 1; fi
printf '%s\n' 'Referenzvergleich identisch; korrigierter Endrest leer.'
