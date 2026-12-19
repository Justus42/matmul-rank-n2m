#!/bin/bash
# Außerhalb der Stufen, ungeprüft, kein Status.
# Ein Rechenblock: vier Läufe parallel (GF(2)), je SECS Sekunden.
# Aufruf: lauf_f2.sh BLOCK SECS START:SEED:TARGET ...   (START = Dateiname ohne .txt in startpunkte-f2/)
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; W="${WORK:-/tmp/claude-0/s/968625246934/scratchpad/w}"
BLOCK=$1; SECS=$2; shift 2; mkdir -p "$HERE/protokolle" "$HERE/treffer-roh"
[ -x "$W/fg2" ] || gcc -O3 -march=native -DP=2 -o "$W/fg2" "$HERE/../flipgraph/flipgraph.c"
for spec in "$@"; do IFS=: read -r S SEED TGT <<< "$spec"
  "$W/fg2" "$HERE/startpunkte-f2/$S.txt" "$HERE/treffer-roh/$S-s$SEED" -s "$SEED" -t "$SECS" -T "$TGT" > "$W/$BLOCK-$S-s$SEED.log" 2>&1 &
done; wait
for spec in "$@"; do IFS=: read -r S SEED TGT <<< "$spec"
  grep -v "^\[.*rate=" "$W/$BLOCK-$S-s$SEED.log" > "$HERE/protokolle/$BLOCK-$S-s$SEED.log" || true
  echo "$BLOCK $S s$SEED: $(tail -1 "$W/$BLOCK-$S-s$SEED.log")"; done
