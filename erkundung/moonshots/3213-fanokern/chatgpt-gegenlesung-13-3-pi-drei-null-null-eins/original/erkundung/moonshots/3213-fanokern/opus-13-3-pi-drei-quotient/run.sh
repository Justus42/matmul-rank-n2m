#!/usr/bin/env bash
# opus-13-3-pi-drei-quotient: all checks (Python 3 standard library, C99).
# Usage: ./run.sh            run and compare with ref/
#        ./run.sh --regen    run and overwrite ref/
set -euo pipefail
here="$(cd "$(dirname -- "$0")" && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
start=$(date +%s)
python3 "$here/klassen.py" > "$tmp/klassen.txt"
python3 "$here/bilanz.py" > "$tmp/bilanz.txt"
gcc -O2 -std=c99 -Wall -o "$tmp/normalpreis" "$here/normalpreis.c"
"$tmp/normalpreis" > "$tmp/normalpreis.txt"
end=$(date +%s)
if [ "${1:-}" = "--regen" ]; then
  mkdir -p "$here/ref"
  cp "$tmp"/klassen.txt "$tmp"/bilanz.txt "$tmp"/normalpreis.txt "$here/ref/"
  echo "References written ($((end - start)) s)."
  exit 0
fi
for f in klassen.txt bilanz.txt normalpreis.txt; do
  cmp -s "$tmp/$f" "$here/ref/$f" || { echo "MISMATCH: $f"; exit 1; }
done
echo "All three reference outputs match ($((end - start)) s)."
