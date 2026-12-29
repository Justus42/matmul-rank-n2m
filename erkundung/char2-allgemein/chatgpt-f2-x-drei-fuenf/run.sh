#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 HUP INT TERM
sh produce.sh "$tmp"
for f in ref/*.txt; do
 cmp "$f" "$tmp/$(basename "$f")"
 printf 'OK %s\n' "$(basename "$f")"
done
printf 'Alle Referenzen identisch.\n'
