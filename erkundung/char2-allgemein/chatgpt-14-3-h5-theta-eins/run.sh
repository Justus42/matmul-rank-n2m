#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 1 2 3 15
cd "$tmp"
mkdir input
cp "$here"/input/*.jsonl input/
cp "$here"/*.py .
sha256sum -c "$here/ref/input.sha256"
${CXX:-c++} -O3 -std=c++17 "$here/closure.cpp" -o closure
python3 check_input.py > input.txt
./closure > closure.txt
if ./closure false > neg.out 2>negative.txt; then
    echo "mutated assertion unexpectedly accepted" >&2
    exit 1
else
    rc=$?
    test "$rc" -eq 7
fi
python3 eq.py > eq.txt
python3 local.py > local.txt
python3 foreign.py > foreign.txt
python3 trace.py > trace.txt
for f in input.txt closure.txt negative.txt eq.txt local.txt foreign.txt trace.txt rest-eq.jsonl rest-local.jsonl rest-foreign.jsonl surviving-original-indices.txt; do
    cmp "$f" "$here/ref/$f"
done
cat input.txt closure.txt
head -2 trace.txt
echo "All reference comparisons and both counterprobes passed."
