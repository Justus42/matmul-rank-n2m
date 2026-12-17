#!/bin/bash
# Run in this directory. Write all rebuilt files into a fresh directory.
set -euo pipefail
src=$PWD
export PYTHONPATH=$(realpath ../../steigung-fuenf/pappus/claude/fable-pappus-p3)
export PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d)
echo "$work"
cd "$work"
g++ -std=c++17 -O3 -march=native "$src/search.cpp" -o search
./search 28 8 108000 dual >28.dual
cmp 28.dual "$src/28.dual"
python "$src/lift.py" 28.dual 63
for p in 5 7 11 13 17 37 109; do
    ./search 28 1 200000 dual prune "$p" <28.dual >"28.p$p"
    cmp "28.p$p" "$src/28.p$p"
    python "$src/lift.py" "28.p$p" 1 "$p"
done
for file in *.json; do cmp "$file" "$src/$file"; done
python "$src/rational.py" *_q.json
bash "$src/check.sh" *.json
node "$src/tensor.mjs" *.json
