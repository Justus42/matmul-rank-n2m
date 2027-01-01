#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf "$work"' 0 HUP INT TERM
export PYTHONDONTWRITEBYTECODE=1
for s in uniform points u8 point_test point_cert; do
    python3 -B "$s.py" > "$work/$s.txt"
    cmp "$s.ref" "$work/$s.txt"
    printf '%s: OK\n' "$s"
done
printf '%s\n' 'All references identical.'
