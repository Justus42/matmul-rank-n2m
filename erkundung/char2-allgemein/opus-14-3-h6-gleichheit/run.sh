#!/bin/sh
# Reproduces the computations of report opus-14-3-h6-gleichheit.
#   sh run.sh     all checks, at most two processes at a time, about 8 minutes
# Return code 0 only if every check passes.
set -u
cd "$(dirname "$0")" || exit 1
B=$(mktemp -d) || exit 1
trap 'rm -rf "$B"' EXIT INT TERM
FAIL=0
ok()  { echo "OK   $*"; }
bad() { echo "FAIL $*"; FAIL=1; }
CXX=${CXX:-g++}
$CXX -O2 -std=c++17 -o "$B/quot" src/quot.cpp || exit 1
unset PYTHONPATH PIP_TARGET
PY="python3 -I -B"
Q="$B/quot"
cmpref() { # name file
    if cmp -s "$2" "ref/$1.txt"; then ok "matches ref/$1.txt"; else bad "differs from ref/$1.txt"; fi
}
field() { sed -n "s/.* $1=\([0-9]*\).*/\1/p" "$2" | head -1; }

# 1. quotient test for d = 1, 2 (j = 13, 12), Fall I and II, with all passing configurations listed
"$Q" 1 1 list=100 > "$B/d1.txt" 2>/dev/null; cmpref d1 "$B/d1.txt"
"$Q" 2 1 list=200 > "$B/d2.txt" 2>/dev/null; cmpref d2 "$B/d2.txt"

# 2. quotient test for d = 3 (j = 11), Fall I and II, two halves in parallel: no configuration passes
"$Q" 3 1 part=0/2 list=0 > "$B/d3_p0.txt" 2>/dev/null &
"$Q" 3 1 part=1/2 list=0 > "$B/d3_p1.txt" 2>/dev/null &
wait
cmpref d3_p0 "$B/d3_p0.txt"; cmpref d3_p1 "$B/d3_p1.txt"
s=$(( $(field survivors "$B/d3_p0.txt") + $(field survivors "$B/d3_p1.txt") ))
[ "$s" = 0 ] && ok "j = 11: no slot configuration passes" || bad "j = 11: $s configurations pass"

# 3. second implementation: every listed passing configuration (d = 1, 2) is confirmed by verify.py
for d in 1 2; do
    $PY src/verify.py surv $d "$B/d$d.txt" | tail -1 > "$B/v$d.txt"
    n=$(awk '{print $3}' "$B/v$d.txt")
    grep -q "surv lines $n br $n ind $n ls $n\$" "$B/v$d.txt" && [ "$n" -gt 0 ] \
        && ok "verify.py confirms all $n passing configurations for d = $d" || bad "verify.py surv d = $d: $(cat "$B/v$d.txt")"
done

# 4. second implementation: per-shape counts of (BR), independence and (LS) agree
for k in 0 1 2; do
    "$Q" 1 1 dump=$k list=0 > "$B/dump1_$k.txt" 2>/dev/null
    $PY src/verify.py dump 1 "$B/dump1_$k.txt" 1 | tail -1 > "$B/vd.txt"
    grep -q 'checked 441 mismatches 0$' "$B/vd.txt" && ok "d = 1 rep $k: $(cat "$B/vd.txt")" || bad "d = 1 rep $k: $(cat "$B/vd.txt")"
done
"$Q" 2 1 dump=0 list=0 > "$B/dump2_0.txt" 2>/dev/null &
"$Q" 2 1 dump=7 list=0 > "$B/dump2_7.txt" 2>/dev/null &
wait
$PY src/verify.py dump 2 "$B/dump2_0.txt" 20 | tail -1 > "$B/vd0.txt" &
$PY src/verify.py dump 2 "$B/dump2_7.txt" 20 | tail -1 > "$B/vd7.txt" &
wait
for k in 0 7; do
    grep -q 'mismatches 0$' "$B/vd$k.txt" && ok "d = 2 rep $k: $(cat "$B/vd$k.txt")" || bad "d = 2 rep $k: $(cat "$B/vd$k.txt")"
done

# 5. orbit reduction: with GL(A) only, survival is constant on GL(A) x GL(Qbar)-orbits (d = 2)
"$Q" 2 1 noqsym enum list=1000 > "$B/reps2.txt" 2>/dev/null
"$Q" 2 1 noqsym list=100000 > "$B/d2q.txt" 2>/dev/null
$PY src/verify.py sym 2 "$B/reps2.txt" "$B/d2q.txt" "$B/d2.txt" > "$B/sym.txt"
grep -q 'inconsistent 0$' "$B/sym.txt" && ok "$(cat "$B/sym.txt")" || bad "$(cat "$B/sym.txt")"

# 6. falsified condition: with one dimension less required in (BR), slot configuration 44 (d = 3) passes;
#    verify.py finds that its span misses the target by one dimension
"$Q" 3 1 part=44/426 slack=1 list=1 > "$B/sl.txt" 2>/dev/null; cmpref slack1_rep44 "$B/sl.txt"
[ "$(field survivors "$B/sl.txt")" = 1 ] && ok "falsified (BR): configuration 44 passes" || bad "falsified (BR)"
$PY src/verify.py surv 3 "$B/sl.txt" > "$B/vsl.txt"
grep -q 'span 4 of 5$' "$B/vsl.txt" && grep -q 'surv lines 1 br 0 ind 1 ls 1$' "$B/vsl.txt" \
    && ok "verify.py: configuration 44 reaches span 4 of 5, (BR) fails" || bad "verify.py on falsified survivor: $(cat "$B/vsl.txt")"
"$Q" 3 1 part=44/426 list=1 > "$B/sl0.txt" 2>/dev/null
[ "$(field survivors "$B/sl0.txt")" = 0 ] && ok "true condition: configuration 44 fails" || bad "configuration 44 with true condition"

# 7. control: without (BR), (LS) and independence alone leave configurations (d = 3, one fortieth)
"$Q" 3 1 nobr part=0/40 list=0 > "$B/nobr.txt" 2>/dev/null
[ "$(field survivors "$B/nobr.txt")" -gt 0 ] && ok "without (BR): $(field survivors "$B/nobr.txt") configurations of part 0/40 pass" || bad "control without (BR)"

# 8. new register from the case table of opus-14-3-h6-rho-eins-rest
$PY src/register.py ../opus-14-3-h6-rho-eins-rest/ref/cases.txt "$B/d1.txt" "$B/d2.txt" "$B/d3_p0.txt,$B/d3_p1.txt" > "$B/register.txt"
cmpref register "$B/register.txt"

# 9. a falsified reference is rejected
sed 's/reps=426/reps=427/' ref/d3_p0.txt > "$B/fake.txt"
cmp -s "$B/fake.txt" "$B/d3_p0.txt" && bad "falsified reference accepted" || ok "falsified reference rejected"

sha256sum -c SHA256SUMS > /dev/null 2>&1 && ok "SHA256SUMS" || bad "SHA256SUMS"
[ $FAIL = 0 ] && echo "ALL CHECKS PASSED" || echo "SOME CHECK FAILED"
exit $FAIL
