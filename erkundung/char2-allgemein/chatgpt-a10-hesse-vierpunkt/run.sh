#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
export PYTHONSAFEPATH=1
for p in uniform_caps finite_caps split_test split_two corners; do
 python3 "$p.py" > "$work/$p.out"
 diff -u "$p.ref" "$work/$p.out"
 printf '%s: reference identical\n' "$p"
done
