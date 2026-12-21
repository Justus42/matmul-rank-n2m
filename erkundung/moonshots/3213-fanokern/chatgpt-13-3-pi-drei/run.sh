#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
root=$(cd -- "$(dirname -- "$0")" && pwd)
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
cd "$root"
mkdir -p "$build/out"
for p in two onewide pi3marked pi4marked pi4thin; do
  "${CXX:-c++}" -std=c++17 -O3 "$p.cpp" -o "$build/$p"
done
python3 one.py > "$build/out/one.txt"
"$build/two" > "$build/out/two.txt"
"$build/onewide" > "$build/out/onewide.txt"
"$build/pi3marked" > "$build/out/pi3marked.txt"
"$build/pi4marked" > "$build/out/pi4marked.txt"
"$build/pi4thin" > "$build/out/pi4thin.txt"
python3 budget.py "$build/out" > "$build/out/budget.txt"
diff -ru "$root/refs" "$build/out"
echo 'Alle acht Referenzausgaben stimmen.'
