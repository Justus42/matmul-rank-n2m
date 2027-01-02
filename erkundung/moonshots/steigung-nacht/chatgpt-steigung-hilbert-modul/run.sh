#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
out=$(mktemp)
trap 'rm -f "$out"' 0 HUP INT TERM
PYTHONSAFEPATH=1 sh check.sh > "$out"
diff -u reference.txt "$out"
cat "$out"
printf '\nAlle Referenzen identisch.\n'
