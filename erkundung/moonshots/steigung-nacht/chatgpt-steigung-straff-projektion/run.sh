#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
for n in flat_check normalize compare_negative; do
  PYTHONPATH=. python3 "$n.py" > "$n.out"
  cmp "$n.out" "$n.ref"
  rm "$n.out"
done
printf 'Alle drei Referenzen identisch.\n'
