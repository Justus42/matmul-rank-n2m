#!/usr/bin/env bash
# Review gegenlesung-13-3-pi-drei-kern: own checks (Python 3, standard library).
set -euo pipefail
cd "$(dirname -- "$0")"
python3 k1_lemmata.py > k1_lemmata.txt
python3 k2_modelle.py > k2_modelle.txt
tail -n 1 k1_lemmata.txt
tail -n 1 k2_modelle.txt
