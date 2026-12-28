#!/bin/sh
# Reproduces the computations of report opus-14-3-h6-slot.
#   sh run.sh     all checks, at most two processes at a time, about 20 minutes on two cores
# Return code 0 only if every check passes.
set -u
cd "$(dirname "$0")" || exit 1
B=$(mktemp -d) || exit 1
trap 'rm -rf "$B"' EXIT INT TERM
FAIL=0
ok()  { echo "OK   $*"; }
bad() { echo "FAIL $*"; FAIL=1; }
CXX=${CXX:-g++}
$CXX -O2 -std=c++17 -o "$B/slot" src/slot.cpp || exit 1
unset PYTHONPATH PIP_TARGET
PY="python3 -I -B"
S="$B/slot"
OLD=../opus-14-3-h6-gleichheit
cmpref() { # name file
    if cmp -s "$2" "ref/$1.txt"; then ok "matches ref/$1.txt"; else bad "differs from ref/$1.txt"; fi
}
field() { sed -n "s/.* $1=\([0-9]*\).*/\1/p" "$2" | head -1; }
hist() { grep '^H ' "$@" | awk '{c[$2" "$3]+=substr($4,7)} END {for (k in c) print k, c[k]}' | sort; }

# 1. j = 10 (d = 4): orbit representatives with Lemma A (option disj), Fall I and II (extra = 1).
#    In parallel: the checks for d = 1, 2, 3 against the old program quot.cpp and its references.
"$S" 4 1 disj enum list=0 out="$B/r4.txt" > "$B/enum4.txt" 2>/dev/null &
(
  # 2. d = 1, 2, 3 with the new program: same orbit counts and survivors as quot.cpp
  for d in 1 2; do
      "$S" $d 1 list=200 > "$B/d$d.txt" 2>/dev/null
      "$S" $d 1 allu list=0 > "$B/d${d}a.txt" 2>/dev/null
  done
  "$S" 3 1 list=0 > "$B/d3.txt" 2>/dev/null
  "$S" 3 1 allu list=0 > "$B/d3a.txt" 2>/dev/null
  "$S" 3 1 disj list=0 > "$B/d3d.txt" 2>/dev/null
  # 3. second implementation (verify.py of the previous report) on the passing configurations, d = 2
  $PY $OLD/src/verify.py surv 2 "$B/d2.txt" | tail -1 > "$B/v2.txt"
  # 4. canonical forms: invariant under random elements of GL(A) x GL(Qbar)
  "$S" 2 1 canoncheck=20 > "$B/cc2.txt"; "$S" 3 1 canoncheck=5 > "$B/cc3.txt"
  # 5. elimination check: solution spaces U_kappa agree with a full elimination of all columns
  "$S" 2 1 checku list=0 > "$B/cu2.txt" 2>/dev/null
) &
wait
cmpref enum4 "$B/enum4.txt"
sha256sum "$B/r4.txt" | awk '{print $1}' > "$B/r4.sha"
cmpref r4_sha256 "$B/r4.sha"
cmpref d1 "$B/d1.txt"; cmpref d2 "$B/d2.txt"; cmpref d3 "$B/d3.txt"
for d in 1 2; do
    a=$(field reps "$B/d$d.txt") ; b=$(field reps $OLD/ref/d$d.txt)
    s=$(field survivors "$B/d$d.txt"); t=$(field survivors $OLD/ref/d$d.txt)
    [ "$a $s" = "$b $t" ] && ok "d = $d: $a orbits, $s pass, as quot.cpp" || bad "d = $d: $a/$s against $b/$t"
    [ "$(hist "$B/d${d}a.txt")" = "$(hist $OLD/ref/d$d.txt)" ] && ok "d = $d: best spans (allu) as quot.cpp" || bad "d = $d: best spans differ"
done
a=$(field reps "$B/d3.txt"); s=$(field survivors "$B/d3.txt")
[ "$a $s" = "426 0" ] && ok "d = 3: 426 orbits, none passes, as quot.cpp" || bad "d = 3: $a/$s"
[ "$(hist "$B/d3a.txt")" = "$(hist $OLD/ref/d3_p0.txt $OLD/ref/d3_p1.txt)" ] && ok "d = 3: best spans (allu) as quot.cpp" || bad "d = 3: best spans differ"
[ "$(field reps "$B/d3d.txt") $(field survivors "$B/d3d.txt")" = "426 0" ] && ok "d = 3 with Lemma A: same 426 orbits" || bad "d = 3 with Lemma A"
n=$(awk '{print $3}' "$B/v2.txt")
grep -q "surv lines $n br $n ind $n ls $n\$" "$B/v2.txt" && [ "$n" = 65 ] \
    && ok "verify.py confirms all 65 passing configurations of slot.cpp for d = 2" || bad "verify.py d = 2: $(cat "$B/v2.txt")"
