#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cd "$here"
python3 universal.py > "$tmp/universal.txt"
python3 filter.py input.jsonl "$tmp/rest-tight.jsonl" > "$tmp/filter.txt"
python3 contract_filter.py "$tmp/rest-tight.jsonl" "$tmp/rest.jsonl" > "$tmp/contract.txt"
python3 summary.py "$tmp/rest.jsonl" > "$tmp/summary.txt"
for f in universal.txt filter.txt rest-tight.jsonl contract.txt rest.jsonl summary.txt; do
  diff -u "ref/$f" "$tmp/$f"
done
cat "$tmp/universal.txt" "$tmp/summary.txt"
printf '%s\n' 'Alle sechs Referenzvergleiche stimmen.'
