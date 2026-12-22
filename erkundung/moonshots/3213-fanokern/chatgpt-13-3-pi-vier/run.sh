#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cd "$here"
cp eingang-ref/*.txt "$tmp/"
"${CXX:-c++}" -std=c++17 -O3 pi4thin.cpp -o "$tmp/thin"
"${CXX:-c++}" -std=c++17 -O3 quot.cpp -o "$tmp/quot"
"$tmp/thin" > "$tmp/pi4thin.txt"
cmp "$tmp/pi4thin.txt" eingang-ref/pi4thin.txt
python3 budget.py "$tmp" > "$tmp/budget.txt"
cmp "$tmp/budget.txt" eingang-ref/budget.txt
grep '^{"pi":4,' "$tmp/rest.jsonl" > "$tmp/input.jsonl"
"$tmp/quot" > "$tmp/quot.txt"
python3 filters.py "$tmp/input.jsonl" "$tmp/quot.txt" "$tmp/pi4thin.txt" "$tmp/rest.jsonl" > "$tmp/filters.txt"
for f in quot.txt filters.txt rest.jsonl; do
    diff -u "ref/$f" "$tmp/$f"
done
cat "$tmp/filters.txt"
printf '%s\n' 'Alle Ausgaben stimmen mit den Referenzen überein.'
