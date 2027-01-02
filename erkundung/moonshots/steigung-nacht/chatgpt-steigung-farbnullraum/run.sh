#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
out=$(mktemp)
trap 'rm -f "$out"' 0 HUP INT TERM
python3 -c 'import sys,runpy;sys.path.insert(0,".");runpy.run_path("pure_defect.py",run_name="__main__");runpy.run_path("local_model.py",run_name="__main__")' > "$out"
diff -u reference.txt "$out"
cat "$out"
