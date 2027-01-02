#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONSAFEPATH
export PYTHONDONTWRITEBYTECODE=1
python3 actual_universal.py
python3 actual_frames.py
python3 residual.py
python3 point_inequalities.py
python3 pair_observables.py
python3 witness_observables.py
python3 shrink_pair.py
python3 lp_check.py
