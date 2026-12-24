#!/bin/sh
# Reproduction of opus-14-8-sat8: binary normal form of the dim V_sat = 8
# branch, its classes, the cross-check against the 328 F4 masks, models,
# Y-tables, joint lift (lift.cpp), an independent universal span test
# (universal.py), a positive control and counter-checks.
# Exit code 0 only if every output equals ref/.  At most two processes run
# at the same time.
# Usage: sh run.sh            compare with ref/
#        sh run.sh --write    rewrite ref/ (only for the author)
set -eu

src=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
seb="$src/../opus-14-8-siebener"
dv="$src/../chatgpt-14-8-d-vier/register/f4-high.txt"
build=$(mktemp -d "${TMPDIR:-/tmp}/opus-14-8-sat8.XXXXXXXX")
trap 'rm -rf "$build"' 0
trap 'exit 1' HUP INT TERM
CXX=${CXX:-c++}
PY=${PYTHON:-python3}
start=$(date +%s)
mode=${1:-}
MODELS="I-1-0 I-4-0 I-4-2 I-5-0 II-1-0 II-1-2 II-2-0"
LIVE="I-1-0 I-4-2 I-5-0 II-1-2 II-2-0"

"$CXX" -std=c++17 -O3 -o "$build/gen" "$src/gen.cpp"
"$CXX" -std=c++17 -O3 -o "$build/lift" "$src/lift.cpp"
"$CXX" -std=c++17 -O3 -I "$src" -o "$build/check" "$src/check.cpp"

cd "$build"
mkdir out

# binary normal form: pencil classes, (nu, c) classes, F4 cross-check, models
"$PY" -B "$src/normal.py" > out/normal.txt
"$PY" -B "$src/ec.py" > out/ec.txt
"$PY" -B "$src/dvcheck.py" "$dv" > out/dvcheck.txt
"$PY" -B "$src/models8.py" > out/models.txt

# Y-tables (all seven models); the tables themselves are compared by checksum
"$build/gen" < out/models.txt > out/gen.txt 2> /dev/null
for m in $MODELS; do
    cksum < "ytables-$m.txt" | sed "s/\$/ ytables-$m.txt/"
done > out/ytables.cksum

# direct polynomial check of the Omega and block kernels
"$build/check" out/models.txt > out/check.txt

# joint lift with the universal span log (UNIV lines), two parts in parallel
for m in $LIVE; do
    for r in 0 1; do
        "$build/lift" out/models.txt "$m" -ulog "-part=$r/2" > "part-$m-$r.txt" &
    done
    wait
    cat "part-$m-0.txt" "part-$m-1.txt" > "lift-$m.txt"
    grep SUMMARY "lift-$m.txt" > "out/lift-$m.txt"
done
sumup() {
    awk '$1 == "SUMMARY" { k = $2; for (i = 3; i < NF; i += 2) s[k, $i] += $(i + 1); n[k] = 1 }
         END { for (k in n) printf "%s capped %d tables %d universal %d lift-u2 %d lift-u1 %d\n",
               k, s[k, "capped"], s[k, "tables"], s[k, "universal"], s[k, "lift-u2"], s[k, "lift-u1"] }' "$@" | sort
}
sumup out/lift-*.txt > out/summary.txt

# independent universal span test on every table, and per-table comparison
: > out/universal.txt
: > out/compare.txt
for m in $LIVE; do
    for r in 0 1; do
        "$PY" -B "$src/universal.py" "$m" "ytables-$m.txt" "-part=$r/2" > "univ-$m-$r.txt" &
    done
    wait
    cat "univ-$m-0.txt" "univ-$m-1.txt" | sort -n > "univ-$m.txt"
    awk -v m="$m" '{ n++; if ($4 == 0) p++; if (min == "" || $4 < min) min = $4
                     cd[$5]++; ph[$6]++ }
        END { printf "%s tables %d pass %d min-missing %d codim", m, n, p, min
              for (k = 0; k <= 40; k++) if (k in cd) printf " %d:%d", k, cd[k]
              printf " phimiss"
              for (k = -1; k <= 3; k++) if (k in ph) printf " %d:%d", k, ph[k]
              printf "\n" }' "univ-$m.txt" >> out/universal.txt
    awk '{ print $2, $3, $4 }' "univ-$m.txt" | sort > a.txt
    awk '$1 == "UNIV" { print $4, $6, $8 }' "lift-$m.txt" | sort > b.txt
    if cmp -s a.txt b.txt; then r=agree; else r=DISAGREE; fi
    printf '%s %s %s\n' "$m" "$r" "$(wc -l < a.txt | tr -d ' ')" >> out/compare.txt
done

# twisted tables (row GL2, inner GL2, model shift): rank and codimension
# must be unchanged; first 150 tables of every model
: > out/twist.txt
for m in $LIVE; do
    "$PY" -B "$src/universal.py" "$m" "ytables-$m.txt" 150 -twist > tw-a.txt &
    awk 'NR <= 150 { print $1, $3, $5 }' "univ-$m.txt" > tw-b.txt
    wait
    if cmp -s tw-a.txt tw-b.txt; then r=same; else r=DIFFERENT; fi
    printf '%s twist %s\n' "$m" "$r" >> out/twist.txt
done

