#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C PYTHONHASHSEED=0
src=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
for p in "$src"/*.py "$src"/*.cpp "$src"/input.jsonl; do cp "$p" .; done
mkdir output
cxx=${CXX:-c++}
"$cxx" -O3 -std=c++17 gap2.cpp -o gap2
./gap2 types >output/gap2.txt
cp types output/typen.txt
python3 prove.py >output/moden.txt
mv rest.jsonl output/
python3 test66.py >output/test66.txt
python3 six-edge.py >output/direkt.txt
python3 test689.py >output/test689.txt
python3 test689-all.py >output/test689-all.txt
python3 test689-direct-local.py >output/test689-kernel.txt
python3 edge788direct.py >output/test788-ohne-transvers.txt
python3 edge788trans.py >output/test788-transvers.txt
"$cxx" -O3 -std=c++17 direct.cpp -o direct
./direct direct output/rahmenprobe-treffer.txt 1 1 10000 >output/rahmenprobe.tsv 2>output/rahmenprobe.log
if [[ ${1:-} == --referenzen-initialisieren ]]; then
  cp output/* "$src/referenz/"
else
  diff -ru "$src/referenz" output
  printf '%s\n' 'Alle Ausgaben stimmen mit referenz/ ueberein.'
fi
