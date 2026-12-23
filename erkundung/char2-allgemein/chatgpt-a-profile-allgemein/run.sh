#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
for name in budgets aprofile skeleton; do
    python3 "$name.py" > "$tmp/$name.out"
    diff -u "$name.out" "$tmp/$name.out"
done
printf '%s\n' 'All reference outputs match.'
