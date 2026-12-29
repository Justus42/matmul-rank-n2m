#!/bin/sh
# Order opus-14-3-h6-abgleich-x-drei.  H6 at 14.3, u = 0, rho' = 1: the 82 open rows against Dot's
# x.3 theorem (part A) and the Brent test at (9,0,3,I,13), (10,0,2,I,13) (part B).
# Steps:
#  1. SHA256SUMS over sources and references.
#  2. Part A: abgleich.py on the old register gives ref/register_x3.txt (82 rows, all class (iii)).
#     Falsified frame (|Omega| = 16, q = 1, strand condition dropped): every row becomes class (i),
#     detected against the reference; strand condition dropped alone: class (iv) (theta not fixed).
#  3. Enumerator enum_models.cpp: rows (6,0,3,I,9), (7,0,3,I,11), (8,0,3,I,13) with and without the
#     flag pruning and without K4 (falsified: models appear) against ref/enum_small.err; the orbit
#     sums (number of multisets with >= 6 colour-0 points) against an inclusion-exclusion count.
#  4. Second implementation: exhaust_py.py (Python, ralpha.evaluate) counts the models of each of the
#     231 type multisets of the kzero.py sample of (9,0,3,I,13); enum_models (TYPES=...) gives the
#     same counts.
#  5. (9,0,3,I,13): number of GL3 representatives (COUNTONLY) and two of the 64 parts of the complete
#     count against ref/enum_9_0_3_parts.err; the 64 reference parts add up to the totals of the report.
#  6. Brent test with one slot (tobrent.py, brent_n.cpp of ../opus-14-3-h6-fall-zwei) on every 150th
#     model of every 3000th representative of (9,0,3,I,13): no instance passes; counts against ref/.
#     Falsified target 3 instead of 8 (every 20th line, one Y point): instances pass.
#  7. (10,0,2,I,13): number of GL3 representatives and the models of every 25000th representative
#     (SAMPLE=25000) against ref/enum_10_0_2_sample.err.
# The complete count of (9,0,3,I,13) (64 parts, about 40 core minutes) is not in run.sh; see README.md.
# Needs python3 (standard library only), g++ (or $CXX), cmp, awk, sed, sort, uniq, sha256sum.
# No pip install.  At most two jobs at a time.  Writes only into a temporary directory
# (OUT, default mktemp -d).  Return code 0 iff all checks pass.
set -eu
unset PIP_TARGET PYTHONPATH 2>/dev/null || true
HERE=$(cd "$(dirname "$0")" && pwd)
FZ="$HERE/../opus-14-3-h6-fall-zwei"
OUT="${OUT:-$(mktemp -d)}"
PY="python3 -I -B"
CXX="${CXX:-g++}"
fail=0
start=$(date +%s)
echo "output directory: $OUT"
check() {  # name, built file, reference file
  if cmp -s "$2" "$3"; then echo "OK $1"; else echo "FAIL $1"; fail=1; fi
}
(cd "$HERE" && sha256sum -c --quiet SHA256SUMS) && echo "OK SHA256SUMS" || { echo "FAIL SHA256SUMS"; fail=1; }

# 2. part A
REG="$FZ/ref/register.txt"
$PY "$HERE/src/abgleich.py" "$REG" > "$OUT/register_x3.txt"
check "part A: register with x.3 classes" "$OUT/register_x3.txt" "$HERE/ref/register_x3.txt"
if grep -q '^# open rows: 82; classes: (iii)=82$' "$OUT/register_x3.txt"; then echo "OK part A: 82 open rows, all class (iii)"; else echo "FAIL part A classes"; fail=1; fi
OMEGA=16 Q=1 NOSTRAND=1 $PY "$HERE/src/abgleich.py" "$REG" > "$OUT/register_x3_falsified.txt"
check "part A falsified frame reproduced" "$OUT/register_x3_falsified.txt" "$HERE/ref/register_x3_falsified.txt"
if cmp -s "$OUT/register_x3_falsified.txt" "$OUT/register_x3.txt"; then echo "FAIL falsified frame not detected"; fail=1
elif grep -q 'classes: (i)=82' "$OUT/register_x3_falsified.txt"; then echo "OK falsified frame (|Omega| = 16) detected: all rows would be Rest 1"; else echo "FAIL falsified frame"; fail=1; fi
NOSTRAND=1 $PY "$HERE/src/abgleich.py" "$REG" > "$OUT/register_x3_nostrand.txt"
if grep -q 'classes: (iv)=82' "$OUT/register_x3_nostrand.txt"; then echo "OK without the strand condition theta is not fixed (class (iv))"; else echo "FAIL strand condition"; fail=1; fi

