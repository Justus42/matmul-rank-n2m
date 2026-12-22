#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
here="$PWD"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
cd "$work"
python3 "$here/gen.py" > table.txt
python3 "$here/reduce.py" > reduced.txt
python3 "$here/gen-equal.py" > table-equal.txt
python3 "$here/reduce-equal.py" > reduced-equal.txt
{
  head -n1 table.txt
  head -n1 reduced.txt
  head -n1 table-equal.txt
  head -n1 reduced-equal.txt
} | tee sizes.txt
diff -u "$here/ref/sizes.txt" sizes.txt
g++ -std=c++17 -O3 "$here/keysearch.cpp" -o keysearch
g++ -std=c++17 -O3 "$here/keysearch-equal.cpp" -o keysearch-equal
./keysearch < reduced.txt | tee distinct.txt
diff -u "$here/ref/distinct.txt" distinct.txt
./keysearch-equal < reduced-equal.txt | tee equal.txt
diff -u "$here/ref/equal.txt" equal.txt
echo 'Referenzen stimmen; Exitcode 0.'
