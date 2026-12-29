#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
sh produce.sh "$tmp"
for f in ref/*.txt; do
  cmp "$f" "$tmp/${f##*/}"
  printf '%s: identisch\n' "${f##*/}"
done
printf '%s\n' 'Alle Referenzvergleiche identisch.'
