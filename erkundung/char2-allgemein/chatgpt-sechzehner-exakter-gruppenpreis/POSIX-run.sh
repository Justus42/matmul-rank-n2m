#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"
sha256sum -c SHA256SUMS >/dev/null
out=$(mktemp)
trap 'rm -f "$out"' EXIT HUP INT TERM
{ python3 group_certificate.py; python3 group_price.py; python3 mixed_axis.py; python3 eta_actual.py; } > "$out"
cmp reference.txt "$out"
cat "$out"
