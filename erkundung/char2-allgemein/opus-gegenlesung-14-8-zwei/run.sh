#!/bin/sh
# Own checks of the review opus-gegenlesung-14-8-zwei.
# Step 1 regenerates the representative lists of the two report folders with their own
# programs (needed only for the comparisons); steps 2-5 are own programs; step 6 runs
# their simcost.cpp on other orbit representatives.
# Output: ausgabe.txt in this folder (overwritten).  Runtime about 8 minutes on 4 cores.
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
UZ="$HERE/../chatgpt-14-8-u-zwei"
DE="$HERE/../chatgpt-14-8-d-eins"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
export PYTHONSAFEPATH=1
export PYTHONHASHSEED=0
OUT="$HERE/ausgabe.txt"
: > "$OUT"
log() { printf '%s\n' "$*" >> "$OUT"; }

# 1. lists of the report folders (their programs, run in a copy)
mkdir "$TMP/uz" "$TMP/de" "$TMP/dq"
cp "$UZ/linear/search.py" "$UZ/linear/check.cpp" "$TMP/uz/"
cp "$DE/linear/search.py" "$DE/linear/check.cpp" "$DE/linear/full-output.cpp" "$TMP/de/"
cp "$DE/quad/q3.cpp" "$TMP/dq/"
mkdir "$TMP/alt"
cp "$DE/linear/orbits.py" "$DE/linear/simcost.cpp" "$TMP/alt/"
( cd "$TMP/uz" && python3 search.py > /dev/null && g++ -O3 -std=c++17 check.cpp -o check && ./check > /dev/null )
( cd "$TMP/de" && python3 search.py > /dev/null && g++ -O3 -std=c++17 check.cpp -o check && ./check > /dev/null \
  && g++ -O3 -std=c++17 full-output.cpp -o full-output && ./full-output > /dev/null )
( cd "$TMP/dq" && g++ -O3 -std=c++17 q3.cpp -o q3 && ./q3 > q3.txt 2> /dev/null )
log "== lists of the report folders: UZ product-rest $(wc -l < "$TMP/uz/product-rest.txt"), DE product-rest $(wc -l < "$TMP/de/product-rest.txt"), DE full-output-rest $(wc -l < "$TMP/de/full-output-rest.txt"), q3 representatives $(wc -l < "$TMP/dq/q3.txt")"

# 2. own programs
for p in linreg o18 quadreg; do g++ -O3 -std=c++17 -I"$HERE" "$HERE/$p.cpp" -o "$TMP/$p"; done
cd "$TMP"

# 3. linear register: bound 24 on all Q, bound 23 on the seven representative Q (in parallel)
./linreg 24 uz/product-rest.txt de/full-output-rest.txt > l24.txt 2>&1 &
P24=$!
mkdir b23 && ( cd b23 && ../linreg -23 ../de/product-rest.txt ../de/full-output-rest.txt > ../l23.txt 2>&1 ) &
P23=$!
# 4. quadratic register c = 4 and c = 3, with the control that swaps z0^2 and z1^2
./quadreg 2 0 > q2.txt 2>&1
./quadreg 2 1 > q2s.txt 2>&1
./quadreg 3 0 dq/q3.txt > q3.txt 2>&1
wait $P24
wait $P23
log "== linreg 24"; cat l24.txt >> "$OUT"
log "== linreg 23 (representative Q only)"; cat l23.txt >> "$OUT"
log "== quadreg 2 (c = 4)"; cat q2.txt >> "$OUT"
log "== quadreg 2 1 (control)"; cat q2s.txt >> "$OUT"
log "== quadreg 3 (c = 3)"; cat q3.txt >> "$OUT"

# 5. full output lift (O18) for u = 3 with Y' = Y_pure on all final linear tables
log "== o18 on lin-final-24.txt (all key parts)"
./o18 7 < lin-final-24.txt | tail -4 >> "$OUT"
log "== o18 on lin-final-24.txt (key r only: product-space test with Y pure)"
./o18 0 < lin-final-24.txt | tail -4 >> "$OUT"
log "== o18 on the 62 tables of de/full-output-rest.txt"
awk '{ for (k = 1; k <= 4; k++) { x = $k; y = 0; for (i = 0; i < 3; i++) for (g = 0; g < 6; g++) if (int(x / 2^(6*i+g)) % 2 == 1) y += 2^(3*g+i); printf "%s%d", (k == 1 ? "-1 1 " : " "), y } printf "\n" }' \
  de/full-output-rest.txt > dot62.txt
./o18 7 < dot62.txt >> "$OUT"
awk '$2 == 1' lin-final-24.txt > f24rep.txt
cmp -s f24rep.txt b23/lin-final-23.txt && log "final tables on the representatives: bound 24 and bound 23 identical ($(wc -l < f24rep.txt))" || log "final tables on the representatives: bound 24 and bound 23 differ"

# 6. point coupling of DE (their simcost.cpp) on other orbit representatives (largest key instead of smallest)
cd "$TMP/alt"
awk '{print $1,$2,$3,$4}' ../de/full-output-rest.txt > product-reps.txt
sed 's/k=min(left)/k=max(left)/' orbits.py > orbits-max.py
log "== DE simcost on alternative representatives"
python3 orbits-max.py >> "$OUT"
g++ -O3 -std=c++17 simcost.cpp -o simcost
./simcost | grep -v ' : ' >> "$OUT"
test ! -s simcost-rest.txt && log "simcost-rest.txt empty"
log "== end"
