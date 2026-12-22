#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
export PYTHONSAFEPATH=1
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cp "$here/"*.py "$here/input.jsonl" "$tmp/"
cd "$tmp"
for f in model pencil local_general local_width2 local_plane support_lift support_lift2 support_lift678 combined_support; do
    python3 "$f.py" > "$f.out"
done
python3 register.py input.jsonl rest.jsonl > register.out
for f in model.out pencil.out local_general.out local_width2.out local_plane.out support_lift.out support_lift2.out support_lift678.out combined_support.out register.out rest.jsonl; do
    diff -u "$here/ref/$f" "$tmp/$f"
done
for f in model pencil local_general local_width2 local_plane support_lift support_lift2 support_lift678 combined_support register; do
    cat "$f.out"
done
echo 'Alle 11 Referenzvergleiche stimmen.'
