#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"
sha256sum -c SHA256SUMS >/dev/null
out=$(mktemp)
trap 'rm -f "$out"' EXIT HUP INT TERM
{ python3 generic.py; python3 chain_certificate.py; python3 left_replay.py; python3 axis_price_check.py; python3 affine_y.py; } > "$out"
cmp reference.txt "$out"
cat "$out"
