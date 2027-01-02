#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
for name in conductor_check pair_union cert; do
  PYTHONPATH=. python3 "$name.py" > "$name.out"
  cmp "$name.out" "$name.ref"
  rm "$name.out"
done
printf 'Alle drei Referenzen identisch.\n'
cc -O3 phase_exact.c -o phase_exact
./phase_exact > phase_lows.txt 2>phase_exact.out
cmp phase_exact.out phase_exact.ref
sha256sum -c phase_lows.ref
PYTHONPATH=. python3 phase_conduct.py > phase_conduct.out
cmp phase_conduct.out phase_conduct.ref
rm phase_exact phase_lows.txt phase_exact.out phase_conduct.out
printf 'Auch vollständiger Diagonaltest identisch.\n'
