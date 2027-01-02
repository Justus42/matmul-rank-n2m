#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONPATH="$PWD"
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c SHA256SUMS >/dev/null
out=$(mktemp)
trap 'rm -f "$out"' EXIT HUP INT TERM
for mod in descent pilot dual controls stable peel rebasis allpairs normal_exchange normal_price pure_project multicheck actual_local
do
  printf '\n-- %s --\n' "$mod"
  python3 -m "$mod"
done > "$out"
diff -u reference.txt "$out"
printf 'Referenzausgabe stimmt.\n'
