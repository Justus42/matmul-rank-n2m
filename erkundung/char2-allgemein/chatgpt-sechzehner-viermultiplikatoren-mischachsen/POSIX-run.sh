#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"
sha256sum -c SHA256SUMS >/dev/null
out=$(mktemp)
trap 'rm -f "$out"' EXIT HUP INT TERM
{ python3 certificate.py; python3 trace_pair.py; python3 check_models.py; } > "$out"
cmp reference.txt "$out"
cat "$out"
