#!/bin/sh
# Reproduction of opus-14-8-kopplung: the joint second output relation mu in
# U_r for the three open tables of the linear h=6 branch with u=2.
# At most two jobs run at the same time.  Exit code 0 only if every output
# equals ref/.
# Usage: sh run.sh            compare with ref/
#        sh run.sh --write    rewrite ref/ (only for the author)
set -eu

src=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
up=$(CDPATH= cd -- "$src/.." && pwd)
build=$(mktemp -d "${TMPDIR:-/tmp}/opus-14-8-kopplung.XXXXXXXX")
trap 'rm -rf "$build"' 0
trap 'exit 1' HUP INT TERM
CXX=${CXX:-c++}
PY=${PYTHON:-python3}
start=$(date +%s)
mode=${1:-}
orbits="$up/codex-14-8-schluss/data/h6-orbits.tsv"
d2ref="$up/opus-14-8-d2/ref/h6sim.txt"
direct=146,148,177

"$CXX" -std=c++17 -O3 -o "$build/h6sim" "$up/opus-14-8-d2/h6sim.cpp"
"$CXX" -std=c++17 -O3 -o "$build/kopplsim" "$src/kopplsim.cpp"

cd "$build"
mkdir out
gen() { KOPPLUNG_MODE=$1 KOPPLUNG_DIRECT=$direct "$PY" -B "$src/kopplung.py" "$orbits" "$d2ref"; }

# inputs taken over
{
    printf 'h6-orbits.tsv cksum %s\n' "$(cksum < "$orbits")"
    printf 'opus-14-8-d2/ref/h6sim.txt cksum %s\n' "$(cksum < "$d2ref")"
    printf 'opus-14-8-d2/h6inst.py cksum %s\n' "$(cksum < "$up/opus-14-8-d2/h6inst.py")"
    printf 'opus-14-8-d2/h6sim.cpp cksum %s\n' "$(cksum < "$up/opus-14-8-d2/h6sim.cpp")"
    printf 'opus-14-8-d2/search.hpp cksum %s\n' "$(cksum < "$up/opus-14-8-d2/search.hpp")"
    printf 'opus-14-8-d2/common.hpp cksum %s\n' "$(cksum < "$up/opus-14-8-d2/common.hpp")"
} > out/inputs.txt

# stage 1: instances
gen plain > plain.txt
gen witness > witness.txt
gen check > out/check.txt
gen plan > plan.txt
grep -c '^INST' plain.txt witness.txt plan.txt | sed 's/^/instances /' > out/instances.txt
grep '^SAME' plan.txt >> out/instances.txt || true

# stage 2: the undoubled instances with h6sim of opus-14-8-d2 (must give
# its decisions) || the witness closures with mu; then the decision plan
# in two parts
"$build/h6sim" < plain.txt > out/plain.txt 2> /dev/null &
"$build/kopplsim" < witness.txt > out/witness.txt 2> /dev/null
wait
awk 'FNR == 1 { f++ }
     f == 1 && $1 == "INST" { split($8, a, ":"); ours[a[1]] = $NF }
     f == 2 && $1 == "INST" && ($2 in ours) { n++; if ($NF == ours[$2]) same++; else print "DIFF", $2, $NF, ours[$2] }
     END { printf "d2 instances %d same decision %d\n", n, same }' out/plain.txt "$d2ref" > out/plain-d2.txt
for r in 0 1; do
    "$build/kopplsim" -sizes=2,7 "-part=$r/2" < plan.txt > "plan-$r.txt" 2> /dev/null &
done
wait
cat plan-0.txt plan-1.txt > out/plan.txt

# summary: an output space is excluded iff its instance (direct) or every
# one of its cases is excluded; SAME lines inherit the decision
awk '$1 == "INST" { split($7, a, ":"); split(a[1], b, "."); k = b[1]; n[k]++
                    if ($0 ~ / -> PASS/ || $0 ~ / -> open/) pass[k]++
                    r = $0; sub(/.* -> /, "", r); sub(/ points.*/, "", r); res[k, r]++; rs[r] = 1 }
     $1 == "SAME" { same[$2] = $3 }
     END { for (k in n) { line = sprintf("space %s cases %d", k, n[k]);
                          for (r in rs) if ((k, r) in res) line = line sprintf(" %s %d", r, res[k, r]);
                          print line, (pass[k] ? "-> NOT EXCLUDED" : "-> excluded") }
           for (k in same) print "space " k " same as " same[k], (pass[same[k]] ? "-> NOT EXCLUDED" : "-> excluded") }' \
    out/plan.txt | sort -n -k2 > out/summary.txt

