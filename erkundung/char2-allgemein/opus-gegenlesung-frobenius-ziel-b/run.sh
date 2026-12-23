#!/bin/sh
# Independent re-checks for opus-gegenlesung-frobenius-ziel-b.md.
# Standard library only. Runs the two original test programs of the reports
# under review, then the own program gegen.py; compares with ausgabe.txt.
set -eu
cd "$(dirname "$0")"
( cd ../chatgpt-zweiter-rahmen-frobenius && sh run.sh && rm -f observed.txt )
( cd ../chatgpt-14-7-ziel-b && sh run.sh && rm -f observed.txt )
PYTHONSAFEPATH=1 python3 gegen.py > beobachtet.txt
cmp beobachtet.txt ausgabe.txt
rm -f beobachtet.txt
echo 'gegen.py: Ausgabe identisch mit ausgabe.txt.'
