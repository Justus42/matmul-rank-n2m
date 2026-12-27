#!/bin/sh
set -eu
cd "$(dirname "$0")"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
export PYTHONSAFEPATH=1
export PYTHONDONTWRITEBYTECODE=1
py() {
 s=$1;shift
 python3 -c 'import sys,runpy;p=sys.argv[1];sys.path.insert(0,"src");sys.argv=sys.argv[1:];runpy.run_path(p,run_name="__main__")' "src/$s.py" "$@"
}
py exceptional_t >"$TMP/exceptional-t.txt"
py qm_polar ref/qm-rest.jsonl >"$TMP/qm-polar.txt"
c++ -O3 -std=c++17 -Wno-return-type src/exceptional_omitted.cpp -o "$TMP/omitted"
"$TMP/omitted" >"$TMP/exceptional-omitted.txt"
for f in exceptional-t.txt qm-polar.txt exceptional-omitted.txt; do
 cmp "$TMP/$f" "ref/$f"
 cat "$TMP/$f"
done
printf 'additional audits match\n'
