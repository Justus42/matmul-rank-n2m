# Compare brent1 (production mode) with the independent Python reference brent_ref1.py.
# usage: refcheck.py models1.txt brent1-output [LINE ...]
# For every given model line: up to three cases (P Q a b) where the in-projection did
# not exclude, and two cases where it did; for each case all 21 placements are tested
# with the reference (full 56-bit search, no z-pre-test, no in-projection).
# Excluded means: C++ letter z or x, or in-result sup/excl; Python result sup or excl.
# Prints one line per placement-instance and "refcheck agree: yes|no".
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brent_ref1 import Setup, test
fn, out = sys.argv[1], sys.argv[2]
want = [int(a) for a in sys.argv[3:]]
models = open(fn).read().split('\n')
cpp = {}
for l in open(out):
    f = l.split()
    if len(f) == 8: cpp.setdefault(int(f[0]), []).append(f)
ok = True
for ln in want:
    rows = cpp[ln]
    surv = [r for r in rows if r[5] not in ('sup', 'excl')][:3]
    excl = [r for r in rows if r[5] in ('sup', 'excl')][:2]
    for r in surv + excl:
        PQ, yt = r[3], r[4]
        for pl in range(21):
            S = Setup(models[ln], pl // 7, pl % 7 + 1)
            py = test(S, (int(PQ[0]), int(PQ[1])), (int(yt[0]), int(yt[1])), 5)
            ce = (r[5] in ('sup', 'excl')) or (r[6][pl] in 'zx')
            pe = py in ('sup', 'excl')
            if ce != pe: ok = False
            print(ln, PQ, yt, pl, 'cpp', 'excluded' if ce else 'open', 'py', py, flush=True)
print('refcheck agree: %s' % ('yes' if ok else 'no'))
