#!/usr/bin/env bash
# Calibration with the left factors fixed to those of Hopcroft-Kerr schemes ("left first").
# Needs python-sat. Wall time < 12 min (4 parallel jobs, 600 s each at most).
cd "$(dirname "$0")"
H3=erkundung/katalog-export/bausteine/3x2x3-r15-z-hk3.json
H4=erkundung/katalog-export/bausteine/3x2x4-r20-z-hk4.json
H5=verfahren/3x2x5-r25-hk71.json
sat() {  # sat <seconds> <m> <r> [args]
  local lim=$1; shift
  timeout "$lim" python3 sat_klein.py "$@" | grep -v ' start$'
  [ ${PIPESTATUS[0]} -eq 124 ] && echo "m=$1 r=$2 ${*:3} TIMEOUT after $lim s"
}
{ sat 600 3 15 --links $H3; sat 600 3 14 --links $H3 --drop 0; } > links_a.log &
sat 600 4 20 --links $H4 > links_b.log &
sat 600 4 19 --links $H4 --drop 0 > links_c.log &
sat 600 5 25 --links $H5 > links_d.log &
wait
cat links_a.log links_b.log links_c.log links_d.log > links.log
rm -f links_a.log links_b.log links_c.log links_d.log
cat links.log
