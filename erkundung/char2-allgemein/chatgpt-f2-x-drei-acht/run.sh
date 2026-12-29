#!/bin/sh
set -eu
cd "$(dirname "$0")"
base=$PWD
export PYTHONPATH="$base"
export OPENBLAS_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cp pappus79.json opussupport.txt "$tmp/"
check() {
  name=$1
  shift
  (cd "$tmp"; "$@") > "$tmp/$name.txt"
  cmp "$base/ref/$name.txt" "$tmp/$name.txt"
  printf '%s: identisch\n' "$name"
}
check h5prepare python3 "$base/h5prepare.py"
"${CXX:-g++}" -O3 -std=c++17 h5.cpp -o "$tmp/h5"
(cd "$tmp"; ./h5 <h5prepare.txt >h5-input.txt; cp h5-input.txt h5.txt)
cmp ref/h5-input.txt "$tmp/h5-input.txt"
printf '%s\n' 'h5-input: identisch'
check pencil python3 "$base/pencil.py"
check model python3 "$base/model.py"
check pointbudget python3 "$base/pointbudget.py"
check h5injective python3 "$base/h5injective.py"
check slot python3 "$base/slot.py"
check audit python3 "$base/audit.py"
check ownership python3 "$base/ownership.py"
check orbits python3 "$base/orbits.py"
check normnew python3 "$base/normalcheck.py" new
check normold python3 "$base/normalcheck.py" old
check normzero python3 "$base/normalcheck.py" zero
"${CXX:-g++}" -O3 -std=c++17 supports.cpp -o "$tmp/supports"
check support-own "$tmp/supports"
check support-nok4 "$tmp/supports" --no-k4
check support-noc3 "$tmp/supports" --no-c3
check graph python3 "$base/graph.py"
check spalten2 python3 "$base/spalten.py"
check pilot python3 "$base/pilot.py"
check pointlift python3 "$base/pointlift.py"
printf '%s\n' 'Alle Referenzen identisch.'
