#!/bin/bash
# Außerhalb der Stufen, ungeprüft, kein Status.
# One compute block: up to four runs of flipgraph in parallel, each limited to
# SECONDS of wall clock time. Each argument is  FIELD:START:SEED:TARGET  with
# FIELD = 2 or 3, START a name written by startpunkte.py and TARGET the rank
# at which the run stops.
# Usage: lauf.sh BLOCKNAME SECONDS FIELD:START:SEED:TARGET [...]
# Further flipgraph options via the environment variable FGOPTS.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="${WORK:-$HERE/arbeit}"
BLOCK="$1"; SECS="$2"; shift 2
mkdir -p "$WORK/start" "$WORK/bin" "$HERE/protokolle" "$HERE/treffer-roh"
python3 "$HERE/startpunkte.py" "$WORK/start" > /dev/null
for p in 2 3; do gcc -O3 -march=native -Wall -DP=$p -o "$WORK/bin/fg$p" "$HERE/flipgraph.c"; done
pids=()
for spec in "$@"; do
  IFS=: read -r F S SEED TGT <<< "$spec"
  LOG="$HERE/protokolle/$BLOCK-$S-s$SEED.log"
  "$WORK/bin/fg$F" "$WORK/start/$S.txt" "$HERE/treffer-roh/$S-s$SEED" -s "$SEED" -t "$SECS" -T "$TGT" $FGOPTS > "$LOG" 2>&1 &
  pids+=($!)
done
for p in "${pids[@]}"; do wait "$p" || true; done
for spec in "$@"; do
  IFS=: read -r F S SEED TGT <<< "$spec"
  echo "== $S seed $SEED"; tail -1 "$HERE/protokolle/$BLOCK-$S-s$SEED.log"
done
