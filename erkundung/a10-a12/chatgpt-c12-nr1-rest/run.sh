#!/bin/sh
set -eu
cd "$(dirname "$0")"
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT HUP INT TERM
python3 local.py > "$w/local.out"
"${CXX:-g++}" -std=c++17 -O3 projection.cpp -o "$w/projection"
"$w/projection" > "$w/projection.out"
python3 bit.py "$w/projection.out" > "$w/bit.out"
python3 example.py >> "$w/bit.out"
"${CXX:-g++}" -std=c++17 -O3 h3.cpp -o "$w/h3"
"$w/h3" > "$w/h3.out"
for o in local projection bit h3; do
    diff -u "$o.out" "$w/$o.out"
done
tail -n2 "$w/projection.out"
cat "$w/h3.out"
echo "Alle vier Ausgaben stimmen."
