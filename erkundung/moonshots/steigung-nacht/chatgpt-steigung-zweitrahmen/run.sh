#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
for n in second_check beta_negative; do
  PYTHONPATH=. python3 "$n.py" > "$n.out"
  cmp "$n.out" "$n.ref"
  rm "$n.out"
done
printf 'Beide Referenzen identisch.\n'
