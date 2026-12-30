#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
python3 check.py > "$tmp/check.txt"
cmp ref-check.txt "$tmp/check.txt"
python3 blocks.py > "$tmp/blocks.txt"
cmp ref-blocks.txt "$tmp/blocks.txt"
cat "$tmp/check.txt" "$tmp/blocks.txt"
printf '%s\n' 'Both exact references identical.'
