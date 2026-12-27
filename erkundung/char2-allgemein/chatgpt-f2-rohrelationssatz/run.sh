#!/bin/sh
set -eu
cd "$(dirname "$0")"
D=$(mktemp -d)
trap 'rm -rf "$D"' EXIT HUP INT TERM
export PYTHONSAFEPATH=1
sha256sum -c ref/input.sha256
sed -n '16p;63p' input/11-r15-B26.txt | cmp - input/11-r15-B26-two.txt
for t in price rmax oldrestrict tiny qm_register qm_price maximal lineprice planeprice controls cut11 lift11; do
 c++ -O3 -march=native -std=c++17 "src/$t.cpp" -o "$D/$t"
done
check() {
 tag=$1; shift
 "$@" >"$D/$tag.txt" 2>"$D/$tag.log"
 cmp "ref/$tag.txt" "$D/$tag.txt"
 cmp "ref/$tag.log" "$D/$tag.log"
 printf '%s: Referenzen gleich\n' "$tag"
}
for n in 11-r15-B26 11-r15-B25 11-r14-B24 17-r15-B26 17-r15-B25 17-r14-B24; do
 nr=$(printf '%s' "$n" | cut -c1-2); r=$(printf '%s' "$n" | cut -c5-6)
 check "price-$n" "$D/price" "$nr" "$r" "input/$n.txt"
 check "rmax-$n" "$D/rmax" "$r" 0 "input/$n.txt"
done
for n in theta-r15-mixed1 theta-r15-mixed2 theta-r14-mixed1 theta-r14-mixed2; do
 r=$(printf '%s' "$n" | cut -c8-9)
 check "rmax-$n" "$D/rmax" "$r" 1 "input/$n.txt"
done
for u in 1 2; do
 check "oldrestrict$u" "$D/oldrestrict" "$u" "input/theta-r15-mixed$u.txt"
 check "tiny$u" "$D/tiny" "$u" "input/theta-r15-mixed$u.txt"
done
check qmreg "$D/qm_register" 25 5
check maximal "$D/maximal" "$D/qmreg.txt"
check line "$D/lineprice" "$D/qmreg.txt"
check plane "$D/planeprice" "$D/qmreg.txt"
check qmprice "$D/qm_price" "$D/qmreg.txt" & a=$!
# Independent optional test of both remaining Nr11 cut models, in parallel.
"$D/cut11" 11 15 2 input/11-r15-B26-two.txt >"$D/cut11.raw" 2>"$D/cut11.log" & b=$!
wait "$a"; wait "$b"
awk '/^MARK / || /^KEEP / && !seen[$2]++' "$D/cut11.raw" >"$D/cut11.txt"
cmp ref/cut11.txt "$D/cut11.txt"
cmp ref/cut11.log "$D/cut11.log"
printf 'cut11: Referenzen gleich\n'
check lift11 "$D/lift11" "$D/cut11.raw"
check controls "$D/controls"
python3 src/independent.py >"$D/independent.txt"
cmp ref/independent.txt "$D/independent.txt"
python3 src/summary.py "$D"
printf 'Alle Referenzen identisch.\n'
