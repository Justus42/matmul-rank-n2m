#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"
sha256sum -c SHA256SUMS >/dev/null
out=$(mktemp)
trap 'rm -f "$out"' EXIT HUP INT TERM
{ python3 weighted_kernel.py; python3 linear_transport.py; python3 kernel_tests.py; python3 redundancy_probe.py; } > "$out"
cmp reference.txt "$out"
cat "$out"
