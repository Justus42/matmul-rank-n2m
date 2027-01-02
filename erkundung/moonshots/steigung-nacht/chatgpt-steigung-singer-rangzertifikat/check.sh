#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONPATH=.
for f in verify_lattice scalar_block verify_slope gl_pilot; do
    printf '\n-- %s --\n' "$f"
    python3 "$f.py"
done
