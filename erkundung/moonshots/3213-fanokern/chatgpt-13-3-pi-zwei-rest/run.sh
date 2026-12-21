#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
mkdir "$tmp/ausgabe"
"${CXX:-c++}" -std=c++17 -O3 gap2.cpp -o "$tmp/gap2"
"$tmp/gap2" "$tmp/masks.csv" > "$tmp/ausgabe/zwei-relationen.txt"
python3 gap1.py > "$tmp/ausgabe/einrelation.txt"
python3 edge.py > "$tmp/ausgabe/kapazitaeten.txt"
python3 six.py > "$tmp/ausgabe/direkte-farben.txt"
python3 count.py input.jsonl "$tmp/ausgabe/rest.jsonl" > "$tmp/ausgabe/zeilen.txt"
diff -r referenz "$tmp/ausgabe"
printf '%s\n' 'Ausgaben stimmen mit den Referenzen überein.'
