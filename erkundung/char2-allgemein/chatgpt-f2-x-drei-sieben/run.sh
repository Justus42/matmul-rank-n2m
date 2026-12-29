#!/bin/sh
set -eu
cd "$(dirname "$0")"
base=$PWD
export PYTHONPATH="$base"
export OPENBLAS_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cp pappus79.json "$tmp/"
for f in pureprice planeprice pointmask keilpoint keilfilter keilsubset keilcolumns sumcut sumcut_full h5prepare; do
  (cd "$tmp"; python3 "$base/$f.py") >"$tmp/$f.txt"
  cmp "ref/$f.txt" "$tmp/$f.txt"
  printf '%s: identisch\n' "$f"
done
"${CXX:-g++}" -O3 -std=c++17 h5.cpp -o "$tmp/h5"
(cd "$tmp"; ./h5 <h5prepare.txt >h5.txt)
cmp ref/h5.txt "$tmp/h5.txt"
printf '%s\n' 'h5: identisch'
for f in h5audit pencil h5joint; do
  (cd "$tmp"; python3 "$base/$f.py") >"$tmp/$f.txt"
  cmp "ref/$f.txt" "$tmp/$f.txt"
  printf '%s: identisch\n' "$f"
done
printf '%s\n' 'Alle Referenzen identisch.'
