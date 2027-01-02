#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT HUP INT TERM
PYTHONPATH="$(pwd)" python3 check.py > "$tmp"
diff -u reference.txt "$tmp"
cat "$tmp"
