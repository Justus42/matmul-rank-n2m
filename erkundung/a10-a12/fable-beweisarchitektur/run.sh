#!/bin/sh
# Runs the three checks of the report from the repository root or from here.
set -e
cd "$(dirname "$0")"
{
  python3 binaer_woerterbuch.py
  python3 struktur.py
  python3 relationen.py
} > lauf.txt 2>&1
cat lauf.txt