grep -q 'bad=0$' "$B/cc2.txt" && grep -q 'bad=0$' "$B/cc3.txt" && ok "canonical forms d = 2, 3: $(cat "$B/cc2.txt"); $(cat "$B/cc3.txt")" || bad "canoncheck d = 2, 3"
grep -q 'checku bad=0' "$B/cu2.txt" && ok "d = 2: solution spaces agree with full elimination" || bad "checku d = 2"

# 6. the test for j = 10 in two parts: no slot configuration passes
"$S" 4 1 disj in="$B/r4.txt" part=0/2 list=0 > "$B/d4_p0.txt" 2>/dev/null &
"$S" 4 1 disj in="$B/r4.txt" part=1/2 list=0 > "$B/d4_p1.txt" 2>/dev/null &
wait
cmpref d4_p0 "$B/d4_p0.txt"; cmpref d4_p1 "$B/d4_p1.txt"
s=$(( $(field survivors "$B/d4_p0.txt") + $(field survivors "$B/d4_p1.txt") ))
[ "$s" = 0 ] && ok "j = 10: none of the 85018 slot configurations passes" || bad "j = 10: $s configurations pass"

# 7. the verbatim test of quot.cpp on two representatives agrees with the new test (best span over all u)
for r in 2560 0; do "$S" 4 1 disj in="$B/r4.txt" part=$r/85018 quottest list=0 > "$B/q$r.txt" 2>/dev/null & done
wait
for r in 2560 0; do
    "$S" 4 1 disj in="$B/r4.txt" part=$r/85018 allu list=0 > "$B/a$r.txt" 2>/dev/null
    [ "$(hist "$B/q$r.txt")" = "$(hist "$B/a$r.txt")" ] && [ "$(field survivors "$B/q$r.txt")" = 0 ] \
        && ok "rep $r: quot.cpp test and new test agree: $(hist "$B/q$r.txt")" || bad "rep $r: $(hist "$B/q$r.txt") against $(hist "$B/a$r.txt")"
done

# 8. falsified condition: with two dimensions less in (BR), representative 2560 passes;
#    verify.py finds that its span misses the target by two dimensions
"$S" 4 1 disj in="$B/r4.txt" part=2560/85018 slack=2 list=1 > "$B/sl.txt" 2>/dev/null
cmpref slack2_rep2560 "$B/sl.txt"
[ "$(field survivors "$B/sl.txt")" = 1 ] && ok "falsified (BR): representative 2560 passes" || bad "falsified (BR)"
$PY $OLD/src/verify.py surv 4 "$B/sl.txt" > "$B/vsl.txt"
grep -q 'span 4 of 6$' "$B/vsl.txt" && grep -q 'surv lines 1 br 0 ind 1 ls 1$' "$B/vsl.txt" \
    && ok "verify.py: representative 2560 reaches span 4 of 6 there, (BR) fails" || bad "verify.py on falsified survivor: $(cat "$B/vsl.txt")"
[ "$(field survivors "$B/a2560.txt")" = 0 ] && ok "true condition: representative 2560 fails" || bad "representative 2560 with true condition"

# 9. further checks for d = 4: canonical forms, elimination, control without (BR)
"$S" 4 1 disj in="$B/r4.txt" canoncheck=1 > "$B/cc4.txt"
grep -q 'images=85018 bad=0$' "$B/cc4.txt" && ok "d = 4: $(cat "$B/cc4.txt")" || bad "canoncheck d = 4: $(cat "$B/cc4.txt")"
"$S" 4 1 disj in="$B/r4.txt" checku part=1/2000 list=0 > "$B/cu4.txt" 2>/dev/null
grep -q 'checku bad=0' "$B/cu4.txt" && ok "d = 4 (part 1/2000): solution spaces agree with full elimination" || bad "checku d = 4"
"$S" 4 1 disj in="$B/r4.txt" nobr part=0/2000 list=0 > "$B/nobr.txt" 2>/dev/null
[ "$(field survivors "$B/nobr.txt")" -gt 0 ] && ok "without (BR): $(field survivors "$B/nobr.txt") configurations of part 0/2000 pass" || bad "control without (BR)"

# 10. register, falsified reference, checksums
$PY src/register.py $OLD/ref/register.txt "$B/d4_p0.txt,$B/d4_p1.txt" > "$B/register.txt"
cmpref register "$B/register.txt"
sed 's/survivors=0/survivors=1/' ref/d4_p0.txt > "$B/fake.txt"
cmp -s "$B/fake.txt" "$B/d4_p0.txt" && bad "falsified reference accepted" || ok "falsified reference rejected"
sha256sum -c SHA256SUMS > /dev/null 2>&1 && ok "SHA256SUMS" || bad "SHA256SUMS"
[ $FAIL = 0 ] && echo "ALL CHECKS PASSED" || echo "SOME CHECK FAILED"
exit $FAIL
