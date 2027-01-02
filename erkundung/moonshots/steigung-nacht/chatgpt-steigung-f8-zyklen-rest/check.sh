#!/bin/sh
set -eu
cd "$(dirname "$0")"
# Explicitly include local files even when Python safe path is set.
export PYTHONPATH=.
for f in projectors seed residual class_model actual construct_pilot diag_input; do
    printf '\n-- %s --\n' "$f"
    python3 "$f.py"
done
bin=$(mktemp)
trap 'rm -f "$bin"' 0 HUP INT TERM
cc -std=c99 -O3 qhdiag.c -o "$bin"
"$bin"
