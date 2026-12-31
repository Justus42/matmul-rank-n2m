#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
sha256sum -c SHA256SUMS >/dev/null
OUT=$(mktemp -d)
trap 'rm -rf "$OUT"' 0
trap 'exit 1' HUP INT TERM
python3 eta.py > "$OUT/eta.txt"
python3 independent14.py > "$OUT/independent.txt"
python3 controls14.py > "$OUT/controls.txt"
python3 gauge13.py 231_2_0.txt 231_3_0.txt > "$OUT/gauge.txt"
g++ -O3 -std=c++20 four.cpp -o "$OUT/four"
# No more than two simultaneous processes.
"$OUT/four" 0 tree 1500 22 1023 6 3 7 52 < data/231_2_0.txt > "$OUT/tree2.txt" & A=$!
"$OUT/four" 0 tree 1500 22 1023 5 6 7 35 < data/231_3_0.txt > "$OUT/tree3.txt" & B=$!
wait "$A"; wait "$B"
"$OUT/four" 0 tree 1500 22 31 6 3 7 52 < data/231_2_0.txt > "$OUT/weak2.txt" & A=$!
"$OUT/four" 0 tree 1500 22 31 5 6 7 35 < data/231_3_0.txt > "$OUT/weak3.txt" & B=$!
wait "$A"; wait "$B"
"$OUT/four" 0 tree 1500 22 1023 6 3 7 52 direct 2 5 9 < data/231_2_0.txt > "$OUT/direct.txt"
python3 verify_trees.py "$OUT" > "$OUT/orbits.txt"
for ref in ref/*.txt; do
    f=${ref#ref/}
    cmp "$OUT/$f" "$ref"
    printf 'OK %s\n' "$f"
done
cat "$OUT/eta.txt" "$OUT/independent.txt" "$OUT/controls.txt" "$OUT/gauge.txt" "$OUT/orbits.txt"
printf '%s\n' 'all checks OK'
