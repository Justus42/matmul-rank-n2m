#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
o=$(mktemp)
trap 'rm -f "$o"' 0 HUP INT TERM
python3 -c 'import sys,runpy; sys.path.insert(0,"."); runpy.run_path("defect.py",run_name="__main__"); runpy.run_path("pencil_examples.py",run_name="__main__"); runpy.run_path("certificate.py",run_name="__main__")' > "$o"
diff -u reference.txt "$o"
cat "$o"
