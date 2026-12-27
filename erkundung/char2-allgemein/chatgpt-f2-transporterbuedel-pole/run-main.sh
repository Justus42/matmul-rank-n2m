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
parallel2() {
 script=$1;input=$2;output=$3;shift 3
 py split half "$input" "$TMP/part-a" "$TMP/part-b"
 py "$script" "$TMP/part-a" "$TMP/output-a" "$@" > "$TMP/log-a" &
 pa=$!
 py "$script" "$TMP/part-b" "$TMP/output-b" "$@" > "$TMP/log-b" &
 pb=$!
 code=0
 wait "$pa" || code=1
 wait "$pb" || code=1
 [ "$code" -eq 0 ]
 cat "$TMP/output-a" "$TMP/output-b" > "$output"
}
py field_probe > "$TMP/field.txt"
py pole9 > "$TMP/pole9.txt"
py pencils "$TMP/pencil-input.txt" > "$TMP/pencils.txt"
py bundle14 "$TMP/pencil-input.txt" "$TMP/bundle14-rest.jsonl" > "$TMP/bundle14.txt"
py one_relation "$TMP/one-rest.jsonl" > "$TMP/one-relation.txt"
py qm_pilot "$TMP/one-rest.jsonl" "$TMP/qm-rest.jsonl" > "$TMP/qm-pilot.txt"
py independent "$TMP/pencil-input.txt" "$TMP/one-rest.jsonl" > "$TMP/independent.txt"
py plane2 "$TMP/plane2.jsonl" > "$TMP/plane2.txt"
for nr in 14 20 23; do
 py plane2_lift "$TMP/plane2.jsonl" "$TMP/plane$nr-rest.jsonl" "$nr" > "$TMP/plane$nr.txt"
done
py diag_register "$TMP/diag-reg3.jsonl" cost3 > "$TMP/diag-register.txt"
py split cost "$TMP/diag-reg3.jsonl" "$TMP/diag-reg.jsonl" "$TMP/diag-reg3-only.jsonl"
py diag_lift "$TMP/diag-reg.jsonl" "$TMP/diag-rest.jsonl" > "$TMP/diag-lift.txt"
parallel2 diag_lift "$TMP/diag-reg3-only.jsonl" "$TMP/diag-rest3.jsonl"
py diag_coupled "$TMP/diag-rest.jsonl" "$TMP/diag-coupled.jsonl" 3 > "$TMP/diag-coupled.txt"
parallel2 diag_coupled "$TMP/diag-rest3.jsonl" "$TMP/diag-coupled3.jsonl" 3
cat "$TMP/diag-coupled.jsonl" "$TMP/diag-coupled3.jsonl" > "$TMP/diag-all-coupled.jsonl"
cat "$TMP/diag-rest.jsonl" "$TMP/diag-rest3.jsonl" > "$TMP/diag-all-rest.jsonl"
for u in 1 2; do
 py diag_y "$TMP/diag-coupled.jsonl" "$TMP/diag-y$u.jsonl" "$u" > "$TMP/diag-y$u.txt"
done
parallel2 diag_y "$TMP/diag-all-coupled.jsonl" "$TMP/diag-y3.jsonl" 3
py audit "$TMP/diag-all-rest.jsonl" > "$TMP/audit.txt"
py summary "$TMP" > "$TMP/summary.txt"
for f in field.txt pole9.txt pencils.txt bundle14.txt one-relation.txt qm-pilot.txt independent.txt plane2.txt diag-register.txt diag-lift.txt audit.txt summary.txt; do
 cmp "$TMP/$f" "ref/$f"
 printf '%s match\n' "$f"
done
py canon "$TMP/bundle14-rest.jsonl" "$TMP/one-rest.jsonl" "$TMP/qm-rest.jsonl" "$TMP/plane2.jsonl" "$TMP/plane14-rest.jsonl" "$TMP/plane20-rest.jsonl" "$TMP/plane23-rest.jsonl" "$TMP/diag-reg3.jsonl" "$TMP/diag-rest.jsonl" "$TMP/diag-rest3.jsonl" "$TMP/diag-coupled.jsonl" "$TMP/diag-coupled3.jsonl" "$TMP/diag-y1.jsonl" "$TMP/diag-y2.jsonl" "$TMP/diag-y3.jsonl" > "$TMP/hashes.txt"
cmp "$TMP/hashes.txt" ref/hashes.txt
cat "$TMP/summary.txt"
printf 'all canonical full registers match\n'