# 3. enumerator, small rows
$CXX -O2 -o "$OUT/enum" "$HERE/src/enum_models.cpp"
$CXX -O2 -o "$OUT/brent_n" "$FZ/src/brent_n.cpp"
( cd "$OUT" && for r in "6 3 9" "7 3 11" "8 3 13"; do set -- $r
    NIN=$1 R=$2 J=$3 ./enum; NIN=$1 R=$2 J=$3 NOFLAG=1 ./enum; NIN=$1 R=$2 J=$3 NOK4=1 ./enum
  done ) 2> "$OUT/enum_small.err"
check "enumerator on (6,0,3,I,9), (7,0,3,I,11), (8,0,3,I,13)" "$OUT/enum_small.err" "$HERE/ref/enum_small.err"
if awk 'NR==1 || NR==2 || NR==4 || NR==5 {if ($0 !~ / models=0 /) bad=1} NR==3 || NR==6 {if ($0 ~ / models=0 /) bad=1} END {exit bad}' "$OUT/enum_small.err"; then
  echo "OK rows (6,0,3,I,9), (7,0,3,I,11): no model; without K4 (falsified) models appear"; else echo "FAIL small rows"; fail=1; fi
if awk 'NR==7 {a=$0} NR==8 {b=$0} END {sub(/.* models=/,"",a); sub(/ .*/,"",a); sub(/.* models=/,"",b); sub(/ .*/,"",b); exit !(a==48334 && b==48334)}' "$OUT/enum_small.err"; then
  echo "OK (8,0,3,I,13): 48334 models with and without the flag pruning"; else echo "FAIL flag pruning changes the result"; fail=1; fi
$PY -c "
from math import comb
def cnt(n):
    return sum(comb(7, u) * sum(comb(u, v) * (-1) ** (u - v) * comb(6 * v + n - 1, n) for v in range(u + 1)) for u in (6, 7))
import sys
got = [int(l.split('orbitsum=')[1].split()[0]) for k, l in enumerate(open(sys.argv[1])) if k in (1, 4, 7)]
want = [cnt(6), cnt(7), cnt(8)]
print('orbit sums', got, 'inclusion-exclusion', want)
sys.exit(0 if got == want else 1)
" "$OUT/enum_small.err" && echo "OK orbit sums = number of multisets with >= 6 colour-0 points" || { echo "FAIL orbit sums"; fail=1; }

# 4. second implementation (Python) per multiset  ||  5. (9,0,3,I,13) representatives and two parts
NIN=9 R=3 J=13 $PY "$HERE/src/exhaust_py.py" "$FZ/ref/models_9_0_3.txt" > "$OUT/exhaust_9_0_3.txt" &
( cd "$OUT" && NIN=9 R=3 J=13 COUNTONLY=1 ./enum 2> count9.err
  for p in 5 37; do NIN=9 R=3 J=13 PARTS=64 PART=$p ./enum 2>> parts9.err; done )
