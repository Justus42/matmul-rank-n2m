#!/usr/bin/env bash
# Own checks of this review. Writes zaehlung.txt and hebung_nachbau.txt next to this script.
# dot-laeufe.sh (Dot's four run.sh, about five minutes) is run separately.
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
cd "$here"
python3 -I zaehlung.py > zaehlung.txt
python3 -I hebung_nachbau.py > hebung_nachbau.txt
echo "done: zaehlung.txt, hebung_nachbau.txt"