# per table: every u=2 output space of the table is excluded either by
# opus-14-8-d2 (reproduced above) or here
awk 'FNR == 1 { f++ }
     f == 1 && $1 == "INST" { split($8, a, ":"); t[a[1]] = $4 "," $5 "," $6 "," $7; d[a[1]] = $NF }
     f == 2 && $1 == "space" { e[$2] = ($NF == "excluded") }
     END { for (k in t) { tab[t[k]]++; if (d[k] != "PASS") ex2[t[k]]++; else { wit[t[k]]++; if (e[k]) exk[t[k]]++ } }
           for (x in tab) printf "table %s output-spaces %d excluded-d2 %d d2-witnesses %d excluded-coupling %d -> %s\n",
               x, tab[x], ex2[x], wit[x], exk[x], (ex2[x] + exk[x] == tab[x] ? "excluded" : "open") }' \
    out/plain.txt out/summary.txt | sort > out/tables.txt

# stage 3: counter-checks (two jobs at a time)
# (a) mu0: the witness closures without the second relation (copies with
#     mu = 0, mu column dropped): the d2 witnesses must come back (the
#     exclusion rests on the second relation)
# (b) equivalent search variants on output space 146 and the first 40 cases
#     of output space 7 (must give the same decisions)
# (c) output space 146 by both methods: the cases must all be excluded too
awk '/^(INST|SAME)/ { keep = ($7 ~ /^7\./) && ++k <= 40 } keep' plan.txt > sample.txt
awk '/^INST/ { keep = ($7 ~ /^146:/) } keep' plan.txt >> sample.txt
KOPPLUNG_DIRECT= KOPPLUNG_MODE=cases "$PY" -B "$src/kopplung.py" "$orbits" "$d2ref" 81.1024.65536.8224 \
    | awk '/^INST/ { keep = ($7 ~ /^146\./) } keep' > cases146.txt
"$build/kopplsim" -sizes=2,7 < sample.txt > base.txt 2> /dev/null &
awk -f "$src/mu0.awk" witness.txt > witness-mu0.txt
"$build/kopplsim" < witness-mu0.txt > g-mu0.txt 2> /dev/null
wait
"$build/kopplsim" -sizes=2,7 -fault=nobound2 < sample.txt > g-nobound2.txt 2> /dev/null &
"$build/kopplsim" -sizes=2,7 -fault=simlb < sample.txt > g-simlb.txt 2> /dev/null
wait
"$build/kopplsim" -sizes=2,7 -fault=noforbid < sample.txt > g-noforbid.txt 2> /dev/null &
"$build/kopplsim" -sizes=2,7 < cases146.txt > g-cases146.txt 2> /dev/null
wait
"$build/kopplsim" -sizes=7 < sample.txt > g-nosub.txt 2> /dev/null
{
    printf 'mu0 witness-closures: %s of %s PASS\n' "$(grep -c ' -> PASS' g-mu0.txt)" "$(grep -c '^INST' g-mu0.txt)"
    for g in nobound2 simlb noforbid; do
        if cmp -s base.txt "g-$g.txt"; then printf '%s SAME\n' "$g"; else printf '%s DIFF\n' "$g"; fi
    done
    dec() { sed 's/ points.*//' "$1" | awk '$1 == "INST" { r = $NF; print $2, (r == "PASS" ? "PASS" : "excluded") }'; }
    dec base.txt > d1.txt; dec g-nosub.txt > d2.txt
    if cmp -s d1.txt d2.txt; then echo "sizes 7 only: decisions SAME"; else echo "sizes 7 only: decisions DIFF"; fi
    printf 'space 146 by cases: %s cases, %s PASS\n' "$(grep -c '^INST' g-cases146.txt)" "$(grep -c ' -> PASS' g-cases146.txt || true)"
} > out/gegenproben.txt
grep '^WITNESS' g-mu0.txt > out/mu0-witnesses.txt || true

end=$(date +%s)
if [ "$mode" = "--write" ]; then
    mkdir -p "$src/ref"
    cp out/*.txt "$src/ref/"
    echo "ref/ rewritten"
else
    bad=0
    for f in out/*.txt; do
        b=$(basename "$f")
        if ! cmp -s "$f" "$src/ref/$b"; then echo "DIFF $b"; bad=1; fi
    done
    if [ "$bad" = 0 ]; then echo "Referenzvergleich identisch"; else echo "Referenzvergleich mit Abweichungen"; exit 1; fi
fi
echo "Laufzeit $((end - start)) s"
