#!/usr/bin/env bash
# Own lift checker for C12 No. 2, degree one (single atom and triple atom).
#
#   bash run.sh            sample mode (default, well below 30 minutes):
#                          case 1 complete (27 seeds), case 2 sample of
#                          21 seeds (0-7 and every ninth seed 9..117),
#                          case 2 in the original normalisation (1,161)
#                          for seeds 0-3, positive control (case 1,
#                          seed 0), independent check of the witnesses,
#                          comparison with ref/.
#   bash run.sh --full     additionally case 2 complete (126 seeds) in two
#                          blocks of 63 seeds; each block is a separate
#                          process with a 30-minute limit (with four cores
#                          about 16 minutes each).
#
# Needs python3 (>= 3.10, standard library only).  Works with
# PYTHONSAFEPATH set: every script inserts its own directory explicitly.
set -euo pipefail
cd "$(dirname "$0")"
PY="python3 -I"
JOBS=${JOBS:-$(n=$(nproc 2>/dev/null || echo 1); [ "$n" -gt 4 ] && echo 4 || echo "$n")}
OUT=run-out
mkdir -p "$OUT"
LIMIT=1790

SAMPLE2="0 1 2 3 4 5 6 7 9 18 27 36 45 54 63 72 81 90 99 108 117"

echo "== case 1: all seeds =="
timeout $LIMIT $PY case1.py -j"$JOBS" > "$OUT/case1.txt"
tail -n 1 "$OUT/case1.txt"

if [ "${1:-}" = "--full" ]; then
  echo "== case 2: all seeds, block 1 (0-62) =="
  timeout $LIMIT $PY case2.py -j"$JOBS" $(seq 0 62) > "$OUT/case2-block1.txt"
  tail -n 1 "$OUT/case2-block1.txt"
  echo "== case 2: all seeds, block 2 (63-125) =="
  timeout $LIMIT $PY case2.py -j"$JOBS" $(seq 63 125) > "$OUT/case2-block2.txt"
  tail -n 1 "$OUT/case2-block2.txt"
  cat "$OUT/case2-block1.txt" "$OUT/case2-block2.txt" > "$OUT/case2.txt"
else
  echo "== case 2: sample seeds $SAMPLE2 =="
  timeout $LIMIT $PY case2.py -j"$JOBS" $SAMPLE2 > "$OUT/case2.txt"
  tail -n 1 "$OUT/case2.txt"
fi

echo "== case 2 in the normalisation (x,y) = (1,161) of the original, seeds 0-3 =="
C12_XY=1,161 timeout $LIMIT $PY case2.py -j"$JOBS" 0 1 2 3 > "$OUT/case2-xy161.txt"
tail -n 1 "$OUT/case2-xy161.txt"

echo "== positive control (case 1, seed 0) =="
timeout $LIMIT $PY control.py case1 0 > "$OUT/control.txt"
tail -n 1 "$OUT/control.txt"

echo "== independent recomputation of the witnesses =="
$PY verify.py case1 "$OUT/case1.txt" > "$OUT/verify-case1.txt"
tail -n 1 "$OUT/verify-case1.txt"
$PY verify.py case2 "$OUT/case2.txt" > "$OUT/verify-case2.txt"
tail -n 1 "$OUT/verify-case2.txt"

echo "== comparison =="
$PY compare.py "$OUT"
