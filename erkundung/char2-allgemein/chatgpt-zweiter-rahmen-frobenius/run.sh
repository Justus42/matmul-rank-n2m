#!/bin/sh
set -eu
cd "$(dirname "$0")"
PYTHONSAFEPATH=1 python3 test.py > observed.txt
cmp observed.txt ref.txt
echo '10 Kontrollläufe stimmen mit der Referenz überein.'
