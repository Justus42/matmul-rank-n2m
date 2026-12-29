#!/bin/sh
set -eu
cd "$(dirname "$0")"
w=$(mktemp -d)
trap 'rm -rf "$w"' 0 HUP INT TERM
CXX=${CXX:-c++}
"$CXX" -O3 -std=c++17 palette.cpp -o "$w/palette"
"$CXX" -O3 -std=c++17 triple.cpp -o "$w/triple"
"$CXX" -O3 -std=c++17 five.cpp -o "$w/five"
# One pair of independent jobs, never more than two simultaneous workers.
"$w/palette" > "$w/aligned.txt" & p=$!
"$w/triple" > "$w/triple.txt" & q=$!
wait "$p"; wait "$q"
"$w/palette" no-n2r > "$w/without-n2r.txt"
diff -u "$w/aligned.txt" "$w/without-n2r.txt"
"$w/palette" twist > "$w/twist.txt"
"$w/five" > "$w/five.txt"
python3 inner.py > "$w/inner.txt" & p=$!
python3 twist_collision.py > "$w/twist-collision.txt" & q=$!
wait "$p"; wait "$q"
python3 cheap.py > "$w/cheap.txt"
python3 twistmodel.py > "$w/twistmodel.txt"
python3 probe.py > "$w/probe.txt"
for f in aligned twist triple five inner twist-collision cheap twistmodel probe; do
  diff -u "ref/$f.txt" "$w/$f.txt"
done
printf '%s\n' 'Rest 2: alle 9 Referenzvergleiche identisch; auch ohne N2R identisch.'