# positive control: siebener model diff-3-5, first 400 tables, where the
# universal span is reachable for some tables
mkdir c
cd c
"$PY" -B "$seb/models.py" > models.txt
"$build/gen" diff-3-5 < models.txt > /dev/null 2>&1
head -n 400 ytables-diff-3-5.txt > t.txt
mv t.txt ytables-diff-3-5.txt
"$build/lift" models.txt diff-3-5 -ulog > lift.txt &
"$PY" -B "$src/universal.py" diff-3-5 ytables-diff-3-5.txt > univ.txt
wait
awk '{ print $2, $3, $4 }' univ.txt | sort > a.txt
awk '$1 == "UNIV" { print $4, $6, $8 }' lift.txt | sort > b.txt
if cmp -s a.txt b.txt; then r=agree; else r=DISAGREE; fi
{
    printf 'control diff-3-5 tables %s lift-python %s\n' "$(wc -l < a.txt | tr -d ' ')" "$r"
    printf 'control universal pass python %s lift %s\n' \
        "$(awk '$4 == 0' univ.txt | wc -l | tr -d ' ')" \
        "$(awk '$1 == "UNIV" && $8 == 0' lift.txt | wc -l | tr -d ' ')"
    for f in noomega noblocks nolambda; do
        printf 'control universal pass python -fault=%s %s\n' "$f" \
            "$("$PY" -B "$src/universal.py" diff-3-5 ytables-diff-3-5.txt "-fault=$f" | awk '$4 == 0' | wc -l | tr -d ' ')"
    done
} > ../out/control.txt
cd ..

# output lift without the universal stage (lift.cpp -fault=universal):
# the later stages alone, on every table
for m in $LIVE; do
    for r in 0 1; do
        "$build/lift" out/models.txt "$m" -fault=universal "-part=$r/2" > "nu-$m-$r.txt" &
    done
    wait
done
sumup nu-*.txt > out/nouniversal.txt
# deepest stage reached per block set, summed over all tables:
# 0 normal consistency, 1 xi, 2 single normal, 3 output rank, 4 point price, 5 pass
cat nu-*.txt | awk '$1 == "TABLE" { m = $2; n[m] = 1
        for (i = 1; i <= NF; i++) if ($i == "stages") {
            split($(i + 1), a, ":"); split($(i + 2), b, ":")
            for (k = 2; k <= 7; k++) { s2[m, k - 2] += a[k]; s1[m, k - 2] += b[k] } } }
    END { for (m in n) { printf "%s stages u2", m; for (k = 0; k < 6; k++) printf ":%d", s2[m, k]
                         printf " u1"; for (k = 0; k < 6; k++) printf ":%d", s1[m, k]; printf "\n" } }' \
    | sort >> out/nouniversal.txt

# counter-checks: every stage once falsified; record whether the comparison
# with the unfalsified output sees it (DIFF), or the run aborts (ABORT)
probe() {  # label reference command...
    label=$1; reference=$2; shift 2
    if "$@" > probe.out 2> /dev/null; then
        if cmp -s probe.out "$reference"; then r=SAME; else r=DIFF; fi
    else
        r=ABORT
    fi
    printf '%s %s\n' "$label" "$r" >> "$build/out/gegenproben.txt"
}
: > out/gegenproben.txt
for f in indep rank bstar; do
    probe "normal $f" out/normal.txt "$PY" -B "$src/normal.py" "-fault=$f"
done
probe "ec noshift" out/ec.txt "$PY" -B "$src/ec.py" -fault=noshift
probe "dvcheck all" out/dvcheck.txt "$PY" -B "$src/dvcheck.py" "$dv" -fault=all
mkdir g
cd g
"$PY" -B "$src/models8.py" -fault=noc > models-noc.txt
probe "models noc gen" ../out/gen.txt "$build/gen" < models-noc.txt
for m in I-5-0 II-1-2; do
    "$build/gen" "$m" < ../out/models.txt > "ref-$m.txt" 2> /dev/null
    cat "ytables-$m.txt" >> "ref-$m.txt"
done
for f in minor h0 h7 f4; do
    for m in I-5-0 II-1-2; do
        if "$build/gen" "$m" "-fault=$f" < ../out/models.txt > probe.gen 2> /dev/null; then
            cat probe.gen "ytables-$m.txt" > probe.all
            if cmp -s probe.all "ref-$m.txt"; then r=SAME; else r=DIFF; fi
        else
            r=ABORT
        fi
        printf '%s %s\n' "gen $f $m" "$r" >> "$build/out/gegenproben.txt"
    done
done
cd ..
mkdir s
cd s
cp ../out/models.txt .
for m in I-5-0 II-2-0; do
    head -n 150 "../ytables-$m.txt" > "ytables-$m.txt"
    "$build/lift" models.txt "$m" -ulog > "ref-$m.txt"
    "$PY" -B "$src/universal.py" "$m" "ytables-$m.txt" > "uref-$m.txt"
done
for f in universal omega lT; do
    for m in I-5-0 II-2-0; do
        probe "lift $f $m" "ref-$m.txt" "$build/lift" models.txt "$m" -ulog "-fault=$f"
    done
done
for f in noomega noblocks nolambda; do
    for m in I-5-0 II-2-0; do
        probe "universal $f $m" "uref-$m.txt" "$PY" -B "$src/universal.py" "$m" "ytables-$m.txt" "-fault=$f"
    done
done
cd ..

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
