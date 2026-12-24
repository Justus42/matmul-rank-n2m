#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
for f in frames synthetic profiles image_oracle mutate; do
    python3 "$f.py" > "$tmp/$f.out"
    diff -u "ref/$f.out" "$tmp/$f.out"
    cat "$tmp/$f.out"
done
echo "All reference outputs match."
