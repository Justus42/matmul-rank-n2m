"""Masks with n >= 2: budget capacity (T1) and the KMC short test with Delta from
budget selections (T2 for n >= 2).

Usage: t4.py U [--part I/M]
Per mask: in the register of opus-14-3-h6-nichtbinaer (capacity |Omega| - 15 and KMC
short test with all keys), budget capacity alone, KMC with selections (V_vis from the
references only, monotone), and KMC with selections where V_vis also contains the
mixed terms f(eps0 N_b) + g(eps1 N_b), f(p) = g(q), of every selected key (not
monotone: every selection is tested).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
from budget import *
from kmc import vvis_refs, delta_vectors, rank, quot_dim, jtypes
from masks import capacity
u = int(sys.argv[1]); O = 17 + u
PART = [int(x) for x in sys.argv[sys.argv.index('--part') + 1].split('/')] if '--part' in sys.argv else [0, 1]
JT = {n: jtypes(n) for n in range(1, 4)}
def kmc_short(Sb, vv, keys, n):
    D, Df = delta_vectors(Sb, keys, n)
    dv0 = rank(vv); dd0 = rank(D)
    if 3 * dv0 - 3 * n - 2 > dd0: return False
    if n >= 4: return True
    for Jb in JT[n]:
        rmax = n - len(Jb)
        if 3 * quot_dim(vv, Jb, n) - 2 - 3 * rmax <= quot_dim(D, Jb, n, True): return True
    return False
def maximal(sets):
    sets = sorted(set(sets), key=len, reverse=True); out = []
    for s in sets:
        if not any(s <= t for t in out): out.append(s)
    return out
res = Counter(); no = -1
for K, ds, th, ys in types(u):
    prof = profiles(u, K, ys)
    for pl, refs in refsets(u, K, ys):
        B = kernel(constraints(K, refs))
        for S in sorted(subspaces(B), key=sorted):
            n = len(S).bit_length() - 1
            if n < 2 or common_normal(S): continue
            no += 1
            if no % PART[1] != PART[0]: continue
            ks = allowed(S, K); Sb = basis_of(S)
            vv = vvis_refs(Sb, refs, n)
            old = capacity(ks) >= O - 15 and kmc_short(Sb, vv, ks, n)
            sels = set()
            for pr in prof:
                for fs in selections(K, refs, ks, pr[0], O - pr[1]): sels.add(fs)
            cap_ok = bool(sels)
            new = any(kmc_short(Sb, vv, sorted(fs), n) for fs in maximal(sels))
            mix = new and any(kmc_short(Sb, vv + vvis_refs(Sb, [(d, (p, q, p ^ q)) for p, q, d in fs], n), sorted(fs), n) for fs in sels)
            res[(th, ''.join(map(str, ds)), n, int(old), int(cap_ok), int(new), int(mix))] += 1
for k, v in sorted(res.items()):
    print('RES u=%d theta=%d delta=%s n=%d register=%d budget=%d kmcsel=%d kmcmix=%d masks=%d' % ((u,) + k + (v,)))
