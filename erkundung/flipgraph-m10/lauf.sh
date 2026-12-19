#!/bin/bash
# Außerhalb der Stufen, ungeprüft, kein Status.
# One compute block: runs of flipgraph (../flipgraph/flipgraph.c) in parallel, each limited to SECONDS.
# Args: FIELD:START:SEED:TARGET ... ; options for flipgraph via $FGOPTS.
# Usage: lauf.sh BLOCKNAME SECONDS SPEC...
HERE="$(cd "$(dirname "$0")" && pwd)"
BLOCK="$1"; SECS="$2"; shift 2
mkdir -p "$HERE/protokolle" "$HERE/treffer-roh" "$HERE/arbeit/bin"
for p in 2 3; do [ -x "$HERE/arbeit/bin/fg$p" ] || gcc -O3 -march=native -DP=$p -o "$HERE/arbeit/bin/fg$p" "$HERE/../flipgraph/flipgraph.c"; done
pids=()
for spec in "$@"; do
  IFS=: read -r F S SEED TGT <<< "$spec"
  "$HERE/arbeit/bin/fg$F" "$HERE/start/$S.txt" "$HERE/treffer-roh/$S-s$SEED" -s "$SEED" -t "$SECS" -T "$TGT" $FGOPTS > "$HERE/protokolle/$BLOCK-$S-s$SEED.log" 2>&1 &
  pids+=($!)
done
for p in "${pids[@]}"; do wait "$p"; done
for spec in "$@"; do IFS=: read -r F S SEED TGT <<< "$spec"; echo "== $BLOCK $S seed $SEED"; tail -1 "$HERE/protokolle/$BLOCK-$S-s$SEED.log"; done
