#!/bin/sh
# Reproduces all runs of the report (Python 3.10+, standard library only).
# Total time about ten minutes; lauf7.py alone takes about eight.
set -e
cd "$(dirname "$0")"
{
  echo "=== lauf1: invariants and frame profiles of known binary algorithms"
  python3 lauf1.py
  echo "=== lauf2: flip walks (no flip on equal outputs occurs)"
  python3 lauf2.py 1
  echo "=== lauf3: degree identity on padded product spans"
  python3 lauf3.py 1
  echo "=== lauf4: frame profile against theta on padded product spans"
  python3 lauf4.py 1
  echo "=== lauf5: dependence of the frame profile on the rank one basis"
  python3 lauf5.py 1
  echo "=== lauf6: GF(4) control; pair bases; theta against d"
  python3 lauf6.py 1
  echo "=== lauf7: walk on product spans of length 5m, m = 3, 4, 5"
  python3 lauf7.py 1 150
} > lauf.txt 2>&1
