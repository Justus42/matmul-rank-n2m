"""Does a stored inactive model with s = v = 0 pass the normal relaxation C-Omega?

With s = v = 0 (j = 14, b = 25) the normal quotients are the inactive ones:
d_n = d_n^in.  For every placement of the Y reference (point P, null colour c)
and the Omega reference (ordered frame (p, q)) with d_n <= i_n, run the closure
of the NOmega report (oq.py, used unchanged from its folder) and count the
placements with a stationary model.

Usage: python3 relax.py MODEL [--false-d]
  --false-d  deliberately falsified: add 6 to the normal of largest d (D_N >= 7);
             the relaxation must then fail everywhere (Satz N6Omega).
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'opus-omega-normalenquotient'))
import oq  # noqa: E402
from inactive import check  # noqa: E402
from model import load  # noqa: E402

lines, K = load(sys.argv[1])
r = check(lines, K)
assert r['j'] == 14 and r['b'] == 25, 'only s = v = 0 models'
d = list(r['d_in'])
if '--false-d' in sys.argv:
    # deliberately falsified: raise D_N to 7 by spreading over normals
    d = [min(2, x + 1) for x in d]
    while sum(d) < 7:
        d[d.index(min(d))] += 1
d = tuple(d)
print('d =', d, 'D_N =', sum(d))
stats = Counter()
ok = 0
tested = 0
first = None
for P in range(1, 8):
    for c in range(3):
        for p in range(1, 8):
            for q in range(1, 8):
                if p == q:
                    continue
                refs = (oq.ref_Y(P, c), oq.ref_O(p, q))
                if any(d[n - 1] > oq.i_n(n, refs) for n in oq.PTS):
                    continue
                tested += 1
                if oq.solve(d, refs, stats):
                    ok += 1
                    if first is None:
                        first = (P, c, p, q)
print(f'placements_with_d_le_i={tested} passing={ok} first(P,c,p,q)={first}')
