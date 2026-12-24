#!/bin/sh
# Reproduction of opus-14-8-d2: simultaneous Omega selection for the h=7 D2
# classes (models same-7-7, diff-3-5, diff-3-7) and for the linear h=6 branch,
# with counter-checks.  Two jobs run in parallel at every stage.
# Exit code 0 only if every output equals ref/.
# Usage: sh run.sh            compare with ref/
#        sh run.sh --write    rewrite ref/ (only for the author)
set -eu

src=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
up=$(CDPATH= cd -- "$src/.." && pwd)
build=$(mktemp -d "${TMPDIR:-/tmp}/opus-14-8-d2.XXXXXXXX")
trap 'rm -rf "$build"' 0
trap 'exit 1' HUP INT TERM
CXX=${CXX:-c++}
PY=${PYTHON:-python3}
start=$(date +%s)
mode=${1:-}
models="same-7-7 diff-3-5 diff-3-7"
orbits="$up/codex-14-8-schluss/data/h6-orbits.tsv"

"$CXX" -std=c++17 -O3 -o "$build/gen" "$src/gen.cpp"
"$CXX" -std=c++17 -O3 -o "$build/simul" "$src/simul.cpp"
"$CXX" -std=c++17 -O3 -o "$build/h6sim" "$src/h6sim.cpp"

cd "$build"
mkdir out g
"$PY" -B "$src/models.py" > out/models.txt

# inputs taken over: models and Y-tables of opus-14-8-siebener (compared by
# checksum with its ref/), pass lists from its ref/lift-*.txt, the h=6
# orbit register of codex-14-8-schluss
{
    if cmp -s out/models.txt "$up/opus-14-8-siebener/ref/models.txt"; then
        echo "models.txt SAME as opus-14-8-siebener/ref/models.txt"
    else
        echo "models.txt DIFF from opus-14-8-siebener/ref/models.txt"
    fi
    printf 'h6-orbits.tsv cksum %s\n' "$(cksum < "$orbits")"
} > out/inputs.txt

# stage A: Y-tables of the three D2 models || instances of the h=6 branch
( for m in $models; do "$build/gen" "$m" < out/models.txt > /dev/null 2>&1; done ) &
"$PY" -B "$src/h6inst.py" "$orbits" > h6inst.txt
wait
for m in $models; do
    c=$(cksum < "ytables-$m.txt")
    if grep -q "^$c ytables-$m.txt\$" "$up/opus-14-8-siebener/ref/ytables.cksum"; then r=SAME; else r=DIFF; fi
    printf '%s ytables-%s.txt %s as opus-14-8-siebener/ref/ytables.cksum\n' "$c" "$m" "$r"
done >> out/inputs.txt
printf 'h6inst.txt cksum %s\n' "$(cksum < h6inst.txt)" >> out/inputs.txt
grep '^STAT' h6inst.txt > out/h6-stat.txt

# the h=6 counters against codex-14-8-schluss/ref/linear.txt: target rank,
# block sets, enlarged kernels, output spaces, passing block sets
awk 'FNR == 1 { f++ }
     f == 1 && $1 == "STAT" { k = $2 " " $3 " " $4 " " $5 " " $6; ours[k] = $7 " " $8 " " $9 " " $10 " " $11 }
     f == 2 && ($1 == "1" || $1 == "2") && NF == 13 && $6 ~ /^[0-9]+$/ { k = $1 " " $2 " " $3 " " $4 " " $5; codex[k] = $6 " " $7 " " $8 " " $9 " " $11 }
     END { for (k in codex) { n++; if (ours[k] == codex[k]) same++; else print "DIFF " k }
           printf "codex tables %d same %d\n", n, same }' \
    out/h6-stat.txt "$up/codex-14-8-schluss/ref/linear.txt" | sort > out/h6-codex.txt

for m in $models; do
    awk '$1 == "TABLE" { split($14, a, "/"); split($16, b, "/"); if (a[1] > 0 || b[1] > 0) print $4, a[1], b[1] }' \
        "$up/opus-14-8-siebener/ref/lift-$m.txt" > "out/pass-$m.txt"
done

# stage B: h=7, every model in two interleaved parts
for m in $models; do
    for r in 0 1; do
        "$build/simul" out/models.txt "$m" "out/pass-$m.txt" "-part=$r/2" > "part-$m-$r.txt" 2> /dev/null &
    done
    wait
    cat "part-$m-0.txt" "part-$m-1.txt" > "out/simul-$m.txt"
