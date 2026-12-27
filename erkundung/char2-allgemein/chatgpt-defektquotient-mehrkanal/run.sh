#!/bin/sh
set -eu
cd "$(dirname "$0")"
ROOT=$(pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
export PYTHONSAFEPATH=1
export PYTHONDONTWRITEBYTECODE=1
py() {
  script=$1
  shift
  python3 -c 'import runpy,sys; p=sys.argv[1]; sys.path.insert(0,"src"); sys.argv=sys.argv[1:]; runpy.run_path(p,run_name="__main__")' "src/$script.py" "$@"
}
sha256sum -c ref/input.sha256
py rows input/rows.json > "$TMP/rows.txt"
py curves "$TMP/curves.jsonl" > "$TMP/curves.txt"
py compress "$TMP/curves.jsonl" "$TMP/rest-curves.jsonl" > "$TMP/compress.txt"
py price > "$TMP/price.txt"
py capacity > "$TMP/capacity.txt"
for f in rows.txt curves.txt curves.jsonl compress.txt rest-curves.jsonl price.txt capacity.txt; do
  cmp "$TMP/$f" "ref/$f"
  printf '%s: match\n' "$f"
done