wait
check "exhaust_py on the 231 sampled multisets" "$OUT/exhaust_9_0_3.txt" "$HERE/ref/exhaust_9_0_3.txt"
while read a rest; do t=$(echo "$rest" | sed 's/ models.*//'); NIN=9 R=3 J=13 TYPES="$t" "$OUT/enum" 2> /dev/null; done < "$OUT/exhaust_9_0_3.txt" > "$OUT/cc9.txt"
check "enum_models = exhaust_py on the 231 sampled multisets" "$OUT/cc9.txt" "$OUT/exhaust_9_0_3.txt"
if grep -q ' leaves=949512 ' "$OUT/count9.err"; then echo "OK (9,0,3,I,13): 949512 GL3 representatives"; else echo "FAIL representatives (9,0,3)"; fail=1; fi
grep -E 'PART=(5|37) ' "$HERE/ref/enum_9_0_3_parts.err" | sort > "$OUT/parts9_ref.err"; sort "$OUT/parts9.err" > "$OUT/parts9_s.err"
check "(9,0,3,I,13) parts 5 and 37 of 64" "$OUT/parts9_s.err" "$OUT/parts9_ref.err"
if awk '{for (i=1;i<=NF;i++) {split($i,kv,"="); if (kv[1]=="leaves") l+=kv[2]; if (kv[1]=="models") m+=kv[2]; if (kv[1]=="with_model") w+=kv[2]; if (kv[1]=="multisets") s+=kv[2]}} END {print "reference parts:", NR, "parts, representatives", s, "with model", w, "models", m; exit !(NR==64 && s==949512 && w==947282 && m==128037857)}' "$HERE/ref/enum_9_0_3_parts.err"; then
  echo "OK reference parts add up: 949512 representatives, 947282 with model, 128037857 models"; else echo "FAIL reference parts"; fail=1; fi

# 6. Brent test on a sample of the complete list of (9,0,3,I,13)
( cd "$OUT" && NIN=9 R=3 J=13 SAMPLE=3000 OUT=1 ./enum > s9_all.txt 2> s9.err )
check "(9,0,3,I,13) every 3000th representative" "$OUT/s9.err" "$HERE/ref/enum_9_0_3_sample.err"
awk 'NR % 150 == 1' "$OUT/s9_all.txt" > "$OUT/s9_sel.txt"
NIN=9 R=3 $PY "$FZ/src/tobrent.py" "$OUT/s9_sel.txt" > "$OUT/bm9s.txt"
QD=8 "$OUT/brent_n" "$OUT/bm9s.txt" 8 0 1 0 > "$OUT/e9s_0.txt" 2> /dev/null &
QD=8 "$OUT/brent_n" "$OUT/bm9s.txt" 8 0 1 1 > "$OUT/e9s_1.txt" 2> /dev/null
wait
awk '{print $6}' "$OUT/e9s_0.txt" "$OUT/e9s_1.txt" | sed 's/^sup.*/sup/' | sort | uniq -c > "$OUT/brent_9_0_3_sample.txt"
check "Brent with slot on the sample (289 models)" "$OUT/brent_9_0_3_sample.txt" "$HERE/ref/brent_9_0_3_sample.txt"
if awk '$6 !~ /^(sup|excl)/ {bad=1} END {exit bad}' "$OUT/e9s_0.txt" "$OUT/e9s_1.txt"; then echo "OK no instance of the sample passes the Brent test"; else echo "FAIL an instance passes or aborts"; fail=1; fi

# 7. (10,0,2,I,13)  ||  falsified Brent target
( cd "$OUT" && NIN=10 R=2 J=13 SAMPLE=25000 ./enum 2> s10.err ) &
QD=8 "$OUT/brent_n" "$OUT/bm9s.txt" 3 0 20 0 > "$OUT/t3_9.txt" 2> /dev/null
wait
check "(10,0,2,I,13) representatives and every 25000th representative" "$OUT/s10.err" "$HERE/ref/enum_10_0_2_sample.err"
awk '{print $6}' "$OUT/t3_9.txt" | sed 's/^sup.*/sup/' | sort | uniq -c > "$OUT/brent_9_0_3_target3.txt"
check "falsified target 3 reproduced" "$OUT/brent_9_0_3_target3.txt" "$HERE/ref/brent_9_0_3_target3.txt"
n3=$(awk '$6 ~ /^FOUND/' "$OUT/t3_9.txt" | wc -l)
if [ "$n3" -gt 0 ]; then echo "OK falsified target 3 (instead of 8): $n3 instances pass"; else echo "FAIL falsified target 3 not detected"; fail=1; fi

end=$(date +%s)
echo "wall time $((end - start)) s"
if [ $fail -eq 0 ]; then echo "ALL CHECKS PASSED"; else echo "SOME CHECKS FAILED"; fi
exit $fail