done
awk '$1 == "SUMMARY" { k = $2; for (i = 3; i < NF; i += 2) s[k, $i] += $(i + 1); n[k] = 1 }
     END { for (k in n) printf "%s tables %d local-u2 %d simul-u2 %d local-u1 %d simul-u1 %d keyspaces %d pair %d full %d\n",
           k, s[k, "tables"], s[k, "local-u2"], s[k, "simul-u2"], s[k, "local-u1"], s[k, "simul-u1"],
           s[k, "keyspaces"], s[k, "pair"], s[k, "full"] }' out/simul-*.txt | sort > out/h7-summary.txt
# stage 5 reproduces the lift counters of opus-14-8-siebener
awk 'FNR == 1 { f++ }
     f == 1 { s2[$1] = $9; s1[$1] = $11 }
     f == 2 && ($1 in s2) { printf "%s local-u2 %d lift-u2 %d local-u1 %d lift-u1 %d %s\n", $1, $5, s2[$1], $9, s1[$1],
                            ($5 == s2[$1] && $9 == s1[$1]) ? "SAME" : "DIFF" }' \
    "$up/opus-14-8-siebener/ref/summary.txt" out/h7-summary.txt > out/h7-siebener.txt

# stage C: h=6, two parts (identical instances in the same part), merged by
# instance number; table verdicts; direct check of the witnesses
for r in 0 1; do
    "$build/h6sim" "-part=$r/2" < h6inst.txt > "h6-$r.txt" 2> /dev/null &
done
wait
cat h6-0.txt h6-1.txt | grep -E '^(WITNESS|INST) ' | sort -s -n -k 2,2 > out/h6sim.txt
awk '$1 == "INST" { k = $3 " " $4 " " $5 " " $6 " " $7; if (!(k in n)) order[++m] = k; n[k]++; r = $NF
                    if (r != "local") a[k]++; if (r == "full" || r == "PASS" || r == "UNDECIDED") b[k]++
                    if (r == "PASS") c[k]++; if (r == "UNDECIDED") d[k]++ }
     END { for (j = 1; j <= m; j++) { k = order[j]
             v = c[k] ? "witness" : (d[k] ? "undecided" : "excluded")
             printf "%s instances %d after-local %d after-pair %d pass %d undecided %d %s\n", k, n[k], a[k], b[k], c[k], d[k], v } }' \
    out/h6sim.txt | sort -k 1,1 -k 2n -k 3n -k 4n -k 5n > out/h6-tables.txt
awk '{ v[$1 " " $NF]++ } END { for (k in v) print k, v[k] }' out/h6-tables.txt | sort > out/h6-summary.txt
grep '^WITNESS' out/h6sim.txt > witnesses.txt
"$PY" -B "$src/h6inst.py" "$orbits" witnesses.txt > out/h6-verify.txt

