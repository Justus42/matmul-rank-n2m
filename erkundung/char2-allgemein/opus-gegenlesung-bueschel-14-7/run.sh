#!/bin/sh
# Independent re-checks for opus-gegenlesung-bueschel-14-7.md.
# Standard library only. Runs the test programs of the two reports under
# review (each against its own ref.txt), then the own program gegen.py,
# and compares its output with ausgabe.txt.
set -eu
cd "$(dirname "$0")"
( cd ../chatgpt-bueschel-14-7 && sh run.sh )
( cd ../chatgpt-bueschel-r2 && bash run.sh )
PYTHONSAFEPATH=1 python3 gegen.py > beobachtet.txt
cmp beobachtet.txt ausgabe.txt
rm -f beobachtet.txt
echo 'gegen.py: Ausgabe identisch mit ausgabe.txt.'
