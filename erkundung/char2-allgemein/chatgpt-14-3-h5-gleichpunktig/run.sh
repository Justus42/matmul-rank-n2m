#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
sha256sum -c ref/input.sha256
python3 local_check.py > "$tmp/local.txt"
python3 foreign_bound.py --out "$tmp" > "$tmp/filter.txt"
python3 independent.py "$tmp" > "$tmp/independent.txt"
# These deliberately false variants MUST detect a surviving row.
code=0
python3 foreign_bound.py --relaxed > "$tmp/relaxed.txt" || code=$?
[ "$code" -eq 7 ]
code=0
python3 foreign_bound.py --drop-cross > "$tmp/drop-cross.txt" || code=$?
[ "$code" -eq 7 ]
for f in local.txt filter.txt independent.txt relaxed.txt drop-cross.txt \
 rest-foreign.surviving.txt uone-theta1.surviving.txt \
 rest-foreign.independent.txt uone-theta1.independent.txt; do
    cmp "ref/$f" "$tmp/$f"
done
for f in rest-foreign uone-theta1; do
    cmp "$tmp/$f.surviving.txt" "$tmp/$f.independent.txt"
done
cat "$tmp/local.txt"
grep -E '^(rest-foreign|uone-theta1)' "$tmp/filter.txt"
cat "$tmp/independent.txt"
echo 'All reference comparisons and all counterprobes passed.'
