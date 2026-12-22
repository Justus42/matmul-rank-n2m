#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
here="$PWD"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
cd "$work"
python3 "$here/gen.py" > table.txt
python3 "$here/reduce.py" > reduced.txt
g++ -O3 -std=c++17 "$here/independent.cpp" -o independent
./independent < reduced.txt | tee independent.txt
diff -u "$here/ref/independent-distinct.txt" independent.txt
