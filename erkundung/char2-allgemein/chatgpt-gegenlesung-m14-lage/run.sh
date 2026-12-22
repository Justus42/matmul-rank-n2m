#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
python3 independent.py > independent.out
cmp independent.out ref/independent.out
(cd opus-m14-f2-lage && sh run.sh --j3) > opus-run.out
cmp opus-run.out ref/opus-run.out
cmp opus-m14-f2-lage/adm-j3.out ref/adm-j3.out
echo 'Original (einschließlich --j3) und unabhängiger Prüfer: Referenzen identisch.'
