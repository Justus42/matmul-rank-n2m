"""Residue of the family count (Opus, opus-gegenlesung-familie-4m-programme/zaehlung.py)
after the sharpened kernel filter from chatgpt-4215-letztes-profil.md section 3:

  (HK)    s - d0 <= 3k - h          (image of D -> U^3 lies in ker H, kernel is D0)
  (QS)    d0 >= 1  =>  d0 + 9 <= m
  (P-sub) d0 >= 2  =>  d0 + 5 <= s  (A b(D0) inside b(D), multi-kernel bound on D0)

A profile survives if some d0 satisfies all three. Run from this directory:
  python3 -I hk_teilraum.py
"""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'opus-gegenlesung-familie-4m-programme'))
import zaehlung as Z


def hk_sub(m, P):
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


for m in range(11, 16):
    _, rest = Z.rest(m)
    keep = sorted(P for P in rest if hk_sub(m, P))
    print(f"m={m}: {len(rest)} -> {len(keep)}")
    for P in keep:
        print("   ", P)
