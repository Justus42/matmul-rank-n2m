#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
b=$(mktemp -d)
trap 'rm -rf "$b"' EXIT
build() { "${CXX:-c++}" -std=c++17 -O3 "$1.cpp" -o "$b/$1"; }
mkdir -p ausgabe
build rahmen-audit
build marked
build projected
python3 budgets.py > ausgabe/budgets.txt
"$b/rahmen-audit" > ausgabe/rahmen.txt
python3 a13_anchor.py > ausgabe/a13-anschluss.txt
"$b/marked" > "$b/frames"
python3 marked.py "$b/frames" > ausgabe/markierte-daten.txt 2> ausgabe/markiert.txt
python3 marked-rank.py ausgabe/markierte-daten.txt > "$b/rangdaten" 2> ausgabe/markierter-rang.txt
cmp ausgabe/markierte-daten.txt "$b/rangdaten"
python3 complete.py ausgabe/markierte-daten.txt > ausgabe/volle-markierung.txt
python3 quot1.py > ausgabe/quotient1.txt
python3 lift1-full.py ausgabe/markierte-daten.txt > ausgabe/lift1.txt
"$b/projected" 3 > ausgabe/quotient3.txt
"$b/projected" 4 > ausgabe/quotient4.txt
python3 quot1all.py > ausgabe/quotient1-alle.txt
"$b/projected" extra > ausgabe/quotient4-extra.txt
python3 check-results.py
