#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"
export PYTHONSAFEPATH=1
mkdir -p out
g++ -O3 -std=c++17 allcuts.cpp -o out/allcuts
python3 prepare.py >out/prepare.txt
out/allcuts cut0.txt cut2.txt cut3.txt cut4.txt cut5.txt >out/cuts.txt
python3 graph_linear.py >out/graph-linear.txt
python3 verify78.py >out/witness.txt
python3 new78.py >out/new78.txt
python3 two78.py >out/two78.txt
for f in prepare cuts graph-linear witness new78 two78; do diff -u "ref/$f.txt" "out/$f.txt"; done
diff -u ref/private78-witness.json private78-witness.json
echo "All reference outputs match."
