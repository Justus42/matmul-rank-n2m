#!/bin/bash
# Ridge sweep: residual and parameter size of ridge optima as lam -> 0.
cd "$(dirname "$0")"
om=$1; g=$2; h=$3; st=$4; out=ergebnisse/ridge-$om$g$h.jsonl
for lam in 1e-2 1e-3 1e-4 1e-5 1e-6 1e-7 1e-8; do
  timeout 1700 python3 suche.py --N 5 --omega $om --g $g --h $h --starts $st --lam $lam --maxfev 3000 --seed 31 >> $out
done
