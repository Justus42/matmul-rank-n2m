#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
t=$(mktemp)
trap 'rm -f "$t"' EXIT HUP INT TERM
sh check.sh > "$t"
diff -u reference.txt "$t"
cat "$t"
printf '\nAlle Referenzen identisch.\n'
