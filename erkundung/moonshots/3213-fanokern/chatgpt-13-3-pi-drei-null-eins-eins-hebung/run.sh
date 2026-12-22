#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 check.py "$tmp" > "$tmp/summary.txt"
python3 control.py "$tmp" > "$tmp/control.txt"
for ref in ref/*; do
    cmp "$ref" "$tmp/$(basename "$ref")"
done
test "$(find "$tmp" -maxdepth 1 -type f | wc -l)" = "$(find ref -maxdepth 1 -type f | wc -l)"
cat "$tmp/summary.txt"
cat "$tmp/control.txt"
echo "All reference files identical."
