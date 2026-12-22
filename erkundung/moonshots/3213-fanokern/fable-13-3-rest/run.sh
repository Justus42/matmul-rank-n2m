#!/bin/sh
# Reproduces all runs of the report (Python 3.10+, standard library only).
# Needs the repository checkout: reads verfahren/, erkundung/steigung-fuenf/pappus/
# and the neighbouring folders 69-gegen-65-pruefer, frobenius-pruefer and
# chatgpt-13-3-pi-vier-rest.  Total time below one minute.
set -e
cd "$(dirname "$0")"
{
  echo "=== run 1: lemmas on the known binary algorithms"
  python3 lauf1.py
  echo "=== run 2: product spans with two packets and active Omega products"
  python3 lauf2.py 40
  echo "=== run 3: colour quotient inequality on the rest register of pi' = 4"
  python3 lauf3.py
} > lauf.txt 2>&1
echo "wrote lauf.txt and rest-nach-farbquotient.jsonl"
