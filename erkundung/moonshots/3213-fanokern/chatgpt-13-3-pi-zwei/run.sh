#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
dir="$(mktemp -d)"
trap 'rm -rf "$dir"' EXIT HUP INT TERM
mkdir "$dir/ausgabe"
CXX="${CXX:-c++}"
for f in marked10 quot4 cuts3; do
    "$CXX" -O3 -std=c++17 "$f.cpp" -o "$dir/$f"
done
python3 marks.py >"$dir/ausgabe/rechtecke.txt"
"$dir/quot4" >"$dir/ausgabe/elfer-vierer.txt"
python3 blocks.py >"$dir/ausgabe/elfer-blocke.txt"
python3 cuts1.py >"$dir/ausgabe/schnitt1.txt"
python3 cuts2.py >"$dir/ausgabe/schnitt2.txt"
"$dir/cuts3" >"$dir/ausgabe/schnitt3.txt"
"$dir/marked10" >"$dir/frames"
python3 marked10.py "$dir/frames" >"$dir/ausgabe/markierte-kleine.txt"
python3 budgets.py "$dir/ausgabe/zwischen.tsv" >"$dir/ausgabe/budgets.txt"
python3 capacity.py "$dir/ausgabe/zwischen.tsv" "$dir/ausgabe/rest.jsonl" >"$dir/ausgabe/kapazitaet.txt"
diff -r referenz "$dir/ausgabe"
printf '%s\n' 'Ausgaben stimmen mit den Referenzen überein.'
