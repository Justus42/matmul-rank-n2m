#!/bin/sh
# Runs all checks of the report; every block takes well under a minute.
set -e
cd "$(dirname "$0")"
python3 datensatz.py > lauf-datensatz.txt 2>&1
python3 zaehlung.py > lauf-zaehlung.txt 2>&1
python3 ../fable-beweisarchitektur/relationen.py > lauf-relationen.txt 2>&1
tail -n 3 lauf-datensatz.txt lauf-zaehlung.txt lauf-relationen.txt
