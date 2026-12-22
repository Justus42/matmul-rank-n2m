#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 verify_witness.py ref/pencilout | tee "$tmp"
cmp "$tmp" ref/witness.txt
echo "Die lokale Masken-Referenz stimmt."
