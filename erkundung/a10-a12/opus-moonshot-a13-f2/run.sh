#!/bin/sh
# Python 3.10+, standard library only. Each block well under 30 minutes
# (measured: ungleichungen < 5 s, rahmen 45 s, rahmen --full about 10 min, kontrolle < 10 s, rest_b1 4 s).
set -eu
cd "$(dirname "$0")"
timeout 1700 python3 -I ungleichungen.py > ungleichungen.log
timeout 1700 python3 -I rahmen.py 17 > rahmen.log
timeout 1700 python3 -I rahmen.py 17 --full > rahmen_full.log
timeout 1700 python3 -I kontrolle.py > kontrolle.log
timeout 1700 python3 -I rest_b1.py > rest_b1.log
# Astra's original program, unchanged, for comparison with its stored run.log
(cd ../codex-astra-a11-a12-f2 && timeout 1700 python3 -I test.py) > astra_neu.log
diff ../codex-astra-a11-a12-f2/run.log astra_neu.log && echo "astra test.py: output identical to stored run.log"
