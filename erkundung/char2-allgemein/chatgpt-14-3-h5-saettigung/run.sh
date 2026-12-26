#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' 0 1 2 15
cd "$ROOT"
sha256sum -c ref/input.sha256
mkdir -p "$WORK/src" "$WORK/input" "$WORK/ref"
cp src/*.py src/relations.cpp "$WORK/src/"
cp input/*.jsonl "$WORK/input/"
cd "$WORK"
${CXX:-c++} -O3 -std=c++17 src/relations.cpp -o relations
for m in 9 10 11; do
  ./relations "$m" > "ref/rel$m.out" 2> "ref/pattern$m.txt"
done
python3 src/saturation.py > ref/sat.out
python3 src/quotient.py > ref/quotient.out
python3 src/outer.py > ref/outer.out
python3 src/five.py > ref/five.out
python3 src/final.py > ref/final.out
python3 src/independent.py --full > ref/independent.out
set +e
python3 src/independent.py --false > ref/false.out 2>&1
rc=$?
set -e
[ "$rc" -eq 1 ] || { echo "false control wrong return code $rc"; exit 1; }
for x in ref/*; do
  cmp "$x" "$ROOT/$x"
done
# Also require the expected set of generated outputs, not just comparison of existing files.
for x in "$ROOT"/ref/*; do
  case $(basename "$x") in input.sha256|repo-blobs.txt|replay.out|replay.time) continue ;; esac
  test -f "ref/$(basename "$x")"
done
cat ref/final.out ref/independent.out ref/false.out
printf '%s\n' 'References match; false control returned 1; full run returned 0.'
