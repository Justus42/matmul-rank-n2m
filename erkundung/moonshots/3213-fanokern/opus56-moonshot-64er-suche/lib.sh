#!/bin/bash
# Library of optimal binary spans for widths 3..8: flip-graph walks (fg.c of the repo) from the
# standard algorithm to length 5k, one run per seed.  Output lib/k<k>_s<seed>.fg
cd "$(dirname "$0")"
job(){ k=$1; s=$2; t=$3; ./fg $k lib/std$k.fg lib/k${k}_s$s.fg $((5*k)) $s $t 100000 3 > lib/k${k}_s$s.log 2>&1; }
export -f job
{ for s in $(seq 1 60); do echo "3 $s 5"; echo "4 $s 10"; done
  for s in $(seq 1 40); do echo "5 $s 25"; done
  for s in $(seq 1 24); do echo "6 $s 60"; echo "7 $s 90"; echo "8 $s 120"; done; } | xargs -P 4 -n 3 bash -c 'job "$@"' _
