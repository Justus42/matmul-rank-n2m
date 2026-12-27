#!/bin/sh
# Reproduces the computations of report opus-14-3-h6-rho-eins-rest.
#   sh run.sh            default checks, at most two processes at a time, about 3 minutes
#   FULL=a sh run.sh     full search r = 0 (W = 0), quarters 0 and 1 in parallel, about 17 minutes
#   FULL=b sh run.sh     full search r = 0 (W = 0), quarters 2 and 3 in parallel, about 17 minutes
# Return code 0 only if every check passes.
set -u
cd "$(dirname "$0")" || exit 1
B=$(mktemp -d) || exit 1
trap 'rm -rf "$B"' EXIT INT TERM
FAIL=0
ok()  { echo "OK   $*"; }
bad() { echo "FAIL $*"; FAIL=1; }
CXX=${CXX:-g++}
$CXX -O2 -std=c++17 -o "$B/csp" src/csp.cpp || exit 1
$CXX -O2 -std=c++17 -o "$B/gs" src/gensearch.cpp || exit 1
unset PYTHONPATH PIP_TARGET
PY="python3 -I -B"
cmpref() { # name file
    if cmp -s "$2" "ref/$1.txt"; then ok "matches ref/$1.txt"; else bad "differs from ref/$1.txt"; fi
}
surv() { sed -n 's/^W=.*survivors=//p' "$1"; }
histsum() { sed -n 's/^H .*count=//p' "$1" | awk '{s += $1} END {print s + 0}'; }
shacheck() { sha256sum -c SHA256SUMS > /dev/null 2>&1 && ok "SHA256SUMS" || bad "SHA256SUMS"; }
finish() {
    [ $FAIL = 0 ] && echo "ALL CHECKS PASSED" || echo "SOME CHECK FAILED"
    exit $FAIL
}

if [ "${FULL:-}" = a ] || [ "${FULL:-}" = b ]; then
    if [ "$FULL" = a ]; then P1=0; P2=1; else P1=2; P2=3; fi
    "$B/csp" 1 12 6 total=14 part=$P1/4 list=0 > "$B/w0_p$P1.txt" &
    "$B/csp" 1 12 6 total=14 part=$P2/4 list=0 > "$B/w0_p$P2.txt" &
    wait
    for p in $P1 $P2; do
        [ "$(surv "$B/w0_p$p.txt")" = "$(histsum "$B/w0_p$p.txt")" ] && ok "W=0 quarter $p: histogram sums to the survivor count" || bad "W=0 quarter $p histogram"
        cmpref w0_p$p "$B/w0_p$p.txt"
    done
    shacheck
    finish
fi

# 1. Lemma T': brute force over linear maps, tensor rank and line form agree
for w in 1 3 15; do
    $PY src/verify.py di $w 1 2000 > "$B/di$w.txt"
    grep -q 'disagreements 0$' "$B/di$w.txt" && ok "Lemma T' $(cat "$B/di$w.txt")" || bad "Lemma T' W=$w"
    cmpref di$w "$B/di$w.txt"
done

# 2. second implementation: csp.cpp and gensearch.cpp give the same number of configurations
for args in "1 6 3" "15 6 6 total=5" "3 8 5 total=8" "15 8 6" "3 6 6"; do
    a=$("$B/csp" $args list=0 | sed -n 's/^W=.*survivors=//p')
    g=$("$B/gs" $args list=0 2>/dev/null | sed -n 's/^W=.*survivors=//p')
    [ -n "$a" ] && [ "$a" = "$g" ] && ok "csp = gensearch on '$args': $a" || bad "csp '$a' != gensearch '$g' on '$args'"
done

# 3. full searches r = 1 (W = <point>) and r = 2 (W = plane), with histograms
"$B/csp" 3 12 6 total=12 list=0 > "$B/r1.txt" &
"$B/csp" 15 11 6 total=12 list=0 > "$B/r2.txt" &
wait
for x in r1 r2; do
    [ "$(surv "$B/$x.txt")" = "$(histsum "$B/$x.txt")" ] && ok "$x: histogram sums to the survivor count" || bad "$x histogram"
    cmpref $x "$B/$x.txt"
done

# 4. r = 0 (W = 0): two sample parts with survivors; verify.py re-checks the listed ones
"$B/csp" 1 12 6 total=14 part=3/200 list=20 > "$B/s3.txt" &
"$B/csp" 1 12 6 total=14 part=8/200 list=20 > "$B/s8.txt" &
wait
for p in 3 8; do
    cmpref sample_p$p "$B/s$p.txt"
    a=$($PY src/verify.py surv "$B/s$p.txt" 1 12 6 14)
    b=$($PY src/verify.py surv "$B/s$p.txt" 1 12 6 12)
    [ "$a" = "re-checked 20, all conditions hold 20" ] && ok "part $p/200, total 14: $a" || bad "part $p/200 total 14: $a"
    # Gegenprobe (falsified condition): total lowered to 12, as Lemma G' gives outside the tight cases
    [ "$b" = "re-checked 20, all conditions hold 0" ] && ok "part $p/200, total 12: $b" || bad "part $p/200 total 12: $b"
done

# 5. case table (Lemma G') from the histograms; r = 0 from the reference quarters (FULL=a, FULL=b)
$PY src/cases.py ref/w0_p0.txt,ref/w0_p1.txt,ref/w0_p2.txt,ref/w0_p3.txt "$B/r1.txt" "$B/r2.txt" > "$B/cases.txt"
cmpref cases "$B/cases.txt"
grep '^open' "$B/cases.txt"

# 6. Gegenprobe (falsified condition): without the total budget, W = 0 part 0/200 has configurations;
#    verify.py confirms 30 of them without the total budget and rejects all of them with total 14.
#    Gegenprobe (falsified condition): relmin lowered to 5 gives configurations in part 0/200.
"$B/csp" 1 12 6 part=0/200 list=30 > "$B/caps.txt" &
"$B/csp" 1 12 5 total=14 part=0/200 list=0 > "$B/rel5.txt" &
wait
cmpref caps0 "$B/caps.txt"
cmpref rel5 "$B/rel5.txt"
"$B/csp" 1 12 6 total=14 part=0/200 list=0 > "$B/p0.txt"
[ "$(surv "$B/p0.txt")" = 0 ] && ok "part 0/200 with all conditions: no configuration" || bad "part 0/200"
[ "$(surv "$B/caps.txt")" -gt 0 ] && ok "part 0/200 without total budget: $(surv "$B/caps.txt") configurations" || bad "caps only"
[ "$(surv "$B/rel5.txt")" -gt 0 ] && ok "part 0/200 with relmin 5: $(surv "$B/rel5.txt") configurations" || bad "relmin 5"
a=$($PY src/verify.py surv "$B/caps.txt" 1 12 6 1000)
b=$($PY src/verify.py surv "$B/caps.txt" 1 12 6 14)
[ "$a" = "re-checked 30, all conditions hold 30" ] && ok "verify.py without total: $a" || bad "verify.py without total: $a"
[ "$b" = "re-checked 30, all conditions hold 0" ] && ok "verify.py with total 14: $b" || bad "verify.py with total 14: $b"

# 7. Gegenprobe: a tampered reference is rejected
sed 's/survivors=17218/survivors=17217/' ref/r1.txt > "$B/tampered.txt"
cmp -s "$B/tampered.txt" "$B/r1.txt" && bad "tampered reference accepted" || ok "tampered reference rejected"

shacheck
finish
