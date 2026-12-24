#!/bin/sh
# Reproduction of opus-14-8-siebener: models, Y-tables, joint lift, two-point
# cut and counter-checks.  Exit code 0 only if every output equals ref/.
# Usage: sh run.sh            compare with ref/
#        sh run.sh --write    rewrite ref/ (only for the author)
set -eu

src=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
build=$(mktemp -d "${TMPDIR:-/tmp}/opus-14-8.XXXXXXXX")
trap 'rm -rf "$build"' 0
trap 'exit 1' HUP INT TERM
CXX=${CXX:-c++}
PY=${PYTHON:-python3}
start=$(date +%s)
mode=${1:-}

"$CXX" -std=c++17 -O3 -o "$build/gen" "$src/gen.cpp"
"$CXX" -std=c++17 -O3 -o "$build/lift" "$src/lift.cpp"
"$CXX" -std=c++17 -O3 -I "$src" -o "$build/check" "$src/check.cpp"

cd "$build"
mkdir out
"$PY" -B "$src/models.py" > out/models.txt

# Y-tables (all six models); the tables themselves are compared by checksum
"$build/gen" < out/models.txt > out/gen.txt 2> /dev/null
for m in same-7-7 diff-3-5 diff-3-7 D3-3 D3-2-3 D3-2-7; do
    cksum < "ytables-$m.txt" | sed "s/\$/ ytables-$m.txt/"
done > out/ytables.cksum

# direct polynomial check of the Omega and block kernels
"$build/check" out/models.txt > out/check.txt

# joint lift, every model in four interleaved parts running in parallel
for m in same-7-7 diff-3-5 diff-3-7 D3-3 D3-2-3 D3-2-7; do
    for r in 0 1 2 3; do
        "$build/lift" out/models.txt "$m" "-part=$r/4" > "part-$m-$r.txt" &
    done
    wait
    cat "part-$m-0.txt" "part-$m-1.txt" "part-$m-2.txt" "part-$m-3.txt" > "out/lift-$m.txt"
done
awk '$1 == "SUMMARY" { k = $2; for (i = 3; i < NF; i += 2) s[k, $i] += $(i + 1); n[k] = 1 }
     END { for (k in n) printf "%s capped %d tables %d universal %d lift-u2 %d lift-u1 %d\n",
           k, s[k, "capped"], s[k, "tables"], s[k, "universal"], s[k, "lift-u2"], s[k, "lift-u1"] }' \
    out/lift-*.txt | sort > out/summary.txt

# two-point branch in the projected shared-right cut, and the codex control
"$PY" -B "$src/twopoint.py" > out/twopoint.txt
"$PY" -B "$src/twopoint.py" -codex > out/twopoint-codex.txt

# counter-checks: every filter stage once falsified; record whether the
# comparison with the unfalsified output sees it (DIFF), or the run aborts
probe() {  # label reference command...
    label=$1; reference=$2; shift 2
    if "$@" > probe.out 2> /dev/null; then
        if cmp -s probe.out "$reference"; then r=SAME; else r=DIFF; fi
    else
        r=ABORT
    fi
    printf '%s %s\n' "$label" "$r" >> "$build/out/gegenproben.txt"
}
: > "$build/out/gegenproben.txt"
mkdir g s
cd g
for m in D3-3 diff-3-7; do
    "$build/gen" "$m" < ../out/models.txt > "ref-$m.txt" 2> /dev/null
    cat "ytables-$m.txt" >> "ref-$m.txt"
done
for f in minor h0 h7 f4; do
    for m in D3-3 diff-3-7; do
        if "$build/gen" "$m" "-fault=$f" < ../out/models.txt > probe.gen 2> /dev/null; then
            cat probe.gen "ytables-$m.txt" > probe.all
            if cmp -s probe.all "ref-$m.txt"; then r=SAME; else r=DIFF; fi
        else
            r=ABORT
        fi
        printf '%s %s\n' "gen $f $m" "$r" >> "$build/out/gegenproben.txt"
    done
done
cd ../s
cp ../out/models.txt .
head -n 200 ../ytables-diff-3-5.txt > ytables-diff-3-5.txt
head -n 30 ../ytables-D3-3.txt > ytables-D3-3.txt
for m in diff-3-5 D3-3; do "$build/lift" models.txt "$m" > "ref-$m.txt"; done
for f in universal omega lT normal xi single rank price; do
    for m in diff-3-5 D3-3; do
        probe "lift $f $m" "ref-$m.txt" "$build/lift" models.txt "$m" "-fault=$f"
    done
done
cd ..
for f in f2 chi blocks onenormal rank; do
    probe "twopoint $f" out/twopoint.txt "$PY" -B "$src/twopoint.py" "-fault=$f"
done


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
