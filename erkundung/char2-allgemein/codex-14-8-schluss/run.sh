#!/bin/sh
set -eu

src=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
build=$(mktemp -d "${TMPDIR:-${PWD}}/codex-14-8.XXXXXXXX")
trap 'rm -rf "$build"' 0
trap 'exit 1' HUP INT TERM
PYTHONPATH=$src
export PYTHONPATH

"${CXX:-c++}" -std=c++17 -O3 -Wall -Wextra -pedantic "$src/projected.cpp" -o "$build/projected"
"${PYTHON:-python3}" -B "$src/projected.py" > "$build/projected.in"
"$build/projected" < "$build/projected.in" > "$build/projected.txt"
diff -u "$src/ref/projected.txt" "$build/projected.txt"

"${PYTHON:-python3}" -B "$src/linear.py" > "$build/linear.txt"
diff -u "$src/ref/linear.txt" "$build/linear.txt"
printf '%s\n' 'Referenzvergleich identisch. Beide Tupel bleiben offen.'
