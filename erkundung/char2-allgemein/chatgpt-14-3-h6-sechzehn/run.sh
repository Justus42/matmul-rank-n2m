#!/bin/sh
set -eu
HERE=$(CDPATH= cd "$(dirname "$0")" && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' 0 1 2 15
for n in two three four; do
  "${CXX:-c++}" -std=c++17 -O3 "$HERE/$n.cpp" -o "$TMP/$n"
  "$TMP/$n" > "$TMP/$n.txt"
  diff -u "$HERE/ref/$n.txt" "$TMP/$n.txt"
  cat "$TMP/$n.txt"
done
PYTHONSAFEPATH=1 python3 "$HERE/block.py" > "$TMP/block.txt"
diff -u "$HERE/ref/block.txt" "$TMP/block.txt"
cat "$TMP/block.txt"
status=0
PYTHONSAFEPATH=1 python3 "$HERE/block.py" --false > "$TMP/false.txt" || status=$?
test "$status" -eq 7
diff -u "$HERE/ref/false.txt" "$TMP/false.txt"
cat "$TMP/false.txt"
printf '%s\n' 'all reference comparisons passed; deliberate false condition rejected with code 7'
