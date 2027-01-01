#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
sha256sum -c SHA256SUMS
for name in check packing hesse; do
    python3 "$name.py" > "$work/$name.out"
    diff -u "$name.ref" "$work/$name.out"
    cat "$work/$name.out"
done
printf '%s\n' 'All references identical.'
