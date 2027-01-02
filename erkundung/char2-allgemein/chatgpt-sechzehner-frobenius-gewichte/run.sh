#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONSAFEPATH
export PYTHONDONTWRITEBYTECODE=1
python3 direct_certificate.py
python3 weighted.py
python3 actual.py
python3 weighted_model.py
python3 actual_pair.py
python3 lp_check.py
