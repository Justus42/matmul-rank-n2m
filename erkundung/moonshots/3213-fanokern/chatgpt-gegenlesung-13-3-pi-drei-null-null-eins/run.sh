#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname -- "$0")" && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
export PYTHONSAFEPATH=1
python3 "$here/independent.py" > "$tmp/independent.txt"
diff -u "$here/ref/independent.txt" "$tmp/independent.txt"
echo 'Independent reference matches.'
# Reproduce the original repository check from unchanged inputs.
PYTHONSAFEPATH=1 bash "$here/original/erkundung/moonshots/3213-fanokern/opus-13-3-pi-drei-quotient/run.sh"
echo 'All checks matched.'
