#!/bin/sh
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
WORK=$(mktemp -d "${TMPDIR:-/tmp}/qp-rest.XXXXXX")
trap 'rm -rf "$WORK"' 0
trap 'exit 1' HUP INT TERM
LC_ALL=C; export LC_ALL
PYTHONSAFEPATH=1; export PYTHONSAFEPATH
CXX=${CXX:-g++}
PYTHON=${PYTHON:-python3}
fail(){ echo "FAIL: $*" >&2; exit 1; }
same(){ cmp -s "$1" "$2" || fail "$3"; }
echo '[1] build'
"$CXX" -O3 -std=c++17 "$HERE/src/qp.cpp" -o "$WORK/qp"
M="$HERE/ref/models.txt"
[ "$(wc -l < "$M")" -eq 30 ] || fail "model count"
head -n 15 "$M" > "$WORK/m1"
tail -n 15 "$M" > "$WORK/m2"
echo '[2] all models, complete two-process search'
"$WORK/qp" new < "$WORK/m1" > "$WORK/o1" & p1=$!
"$WORK/qp" new < "$WORK/m2" > "$WORK/o2" & p2=$!
wait "$p1" || fail "process 1"
wait "$p2" || fail "process 2"
cat "$WORK/o1" "$WORK/o2" > "$WORK/all"
grep '^N ' "$WORK/all" > "$WORK/new.txt"
grep -vE '^[RN] ' "$WORK/all" > "$WORK/rank.sum"
grep '^R ' "$WORK/all" | sort | cksum > "$WORK/rest.cksum"
same "$WORK/rank.sum" "$HERE/ref/rank.sum" 'Opus rank table'
same "$WORK/rest.cksum" "$HERE/ref/rest.cksum" 'Opus exact rest register checksum'
same "$WORK/new.txt" "$HERE/ref/new.txt" 'new exact decisions'
"$PYTHON" -I "$HERE/check/summarize.py" "$WORK/new.txt" > "$WORK/new.sum"
same "$WORK/new.sum" "$HERE/ref/new.sum" 'new table'
tail -n 1 "$WORK/new.sum"
echo '[3] six independent raw-factor checks: two tables x three slacks'
{ head -n 1 "$M"; sed -n '7p' "$M"; } | "$WORK/qp" export > "$WORK/cases"
same "$WORK/cases" "$HERE/ref/cases.txt" 'sample cases'
"$PYTHON" -I "$HERE/check/independent.py" "$WORK/cases" > "$WORK/independent"
same "$WORK/independent" "$HERE/ref/independent.txt" 'independent results'
cat "$WORK/independent"
echo '[4] counterprobe: weaken point-locality, keep global directness'
"$PYTHON" -I "$HERE/check/independent.py" "$WORK/cases" --global > "$WORK/global"
same "$WORK/global" "$HERE/ref/global.txt" 'global relaxation'
cat "$WORK/global"
echo '[5] deliberately falsified rank budget; OUT assertion must fail with code 7'
set +e
"$PYTHON" -I "$HERE/check/independent.py" "$WORK/cases" --false > "$WORK/false"
rc=$?
set -e
[ "$rc" -eq 7 ] || fail "wrong rank budget was not detected (code $rc)"
same "$WORK/false" "$HERE/ref/false.txt" 'false rank budget'
cat "$WORK/false"
echo 'all comparisons passed'
