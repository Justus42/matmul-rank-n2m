#!/bin/sh
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
WORK=$(mktemp -d "${TMPDIR:-/tmp}/m15-u3.XXXXXX")
trap 'rm -rf "$WORK"' 0
trap 'exit 1' HUP INT TERM
LC_ALL=C; export LC_ALL
PYTHONSAFEPATH=1; export PYTHONSAFEPATH
CXX=${CXX:-g++}; PYTHON=${PYTHON:-python3}
fail(){ echo "FAIL: $*" >&2; exit 1; }
same(){ cmp -s "$1" "$2" || fail "$3"; }
R="$HERE/ref"
echo '[1] build'
for i in u3 p2 rank1; do "$CXX" -O3 -std=c++17 "$HERE/src/$i.cpp" -o "$WORK/$i"; done
echo '[2] all twelve sigma=0 models, exact DFS (two processes)'
"$WORK/u3" run < "$R/m12a.txt" > "$WORK/a" & p1=$!
"$WORK/u3" run < "$R/m12b.txt" > "$WORK/b" & p2=$!
wait "$p1" || fail "u3 a"; wait "$p2" || fail "u3 b"
grep '^N ' "$WORK/a" > "$WORK/aa"
grep '^N ' "$WORK/b" > "$WORK/bb"
same "$WORK/aa" "$R/u3a.out" 'u3 decisions a'
same "$WORK/bb" "$R/u3b.out" 'u3 decisions b'
cat "$WORK/a" "$WORK/b" | grep '^M ' > "$WORK/u3.sum"
same "$WORK/u3.sum" "$R/u3.sum" 'u3 summary'
echo '67686 pairs, zero open, zero leaves'
echo '[3] exact B*=27 signature test, all 24'
"$PYTHON" -I "$HERE/check/raw.py" "$R/all-models.txt" > "$WORK/raw27.txt"
same "$WORK/raw27.txt" "$R/raw27.txt" 'raw 27'
echo '[4] all B*=28 representatives: codimension-two normal form and strict reference test (two processes)'
grep '^28 3' "$R/models28-reps.txt" > "$WORK/c3"
"$WORK/p2" < "$R/models28-reps.txt" > "$WORK/p2.txt" & p1=$!
"$WORK/rank1" 2000000 < "$WORK/c3" > "$WORK/rank1.txt" & p2=$!
wait "$p1" || fail "p2"
wait "$p2" || fail "rank1"
same "$WORK/p2.txt" "$R/p2.txt" 'p2 register and rank table'
same "$WORK/rank1.txt" "$R/rank1.txt" 'rank1 decisions (no LIMIT)'
grep '^M ' "$WORK/p2.txt"
cat "$WORK/rank1.txt"
echo '[5] independent normal-form count and all thirty raw symmetry matches'
"$PYTHON" -I "$HERE/check/normalform.py" "$R/all-models.txt" "$R/models28-reps.txt" > "$WORK/normalform.txt"
same "$WORK/normalform.txt" "$R/normalform.txt" 'normal form and symmetry'
tail -n 3 "$WORK/normalform.txt"
echo '[6] independent raw rank calculations for P2 and five u3 samples'
"$PYTHON" -I "$HERE/check/p2check.py" "$WORK/p2.txt" > "$WORK/p2-raw.txt"
same "$WORK/p2-raw.txt" "$R/p2-raw.txt" 'P2 direct raw calculation'
{ head -n 1 "$R/models12.txt"; sed -n '7p' "$R/models12.txt"; } | "$WORK/u3" sample | grep -E '^CASE .*rem [01] ' > "$WORK/cases"
same "$WORK/cases" "$R/cases.txt" 'u3 sample cases'
"$PYTHON" -I "$HERE/check/independent12.py" "$WORK/cases" > "$WORK/independent12.txt"
same "$WORK/independent12.txt" "$R/independent12.txt" 'independent u3'
cat "$WORK/independent12.txt"
echo '[7] deliberately false combined signature rank: expected code 7'
set +e
"$PYTHON" -I "$HERE/check/raw.py" "$R/all-models.txt" --false > "$WORK/raw-false.txt"
rc=$?
set -e
[ "$rc" -eq 7 ] || fail "false signature condition"
same "$WORK/raw-false.txt" "$R/raw-false.txt" 'false signature reference'
cat "$WORK/raw-false.txt"
echo '[8] deliberately false rank threshold 44: expected code 7'
set +e
"$PYTHON" -I "$HERE/check/p2check.py" "$WORK/p2.txt" --false > "$WORK/p2-false.txt"
rc=$?
set -e
[ "$rc" -eq 7 ] || fail "false rank threshold"
same "$WORK/p2-false.txt" "$R/p2-false.txt" 'false rank threshold reference'
cat "$WORK/p2-false.txt"
"$PYTHON" -I "$HERE/check/register.py" "$R/models12.txt" "$R/fable-u3.sum" "$WORK/u3.sum" "$WORK/raw27.txt" "$WORK/normalform.txt" "$WORK/rank1.txt" > "$WORK/total.txt"
same "$WORK/total.txt" "$R/total.txt" 'coverage 66'
cat "$WORK/total.txt"
echo 'all comparisons passed'