# stage D: counter-checks.  Weakened conditions (simrank: v-rank N-1;
# simclosure: closure ignores point 7; simbudget: budget 27-u+1; simcap:
# caps and padding off) and equivalent variants (simlb: stage-5 lower bounds
# off; nobound2: room bound off; noforbid: no forbidden siblings; simphi:
# first annihilator only (h=7); nopair:
# stage 6a off; pointcheck: stage 5 against lift.cpp).  SAME/DIFF compares
# with the run without fault; witnesses of h=7 are re-checked on the raw rows
# under the same weakening, witnesses of h=6 by h6inst.py without weakening.
head -n 15 out/pass-diff-3-5.txt > g/h7s.txt
awk '/^INST/ { no++ } /^STAT/ { next } no >= 1 && no <= 100' h6inst.txt > g/h6s.txt
h7norm() { sed 's/ keyspaces.*//' "$1"; }
h7probe() {  # fault
    "$build/simul" out/models.txt diff-3-5 g/h7s.txt "-fault=$1" > "g/h7-$1.txt" 2> /dev/null
    if cmp -s g/h7-ref.txt "g/h7-$1.txt"; then r=SAME; else r=DIFF; fi
    h7norm g/h7-ref.txt > g/n7a.txt
    h7norm "g/h7-$1.txt" > g/n7b.txt
    if cmp -s g/n7a.txt g/n7b.txt; then rn=SAME; else rn=DIFF; fi
    printf 'h7 %s %s verdicts %s witnesses %d check-ok %d check-fail %d\n' "$1" "$r" "$rn" \
        "$(grep -c '^WITNESS' "g/h7-$1.txt" || true)" "$(grep -c 'check ok' "g/h7-$1.txt" || true)" \
        "$(grep -c 'check FAIL' "g/h7-$1.txt" || true)" > "g/res-h7-$1.txt"
}
h6probe() {  # fault
    "$build/h6sim" "-fault=$1" < g/h6s.txt > "g/h6-$1.txt" 2> /dev/null
    grep '^INST' "g/h6-$1.txt" > "g/h6i-$1.txt"
    if cmp -s g/h6i-ref.txt "g/h6i-$1.txt"; then r=SAME; else r=DIFF; fi
    grep '^WITNESS' "g/h6-$1.txt" > "g/w-$1.txt" || true
    "$PY" -B "$src/h6inst.py" "$orbits" "g/w-$1.txt" > "g/v-$1.txt"
    printf 'h6 %s %s witnesses %d verify-ok %d verify-fail %d\n' "$1" "$r" "$(grep -c . "g/w-$1.txt" || true)" \
        "$(grep -c ' ok ' "g/v-$1.txt" || true)" "$(grep -c ' FAIL ' "g/v-$1.txt" || true)" > "g/res-h6-$1.txt"
}
(
    "$build/simul" out/models.txt diff-3-5 g/h7s.txt > g/h7-ref.txt 2> /dev/null
    for f in simrank simclosure simbudget simlb nobound2 noforbid simphi; do h7probe "$f"; done
    "$build/simul" out/models.txt diff-3-5 g/h7s.txt -nopair > g/h7-nopair.txt 2> /dev/null
    h7norm g/h7-ref.txt > g/n7a.txt
    h7norm g/h7-nopair.txt > g/n7b.txt
    if cmp -s g/n7a.txt g/n7b.txt; then r=SAME; else r=DIFF; fi
    printf 'h7 nopair verdicts %s\n' "$r" > g/res-h7-nopair.txt
    "$build/simul" out/models.txt diff-3-5 g/h7s.txt -pointcheck > g/h7-pc.txt 2> /dev/null
    printf 'h7 %s\n' "$(grep '^SUMMARY' g/h7-pc.txt | sed 's/.* pointcheck/pointcheck/')" > g/res-h7-pointcheck.txt
) &
(
    "$build/h6sim" < g/h6s.txt > g/h6-ref.txt 2> /dev/null
    grep '^INST' g/h6-ref.txt > g/h6i-ref.txt
    for f in simrank simclosure simbudget simlb nobound2 noforbid; do h6probe "$f"; done
    "$build/h6sim" -nopair < g/h6s.txt > g/h6-nopair.txt 2> /dev/null
    sed 's/-> pair$/-> full/' g/h6i-ref.txt > g/n6a.txt
    grep '^INST' g/h6-nopair.txt | sed 's/-> pair$/-> full/' > g/n6b.txt
    if cmp -s g/n6a.txt g/n6b.txt; then r=SAME; else r=DIFF; fi
    printf 'h6 nopair verdicts %s\n' "$r" > g/res-h6-nopair.txt
) &
wait
cat g/res-h7-simrank.txt g/res-h7-simclosure.txt g/res-h7-simbudget.txt g/res-h7-simlb.txt g/res-h7-nobound2.txt \
    g/res-h7-noforbid.txt g/res-h7-simphi.txt g/res-h7-nopair.txt g/res-h7-pointcheck.txt \
    g/res-h6-simrank.txt g/res-h6-simclosure.txt g/res-h6-simbudget.txt g/res-h6-simlb.txt g/res-h6-nobound2.txt \
    g/res-h6-noforbid.txt g/res-h6-nopair.txt > out/gegenproben.txt

if [ "$mode" = "--write" ]; then
    mkdir -p "$src/ref"
    cp out/* "$src/ref/"
    printf '%s\n' 'ref/ neu geschrieben.'
else
    for f in out/*; do
        diff -u "$src/ref/${f#out/}" "$f"
    done
    printf '%s\n' 'Referenzvergleich identisch.'
fi
printf 'Laufzeit: %s s\n' "$(( $(date +%s) - start ))"
