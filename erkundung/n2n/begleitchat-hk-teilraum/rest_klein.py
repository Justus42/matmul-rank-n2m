"""Rough residue lists for m = 6..11 after the family count (Opus zaehlung.py), the
kernel rule from hk_teilraum.py and two rules for slack 0 (constant product dual space):
  free return            4s <= m
  root bound (SV)        3m - l <= 3(rho - delta)
This is a scoping aid, not a proof. For m <= 14 the slack bound of Lemma 1 is not
available, so the family count may admit slack 3 or 4 at small m.
Run from this directory:  python3 -I rest_klein.py
"""
import os, sys
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'opus-gegenlesung-familie-4m-programme'))
sys.dont_write_bytecode = True
import zaehlung as Z


def hk_sub(m, P):
    # same rule as hk_teilraum.py: (HK), (QS), (P-sub) on D0
    rho, l, h, delta, s = P
    k = m - s
    for d0 in range(s + 1):
        if d0 >= 1 and d0 + 9 > m:
            continue
        if d0 >= 2 and d0 + 5 > s:
            continue
        if s - d0 <= 3 * k - h:
            return True
    return False


def slack0_ok(m, P):
    rho, l, h, delta, s = P
    if l + 6 - h != 0:
        return True
    return 4 * s <= m and 3 * m - l <= 3 * (rho - delta)


for m in range(6, 12):
    _, rest = Z.rest(m)
    keep = sorted(P for P in rest if hk_sub(m, P) and slack0_ok(m, P))
    by = Counter(P[1] + 6 - P[2] for P in keep)
    print(f"m={m}: {len(rest)} -> {len(keep)}  by slack {dict(sorted(by.items()))}")
    if m == 11:
        for P in keep:
            print("   ", P, "slack", P[1] + 6 - P[2])
