#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS >/dev/null
out=$(mktemp)
trap 'rm -f "$out"' 0 HUP INT TERM
sh run.sh > "$out"
diff -u reference.txt "$out"
cat "$out"
