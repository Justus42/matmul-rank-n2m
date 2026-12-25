#!/bin/sh
# Colour refinement of the Q feature test for the 30 models with B* = 28 (opus-m15-qp-farben.md).
# POSIX sh; needs a C++17 compiler (CXX, default g++) and python3 (PYTHON); no pip.
# Works from any directory; python runs with -I.  Exit code 0 iff every comparison succeeds.
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
WORK=$(mktemp -d "${TMPDIR:-/tmp}/m15qpf.XXXXXX")
trap 'rm -rf "$WORK"' EXIT HUP INT TERM
CXX=${CXX:-g++}
PY=${PYTHON:-python3}
LC_ALL=C; export LC_ALL

fail() { echo "FAIL: $*" >&2; exit 1; }
same() { cmp -s "$1" "$2" || { diff "$1" "$2" | head -20 >&2; fail "$3"; }; }
M="$HERE/ref/models.txt"
[ "$(wc -l < "$M")" -eq 30 ] || fail "number of models"

echo "[1] build"
"$CXX" -O2 -std=c++17 -o "$WORK/qpf" "$HERE/src/qpf.cpp"

echo "[2] rank bound on every (theta, n) of the register, all 30 models, two processes"
head -n 15 "$M" > "$WORK/m1"; tail -n 15 "$M" > "$WORK/m2"
"$WORK/qpf" rank 199 < "$WORK/m1" > "$WORK/r1" & p1=$!
"$WORK/qpf" rank 199 < "$WORK/m2" > "$WORK/r2" & p2=$!
wait "$p1" || fail "rank run 1"
wait "$p2" || fail "rank run 2"
cat "$WORK/r1" "$WORK/r2" > "$WORK/rank.txt"
grep -v '^[RC] ' "$WORK/rank.txt" > "$WORK/rank.sum"
grep '^R ' "$WORK/rank.txt" | sort | cksum > "$WORK/rest.cksum"
same "$WORK/rank.sum" "$HERE/ref/rank.sum" "rank summary differs from ref"
same "$WORK/rest.cksum" "$HERE/ref/rest.cksum" "list of remaining pairs differs from ref"
[ "$(grep -c '| Z 0 PSI 0 |' "$WORK/rank.sum")" -eq 30 ] || fail "structure checks Z / PSI"

echo "[3] reference to the register of fable-m15-q-merkmal: same number of classes and of passing classes"
awk -F'|' '{ split($5,a," "); split($6,b," "); print $1 "|" $2 "| " a[2] " " b[2] }' "$HERE/ref/fable-u2.sum" | sort > "$WORK/f1"
awk -F'|' '{ split($3,a," "); split($4,b," "); print $1 "|" $2 "| " a[2] " " b[3] }' "$WORK/rank.sum" | sort > "$WORK/f2"
same "$WORK/f1" "$WORK/f2" "class counts differ from the register of fable-m15-q-merkmal"
awk -F'|' '{ split($4,a," "); split($5,g," "); if(a[5]!=g[3]) bad++ } END{ exit bad+0 }' "$WORK/rank.sum" || fail "Gamma test excludes a pair"

echo "[4] counter-check A: independent recomputation of the bound on sampled pairs (python)"
grep '^C ' "$WORK/rank.txt" > "$WORK/sample.txt"
"$PY" -I "$HERE/check/verify.py" "$M" "$WORK/sample.txt" > "$WORK/verify.txt" 2>&1 || { cat "$WORK/verify.txt" >&2; fail "verify.py"; }
same "$WORK/verify.txt" "$HERE/ref/verify.txt" "verify output differs from ref"
sed 's/^/    /' "$WORK/verify.txt"
awk '{ for(i=1;i<NF;i++){ if($i=="base") b=$(i+1); if($i=="rmax") r=$(i+1) } if(b>r) x++; else k++ } END{ if(!x || !k) exit 1 }' "$WORK/sample.txt" \
  || fail "the sample does not contain both excluded and remaining pairs"

echo "[5] counter-check B: without the form condition the maximal colouring reaches all targets"
"$WORK/qpf" free < "$M" > "$WORK/free.txt"
same "$WORK/free.txt" "$HERE/ref/free.txt" "free differs from ref"
[ "$(grep -c 'free maximal colouring 45$' "$WORK/free.txt")" -eq 30 ] || fail "free"

echo "[6] counter-check C: strong relaxed test, annealing on the first remaining pairs of one model per table"
{ head -n 1 "$M"; tail -n 1 "$M"; } > "$WORK/two"
"$WORK/qpf" strong 20 < "$WORK/two" > "$WORK/strong.txt"
same "$WORK/strong.txt" "$HERE/ref/strong.txt" "strong differs from ref"
sed 's/^/    /' "$WORK/strong.txt"

awk -F'|' '{ split($6,x," "); split($7,r," "); printf "    %s|%s: rank bound excludes %s, remaining pairs %s in %s classes\n", $1, $2, x[4], r[3], r[5] }' "$WORK/rank.sum"
echo "ALL CHECKS PASSED"
