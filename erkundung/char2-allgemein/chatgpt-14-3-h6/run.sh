#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
c++ -O3 -std=c++17 five.cpp -o "$tmp/five"
"$tmp/five" > "$tmp/five.txt"
code=0
"$tmp/five" --false > "$tmp/negative.txt" || code=$?
[ "$code" -eq 7 ]
for p in geometry low_budgets arith keil_obstruction; do
    python3 "$p.py" > "$tmp/$p.txt"
done
for f in five negative geometry low_budgets arith keil_obstruction; do
    cmp "ref/$f.txt" "$tmp/$f.txt"
done
cat "$tmp/five.txt" "$tmp/geometry.txt"
echo 'All reference comparisons and all counterprobes passed.'
