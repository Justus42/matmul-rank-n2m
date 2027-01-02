#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONPATH=.
for f in hilbert_general2 hilbert_transpose syzygy_bridge normal_transform equality_probe; do
    printf '\n-- %s --\n' "$f"
    python3 "$f.py"
done
