#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"
sha256sum -c SHA256SUMS >/dev/null
out=$(mktemp)
trap 'rm -f "$out"' EXIT HUP INT TERM
{ python3 full_conductor.py; python3 class_basis.py; python3 stable_certificate.py; } > "$out"
cmp reference.txt "$out"
cat "$out"
