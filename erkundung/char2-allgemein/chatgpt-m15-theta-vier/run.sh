#!/bin/sh
# Reproduces the pure sextet register (k_H = 15, m' = 15) of chatgpt-m15-theta-vier.md
# and runs the counter-checks. POSIX sh; needs a C++17 compiler and python3.
# Exit code 0 iff every comparison with ref/ succeeds.
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
WORK=$(mktemp -d "${TMPDIR:-/tmp}/m15v.XXXXXX")
trap 'rm -rf "$WORK"' EXIT HUP INT TERM
CXX=${CXX:-g++}
PY=${PYTHON:-python3}
LC_ALL=C; export LC_ALL

fail() { echo "FAIL: $*" >&2; exit 1; }
same() { cmp -s "$1" "$2" || { diff "$1" "$2" | head -20 >&2; fail "$3"; }; }

echo "[1] build"
"$CXX" -O2 -std=c++17 -o "$WORK/sext15" "$HERE/src/sext15.cpp"

# run <c> <mode> <nparts> <stride> <name>: parallel parts, sorted stdout, summed stderr summary
run() {
  pids=""
  p=0
  while [ "$p" -lt "$3" ]; do
    "$WORK/sext15" "$1" 25 "$2" "$p" "$3" "$4" > "$WORK/$5.o$p" 2> "$WORK/$5.e$p" &
    pids="$pids $!"
    p=$((p + 1))
  done
  for q in $pids; do wait "$q" || fail "sext15 $1 $2 part failed"; done
  cat "$WORK/$5".o* | sort > "$WORK/$5.txt"
  # stderr: add up the counters and the target histogram of all parts
  awk '/^T /{ for(i=2;i<=NF;i+=2) s[i]+=$i; for(i=1;i<=NF;i+=2) lab[i]=$i; n=NF }
       /^histogram/{ for(i=3;i<=NF;i++) if($i ~ /^[0-9]+:[0-9]+$/){ split($i,a,":"); h[a[1]+0]+=a[2] } }
       END{ line=""; for(i=1;i<=n;i+=2) line=line (i>1?" ":"") lab[i] " " s[i+1]; print line;
            for(k=0;k<=45;k++) if(k in h) printf "%d:%d\n", k, h[k] }' "$WORK/$5".e* > "$WORK/$5.sum"
  head -n1 "$WORK/$5.e0" | sed 's/ part=.*//' > "$WORK/$5.head"
}

echo "[2] register c=4 (two moving labels) and [3] c=3 (three moving labels, three parts), in parallel"
( run 4 0 1 9000 c4 ) & pc4=$!
run 3 0 3 40000 c3
wait "$pc4" || fail "c=4 register failed"
same "$WORK/c4.txt" "$HERE/ref/c4.txt" "c=4 survivors/rejected sample differ from ref"
same "$WORK/c4.sum" "$HERE/ref/c4.sum" "c=4 counters differ from ref"
same "$WORK/c4.head" "$HERE/ref/c4.head" "c=4 header differs from ref"
same "$WORK/c3.txt" "$HERE/ref/c3.txt" "c=3 survivors/rejected sample differ from ref"
same "$WORK/c3.sum" "$HERE/ref/c3.sum" "c=3 counters differ from ref"
same "$WORK/c3.head" "$HERE/ref/c3.head" "c=3 header differs from ref"

echo "[4] survivor summary per relation table and u=2 plane test"
cat "$WORK/c4.txt" "$WORK/c3.txt" | grep -v '^R ' > "$WORK/surv.txt"
awk -F'|' '{split($1,h," "); key=h[1]" c="h[2]" T="$2; n[key]++; if($3 !~ / 0$/) u[key]++}
           END{for(k in n) printf "%s models %d u2-models %d\n", k, n[k], u[k]+0}' "$WORK/surv.txt" | sort > "$WORK/tables.txt"
same "$WORK/tables.txt" "$HERE/ref/tables.txt" "table summary differs from ref"
cat "$WORK/tables.txt"

echo "[5] counter-check B runs in the background: mutated models on c=4"
#   mode 1: chi independent per moving label (drops the common chi of theta-drei 4)
#   mode 2: k_H = 15 condition det M(v) != 0 dropped
#   mode 3: J2 swap in rho dropped (wrong model)
( run 4 1 1 0 c4m1 ) & pm1=$!
( run 4 2 1 0 c4m2 ) & pm2=$!
( run 4 3 1 0 c4m3 ) & pm3=$!

echo "[6] counter-check A: independent recomputation (python, other parametrisation, det by evaluation in GF(256))"
cat "$WORK/c4.txt" "$WORK/c3.txt" > "$WORK/all.txt"
"$PY" -I "$HERE/check/verify.py" "$WORK/all.txt"

echo "    waiting for counter-check B"
wait "$pm1" || fail "mode 1 run failed"
wait "$pm2" || fail "mode 2 run failed"
wait "$pm3" || fail "mode 3 run failed"
grep -v '^R ' "$WORK/c4.txt" > "$WORK/m0.txt"
for m in 1 2 3; do
  same "$WORK/c4m$m.txt" "$HERE/ref/c4-mode$m.txt" "c=4 mode $m survivors differ from their ref"
  same "$WORK/c4m$m.sum" "$HERE/ref/c4-mode$m.sum" "c=4 mode $m counters differ from their ref"
  if cmp -s "$WORK/c4m$m.sum" "$WORK/c4.sum"; then fail "mode $m did not change the counters"; fi
  echo "    mode $m: $(wc -l < "$WORK/c4m$m.txt") full spans (mode 0: $(wc -l < "$WORK/m0.txt"))"
done
# relaxations 1 and 2 must keep every mode-0 survivor
for m in 1 2; do
  sed 's/ | planes.*//' "$WORK/c4m$m.txt" | sort > "$WORK/m$m.k"
  sed 's/ | planes.*//' "$WORK/m0.txt" | sort > "$WORK/m0.k"
  [ -z "$(comm -23 "$WORK/m0.k" "$WORK/m$m.k")" ] || fail "relaxation $m lost a mode-0 survivor"
done

echo "[7] counter-check C: orbit cover counts equal Gaussian binomials"
g() { n=$1; num=1; den=1; i=0; while [ $i -lt 3 ]; do num=$((num * ((1 << (n - i)) - 1))); den=$((den * ((1 << (i + 1)) - 1))); i=$((i + 1)); done; echo $((num / den)); }
grep -q "Qspaces=$(g 6) " "$WORK/c4.head" || fail "c=4 Q count"
grep -q "Qspaces=$(g 9) " "$WORK/c3.head" || fail "c=3 Q count"
grep -q "families=42 " "$WORK/c4.head" || fail "c=4 family count"
grep -q "families=168 " "$WORK/c3.head" || fail "c=3 family count"

echo "ALL CHECKS PASSED"
