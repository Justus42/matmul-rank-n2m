#!/bin/sh
set -eu
cd "$(dirname "$0")"
base=$PWD
export PYTHONPATH="$base"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cp pappus79.json "$tmp/"
for f in model pointbudget joint pureprice pointvp h5injective aggregate; do
  (cd "$tmp"; python3 "$base/$f.py") >"$tmp/$f.txt"
  cmp "ref/$f.txt" "$tmp/$f.txt"
  printf '%s: identisch\n' "$f"
done
printf '%s\n' 'Alle Referenzen identisch.'
