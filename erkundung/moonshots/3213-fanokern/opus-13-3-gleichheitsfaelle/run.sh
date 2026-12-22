# Außerhalb der Stufen, ungeprüft, kein Status.
# Run with: bash run.sh
# Reproduces the computations of opus-13-3-gleichheitsfaelle.md (about 13 minutes on four cores).
# Optional argument "sat": also the SAT runs of section 6 (several more minutes per run).
set -e
cd "$(dirname "$0")"
OUT=${OUT:-out}
mkdir -p "$OUT"
python3 configs.py | tee "$OUT/configs.txt"
python3 test_rado.py | tee "$OUT/test_rado.txt"
python3 slist.py 1 2 > "$OUT/slist_12.txt"
python3 slist.py 1 1 > "$OUT/slist_11.txt"
gcc -O2 -o "$OUT/enumc" enumc.c
# w = 7: C and the independent Python implementation (filt.py) must agree
"$OUT/enumc" 7 1 2 "$OUT/slist_12.txt" > "$OUT/c7_12_0.txt"
"$OUT/enumc" 7 1 1 "$OUT/slist_11.txt" > "$OUT/c7_11_0.txt"
python3 run7.py 1 2 > "$OUT/py7_12.txt"
python3 run7.py 1 1 > "$OUT/py7_11.txt"
cat "$OUT"/c7_*.txt "$OUT"/py7_*.txt
# w = 6: case B in one part, case A in three parts, in parallel
"$OUT/enumc" 6 1 1 "$OUT/slist_11.txt" 1 0 > "$OUT/c6_11_0.txt" 2> "$OUT/c6_11_0_layouts.txt" &
for p in 0 1 2; do
  "$OUT/enumc" 6 1 2 "$OUT/slist_12.txt" 3 $p > "$OUT/c6_12_$p.txt" 2> "$OUT/c6_12_${p}_layouts.txt" &
done
wait
python3 collect.py "$OUT"/c6_1?_?.txt "$OUT"/c7_*_?.txt | tee "$OUT/summary.txt"
if [ "$1" = "sat" ]; then
  python3 smoke.py 7 1 5 5 8 2 0 1 2 | tee "$OUT/smoke.txt"
  for a in "1 2 6" "1 2 7" "1 1 6" "1 1 7"; do
    set -- $a
    python3 run2.py $1 $2 $3 all 100 | tee "$OUT/sat_$1$2_$3.txt"
  done
fi
