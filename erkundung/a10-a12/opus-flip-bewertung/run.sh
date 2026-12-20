#!/bin/bash
# Außerhalb der Stufen, ungeprüft, kein Status.
# Scored flip choice vs random flip graph walk on known targets.
# Every block runs 4 processes in parallel and lasts at most about 16 minutes.
# Usage: ./run.sh STEP   (STEP = bau | kal | a | b | c | d | d2 | tab)
set -e
cd "$(dirname "$0")"
V_ZUF="zufall:"
V_S1P="s1k4b1:-K 4 -B 1 -S 1"      # near-reduction score, prefer higher
V_S1M="s1k4bm1:-K 4 -B -1 -S 1"    # same score, prefer lower
V_S3="s3k4b4:-K 4 -B 4 -S 3"       # reduction lookahead (two-term Brent residual of rank one)
case "$1" in
bau)
  mkdir -p bin start
  gcc -O3 -march=native -DP=2 -o bin/fgb2 fgb.c -lm
  gcc -O3 -march=native -DP=3 -o bin/fgb3 fgb.c -lm
  python3 startpunkte.py start
  # fixed inflated start points (plus moves + 10^6 flips without reduction, then sweep)
  bin/fgb2 start/m10-gf2-5p5.txt x -s 2 --addplus 6 --scramble 1000000 --dump start/m10-gf2-auf52.txt
  bin/fgb2 start/m16-gf2-bin79.txt x -s 4 --addplus 3 --scramble 1000000 --dump start/m16-gf2-auf81.txt
  python3 ../../flipgraph-m10/brent.py start/*.txt ;;
kal)   # calibration (m = 4, 5 from the standard algorithm, --naive)
  python3 treiber.py kal-m4 start/m4-gf2-hk4.txt 2 20 20 1-4 "zufall:--naive" "s1k4b05:--naive -K 4 -B 0.5 -S 1" "s1k4b2:--naive -K 4 -B 2 -S 1" "s2k4b05:--naive -K 4 -B 0.5 -S 2" "s1k8b1:--naive -K 8 -B 1 -S 1" "k4b0:--naive -K 4 -B 0 -S 1"
  python3 treiber.py kal-m5 start/m5-gf2-hk5.txt 2 25 60 1-8 "zufall:--naive" "k4b0:--naive -K 4 -B 0 -S 1" "s1k4b1:--naive -K 4 -B 1 -S 1" "s1k8b4:--naive -K 8 -B 4 -S 1" "s2k4b1:--naive -K 4 -B 1 -S 2"
  python3 treiber.py kal-m5b start/m5-gf2-hk5.txt 2 25 60 1-8 "s3k4b4:--naive -K 4 -B 4 -S 3" "s1k4bm1:--naive -K 4 -B -1 -S 1" "s2k4bm1:--naive -K 4 -B -1 -S 2" ;;
a)  # <3,2,6> over GF(2): standard algorithm 36 -> 30
  python3 treiber.py a-m6 start/m6-gf2-hk3hk3.txt 2 30 120 1-8 "$V_ZUF--naive" "${V_S1P} --naive" "${V_S1M} --naive" "${V_S3} --naive" ;;
b)  # <3,2,10> over GF(2): inflated 52 -> 50
  python3 treiber.py b-m10 start/m10-gf2-auf52.txt 2 50 120 1-8 "$V_ZUF" "$V_S1P" "$V_S1M" "$V_S3" ;;
c)  # <3,2,16> over GF(2): inflated binary 79 (81) -> 79
  python3 treiber.py c-m16 start/m16-gf2-auf81.txt 2 79 120 1-8 "$V_ZUF" "$V_S1P" "$V_S1M" "$V_S3" ;;
d)  # hard: <3,2,16> GF(2) HK 80 -> 79 (a binary 79 is known: binaryTerms16)
  python3 treiber.py d-m16hk start/m16-gf2-4x4.txt 2 79 600 1-2 "$V_ZUF" "$V_S3" ;;
d2) # not run (gate not passed): <3,2,13> GF(3) HK 65 -> 64
  python3 treiber.py d-m13gf3 start/m13-gf3-4p4p5.txt 3 64 600 1-2 "$V_ZUF" "$V_S3" ;;
tab)
  python3 auswertung.py > tabellen.md ;;
esac
