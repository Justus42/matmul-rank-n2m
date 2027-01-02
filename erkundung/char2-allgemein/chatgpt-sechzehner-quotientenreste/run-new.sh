#!/bin/sh
set -eu
cd "$(dirname "$0")"
PYTHONPATH="$(pwd):$(pwd)/round-x" python3 export.py
PYTHONPATH="$(pwd):$(pwd)/round-x" python3 controls.py
c++ -O3 -std=c++17 search.cpp -o search
# Numeric order, independent of sort -V implementation.
for n in 10 18 62 106 1674 1770 2179 2275 3587 3683 4480 5120 5888 9216 31744 33283 42499 42513 52099 54272 55040 55811
do
  ./search "case-$n.txt" 2>/dev/null
done
for n in control8 control8-bad control9
do
  printf '%s\n' "$n"
  ./search "$n.txt" 2>/dev/null
done
