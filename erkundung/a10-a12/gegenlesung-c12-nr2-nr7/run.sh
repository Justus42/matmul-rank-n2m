#!/usr/bin/env bash
# Reruns both counter-checkers and compares with the stored outputs.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 -I nr2_grad.py | diff - nr2_grad.txt
python3 -I nr7_lokal.py | diff - nr7_lokal.txt
echo "both outputs reproduced"
