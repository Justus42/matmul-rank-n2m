#!/usr/bin/env bash
# Python 3.10+; sat_klein.py needs python-sat (pip install python-sat). Wall time < 30 min.
cd "$(dirname "$0")"
set -e
python3 kriterium.py > kriterium.log
python3 groesse.py > groesse.log
set +e
sat() {  # sat <seconds> <m> <r> [omega]
  local lim=$1; shift
  timeout "$lim" python3 sat_klein.py "$@"
  [ $? -eq 124 ] && echo "m=$1 r=$2 omega=${3:-None} TIMEOUT after $lim s"
}
{ sat 60 1 6; sat 60 1 5; sat 600 2 11; } > sat.log
# long runs in parallel, each limited to 1500 s
sat 1500 2 10 > sat_a.log &
sat 1500 3 15 > sat_b.log &
sat 1500 3 14 > sat_c.log &
sat 1500 2 11 2 > sat_d.log &
wait
cat sat_a.log sat_b.log sat_c.log sat_d.log >> sat.log
rm -f sat_a.log sat_b.log sat_c.log sat_d.log
cat kriterium.log groesse.log sat.log
