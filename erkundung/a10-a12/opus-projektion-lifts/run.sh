#!/usr/bin/env bash
# Own rebuild of the projection steps of C12 No. 2 (degree one) and own check
# of the <2,2,3> projection from E11 section 5.
#
#   bash run.sh            main run (about 3 minutes on one core):
#                          orbit counts, case 1 and case 2 in the raw counting
#                          of the originals (nosurj bothd) and reduced
#                          (d modulo the atom point, surjective contraction),
#                          case 1 on the explicit space <160,1>, both cases
#                          with h = 1 included, normal forms,
#                          <2,2,3> check, comparison with the filed outputs.
#   bash run.sh --sens     additionally the sensitivity runs without the
#                          Lemma-S condition and/or without the point budget
#                          (six processes in parallel, each limited to 30 min;
#                          about 5 minutes with four cores).
#
# Needs g++ (C++17) and python3 (standard library).
set -euo pipefail
cd "$(dirname "$0")"
OUT=${OUT:-run-out}
mkdir -p "$OUT"
BIN="$(mktemp -d)/proj"
LIMIT=1790
g++ -O2 -std=c++17 -o "$BIN" proj.cpp

echo "== orbits =="
timeout $LIMIT "$BIN" orbits | tee "$OUT/orbits.txt"
echo "== case 1, raw counting =="
timeout $LIMIT "$BIN" 1 nosurj bothd > "$OUT/case1-raw.txt"; grep -v '^h ' "$OUT/case1-raw.txt"
echo "== case 1, reduced =="
timeout $LIMIT "$BIN" 1 > "$OUT/case1.txt"; grep -v '^h ' "$OUT/case1.txt"
echo "== case 1 on the explicit space <160,1>, with planes =="
timeout $LIMIT "$BIN" 1 space 160,1 verbose > "$OUT/case1-space160-1.txt"; cat "$OUT/case1-space160-1.txt"
echo "== case 2, raw counting =="
timeout $LIMIT "$BIN" 2 nosurj bothd > "$OUT/case2-raw.txt"; grep -v '^h ' "$OUT/case2-raw.txt" | head -3
echo "== case 2, reduced =="
timeout $LIMIT "$BIN" 2 > "$OUT/case2.txt"; grep -v '^h ' "$OUT/case2.txt" | head -3
echo "== h = 1 included (prose excludes it by an argument) =="
timeout $LIMIT "$BIN" 1 hone > "$OUT/case1-hone.txt"; grep '^case' "$OUT/case1-hone.txt"
timeout $LIMIT "$BIN" 2 hone > "$OUT/case2-hone.txt"; grep '^case' "$OUT/case2-hone.txt"
echo "== normal forms =="
python3 -I normform.py | tee "$OUT/normform.txt"
echo "== <2,2,3> projection =="
python3 -I z223.py | tee "$OUT/z223.txt"
python3 -I z223.py noswap > "$OUT/z223-noswap.txt"; tail -n 1 "$OUT/z223-noswap.txt"

if [ "${1:-}" = "--sens" ]; then
  echo "== sensitivity (parallel) =="
  for spec in "1 nospan" "1 nobudget" "1 nospan nobudget" "2 nospan" "2 nobudget" "2 nospan nobudget"; do
    f="$OUT/sens-$(echo $spec | tr ' ' _).txt"
    ( timeout $LIMIT "$BIN" $spec > "$f" || echo "exit $?" >> "$f" ) &
  done
  wait
  for f in "$OUT"/sens-*.txt; do echo "$f"; grep -E '^(case|survivor|exit)' "$f" | sed 's/  (planes.*//' | awk '{ if ($1=="survivor") print "  ", $3; else print }' | sort | uniq -c; done
fi

echo "== comparison with the filed outputs =="
python3 -I compare.py "$OUT"
