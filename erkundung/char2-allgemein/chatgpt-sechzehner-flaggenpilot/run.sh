#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
for f in flag pathprice replay_witnesses; do
  python3 "$f.py" > "$tmp/$f.out"
  diff -u "ref/$f.out" "$tmp/$f.out"
  echo "$f: reference matches"
done
cp data/h6-u1-punktpreis.tsv "$tmp/"
awk 'NR>1 {print $1,$2,$3,$4}' "$tmp/h6-u1-punktpreis.tsv" >"$tmp/product-rest.txt"
cp "$tmp/product-rest.txt" "$tmp/product-orbits.txt"
for f in flaglift-wide cardinality flagpoint-u1 flagpoint-u2-relaxed; do
  g++ -O3 -std=c++17 "$f.cpp" -o "$tmp/$f"
  (cd "$tmp" && "./$f" >"$f.out")
  diff -u "ref/$f.out" "$tmp/$f.out"
  echo "$f: reference matches"
done
echo "All reference outputs match."
