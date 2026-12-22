#!/bin/sh
# Reproduction for opus56-moonshot-m14-m15.  Python 3 standard library only.
# Wall time about ten minutes on four cores (the m = 15 cases and the plane
# quotients run in parallel).
set -eu
cd "$(dirname "$0")"
python3 quotlemma_control.py > quotlemma_control.out
python3 planes15_check.py > planes15_check.out
python3 mark15.py control > control.out &
for i in 0 1 2 3; do python3 mark15.py m15 "$i" > "m15-case$i.out" & done
for i in 0 1 2; do python3 planes15.py "$i" > "planes15-case$i.out" & done
wait
cat quotlemma_control.out planes15_check.out control.out
for i in 0 1 2 3; do grep -v '^TERMINAL' "m15-case$i.out"; done
cat planes15-case0.out planes15-case1.out planes15-case2.out
