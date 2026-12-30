#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 PYTHONOPTIMIZE=0
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0
trap 'exit 1' HUP INT TERM
src=../../char2-allgemein/opus-14-8-d2
python3 scan.py "$tmp/instances" > "$tmp/scan"
python3 bridge.py >> "$tmp/scan"
diff -u scan.txt "$tmp/scan"
"${CXX:-c++}" -std=c++17 -O3 "$src/h6sim.cpp" -o "$tmp/base-search"
"$tmp/base-search" < "$tmp/instances" > "$tmp/base" 2> "$tmp/timing"
python3 check.py "$tmp" > "$tmp/summary"
diff -u summary.txt "$tmp/summary"
sh build.sh "$tmp"
"$tmp/test" -limit=100000 < "$tmp/six" > "$tmp/result" 2> "$tmp/nodes"
diff -u result.txt "$tmp/result"
cat "$tmp/summary"
python3 local_control.py "$tmp/six" > "$tmp/control"
diff -u control.txt "$tmp/control"
"$tmp/test" < "$tmp/six" > "$tmp/full" 2> "$tmp/full-nodes"
diff -u full.txt "$tmp/full"
cat "$tmp/control" "$tmp/full"
python3 masks.py > "$tmp/masks"
diff -u masks.txt "$tmp/masks"
cat "$tmp/masks"
