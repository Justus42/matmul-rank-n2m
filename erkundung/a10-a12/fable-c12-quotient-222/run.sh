#!/bin/sh
# Runs all checks of the report; the enumeration takes about four minutes.
set -e
cd "$(dirname "$0")"
python3 kontrolle_d.py > lauf-kontrolle.txt 2>&1
python3 konstanter_teil.py > lauf-konstanter-teil.txt 2>&1
tail -n 6 lauf-kontrolle.txt lauf-konstanter-teil.txt
