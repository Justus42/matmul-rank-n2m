"""Mask register and KMC short test for the non-binary part of H6 at theta >= 2.

Usage: kmcrun.py [--slack S] [--with-common-normal] [--part U]
  --slack S              capacity filter cap >= |Omega| - S (default 15; 100 = no filter)
  --with-common-normal   keep masks with a common binary normal (falsified run)
  --part U               only tuple u = U
Prints one line per (u, theta, delta, n, verdict, how) with a count, then one
witness line per surviving class.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sys
from collections import Counter
from kmc import *

args = sys.argv[1:]
slack = 15
keep_cn = False
parts = (0, 1, 2)
i = 0
while i < len(args):
    if args[i] == '--slack':
        slack = int(args[i + 1]); i += 2
    elif args[i] == '--with-common-normal':
        keep_cn = True; i += 1
    elif args[i] == '--part':
        parts = (int(args[i + 1]),); i += 2
    else:
        raise SystemExit('unknown option ' + args[i])

JT = {n: jtypes(n) for n in range(1, 4)}
res = Counter()
wit = {}
for u in parts:
    O = 17 + u
    for K, ds, th, ys in types(u):
        for pl, refs in refsets(u, K, ys):
            B = kernel(constraints(K, refs))
            for S in sorted(subspaces(B), key=lambda s: sorted(s)):
                if len(S) == 1:
                    continue
                if common_normal(S) and not keep_cn:
                    continue
                ks = allowed(S, K)
                cap = capacity(ks)
                if cap < O - slack:
                    continue
                n = len(S).bit_length() - 1
                Sb = basis_of(S)
                vv = vvis_refs(Sb, refs, n)
                D, Df = delta_vectors(Sb, ks, n)
                dv0 = rank(vv); dd0 = rank(D)
                if 3 * dv0 - 3 * n - 2 > dd0:
                    ok = False; how = 'free'
                elif n >= 4:
                    ok = True; how = 'free-pass'
                else:
                    ok = False; how = 'J'
                    for Jb in JT[n]:
                        rmax = n - len(Jb)
                        dv = quot_dim(vv, Jb, n)
                        dd = quot_dim(D, Jb, n, True)
                        if 3 * dv - 2 - 3 * rmax <= dd:
                            ok = True; break
                key = (u, th, ds, n, ok, how)
                res[key] += 1
                if ok and (u, th, ds, n) not in wit:
                    K_txt = '/'.join(''.join(str(d) for d in sorted(k) if d) or '0' for k in K)
                    S_txt = ' '.join('w=' + ','.join('%d%d' % (wval(w, c, 1), wval(w, c, 2)) for c in range(3)) for w in Sb)
                    wit[(u, th, ds, n)] = 'K=%s place=%s %s keys=%d cap=%d dimVvis=%d dimDelta=%d' % (
                        K_txt, pl, S_txt, len(ks), cap, dv0, dd0)
for k, v in sorted(res.items()):
    u, th, ds, n, ok, how = k
    print('u=%d theta=%d delta=%s n=%d %s %s %d' % (u, th, ''.join(map(str, ds)), n, 'SURV' if ok else 'EXCL', how, v))
for k, v in sorted(wit.items()):
    u, th, ds, n = k
    print('witness u=%d theta=%d delta=%s n=%d %s' % (u, th, ''.join(map(str, ds)), n, v))
