#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LC_ALL=C PYTHONSAFEPATH=1
mkdir -p work
sha256sum -c ref/input.sha256
python3 src/upper.py >work/upper.out
python3 src/pure.py >work/hyper.out
python3 src/hyper1.py >work/pure1.out
python3 src/cases.py >work/cases.out
python3 src/fixedprep.py >work/fixedprep.out
c++ -O3 -std=c++17 src/lift.cpp -o work/lift
c++ -O3 -std=c++17 src/fixedsig.cpp -o work/fixedsig
c++ -O3 -std=c++17 src/p27target.cpp -o work/p27target
c++ -O3 -std=c++17 src/p26sig.cpp -o work/p26sig
c++ -O3 -std=c++17 src/lift27cut.cpp -o work/lift27cut
c++ -O3 -std=c++17 check/rawkernel.cpp -o work/rawkernel
work/lift 1000000 0 3 <work/search.txt >work/lift26.out
work/fixedsig <work/fixed.txt >work/fixedfull.out
work/p27target <work/search.txt >work/p27target.out
python3 src/tightprep.py >work/tightprep.out
work/fixedsig <work/tight.txt >work/tightsig.out
python3 src/p26forms.py
work/p26sig work/p26forms.txt <work/search.txt >work/p26sig.out
python3 - <<'PY'
from pathlib import Path
A=[l.split()for l in Path('work/p26sig.out').read_text().splitlines()]
Path('work/p26summary.out').write_text(f'P26 hyperplanes {len(A)} with target {sum(int(a[4])>0 for a in A)} signature spaces with target {sum(int(a[4])for a in A)}\n')
PY
# deliberately bounded negative-only search; LIMIT rows remain open.
work/lift27cut 1000000 3 4 <work/search.txt >work/lift27cut.out
work/rawkernel <input/models.txt >work/rawkernel.out
python3 check/independent.py >work/independent.out
if python3 check/false_upper.py >work/upperfalse.out; then echo 'wrong rank bound was not detected' >&2; exit 1; else rc=$?; [ "$rc" -eq 7 ] || exit "$rc"; fi
if work/fixedsig --false <work/tight.txt >work/fixedfalse.out; then echo 'omitting signature condition was not detected' >&2; exit 1; else rc=$?; [ "$rc" -eq 7 ] || exit "$rc"; fi
python3 src/summarize.py >work/summary.out
sha256sum -c ref/generated.sha256
cat work/lift26.out work/p26summary.out work/lift27cut.out work/independent.out work/upperfalse.out work/fixedfalse.out work/summary.out
echo 'reference checks and both deliberate counterprobes (7) passed'
