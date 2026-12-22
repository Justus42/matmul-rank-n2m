#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 audit.py > "$tmp/audit.txt"
python3 pvcheck.py > "$tmp/pv.txt"
python3 localcheck.py > "$tmp/local.txt"
for ref in ref/*; do cmp "$ref" "$tmp/$(basename "$ref")"; done
cat "$tmp/audit.txt" "$tmp/pv.txt"
tail -1 "$tmp/local.txt"
echo "Alle drei Referenzausgaben stimmen byteweise."
