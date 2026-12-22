#!/bin/sh
# Reproduction for opus-m14-f2-lage.  Python 3 standard library only.
# About one second; the optional j = 3 scan (adm.py --j3) takes about 40 s.
set -eu
cd "$(dirname "$0")"
python3 profile.py > profile.out
python3 bilanz.py > bilanz.out
python3 adm.py > adm.out
if [ "${1:-}" = "--j3" ]; then
  python3 adm.py --j3 > adm-j3.out
fi
cat profile.out bilanz.out adm.out
