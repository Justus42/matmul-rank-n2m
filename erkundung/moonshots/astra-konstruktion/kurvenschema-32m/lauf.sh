#!/bin/bash
# Main N=5 search runs (each block < 30 min). Output: ergebnisse/haupt.jsonl
cd "$(dirname "$0")"
run() { timeout 1700 python3 suche.py --N 5 "$@" >> ergebnisse/haupt.jsonl; }
run --omega 1 --g 1 --h 1 --starts 24 --seed 11 &
run --omega 1 --g 2 --h 1 --starts 24 --seed 12 &
run --omega 2 --g 1 --h 1 --starts 24 --seed 13 &
run --omega 1 --g 1 --h 0 --starts 24 --seed 10 &
wait
# (2,2,2): one start takes ~10 min, so run with per-start output (seeds 17,18,19, stopped at the time limit)
for sd in 17 18 19; do timeout 1700 python3 suche.py --N 5 --omega 2 --g 2 --h 2 --starts 6 --seed $sd --maxfev 3000 -v > ergebnisse/haupt-222-einzeln-$sd.txt & done
run --omega 1 --g 1 --h 1 --starts 8 --seed 21 --lam 1e-6 &
run --omega 2 --g 1 --h 1 --starts 8 --seed 23 --lam 1e-6 &
wait
# chosen at discretion
timeout 1700 python3 suche.py --N 5 --omega 1 --g 1 --h 2 --starts 10 --seed 16 >> ergebnisse/haupt.jsonl
