#!/bin/sh
set -eu
cd "$(dirname "$0")"
D=$(mktemp -d)
trap 'rm -rf "$D"' EXIT HUP INT TERM
export PYTHONSAFEPATH=1
sha256sum -c ref/input.sha256
for t in cuts exact rawcolors rawnear; do
  c++ -O3 -march=native -std=c++17 "src/$t.cpp" -o "$D/$t"
done
check() {
  tag=$1; shift
  "$@" > "$D/$tag.raw" 2> "$D/$tag.log"
  case "$tag" in cuts*) awk '/^MARK / || /^KEEP / && !seen[$2]++' "$D/$tag.raw" > "$D/$tag.txt";; *) mv "$D/$tag.raw" "$D/$tag.txt";; esac
  cmp "ref/$tag.txt" "$D/$tag.txt"
  cmp "ref/$tag.log" "$D/$tag.log"
  printf '%s: Referenzen gleich\n' "$tag"
}
# At most two active calculations. wait both, then check return codes.
check cuts26 "$D/cuts" 17 15 2 input/17-r15-B26.txt & a=$!
check cuts25 "$D/cuts" 17 15 2 input/17-r15-B25.txt & b=$!
wait "$a"; wait "$b"
check exact26 "$D/exact" 17 15 3 input/17-r15-B26.txt & a=$!
check exact25 "$D/exact" 17 15 3 input/17-r15-B25.txt & b=$!
wait "$a"; wait "$b"
check raw14 "$D/rawcolors" 17 14 3 input/17-r14-B24.txt 8 500000 2 & a=$!
check nr11 "$D/rawcolors" 11 15 3 input/11-r15-B26.txt 108 100000 & b=$!
wait "$a"; wait "$b"
check near14 "$D/rawnear" 17 14 3 input/17-r14-B24.txt 8 500000 3
mkdir "$D/audit"
python3 src/audit.py "$D/audit" > "$D/audit.txt"
cmp ref/audit.txt "$D/audit.txt"
for f in "$D"/audit/*; do cmp "ref/$(basename "$f")" "$f"; done
python3 src/summary.py "$D"
printf 'Alle Referenzen identisch.\n'
