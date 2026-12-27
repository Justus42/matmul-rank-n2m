"""Streams all u = 1, rho' = 0, n = 1 masks (with Y-ref keils wval(Sb[0], c, 1))
from ../opus-14-3-h6-budget/src (read-only).

Usage: feed_u1_n1.py [--theta T] [--delta D]
"""
import os, sys
from itertools import product

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'opus-14-3-h6-budget', 'src'))
from budget import options, types, colour_cap, allowed, common_normal, subspaces, kernel, constraints, refsets, basis_of, kappa_max
from masks import capacity, wval
from kmc import vvis_refs, delta_vectors, Nb, epsN
from uc1 import uc1_ok

def sp_mask(s):
    m = 0
    for x in s: m |= (1 << x)
    return m

def main():
    th_filter = int(sys.argv[sys.argv.index('--theta') + 1]) if '--theta' in sys.argv else None
    d_filter = sys.argv[sys.argv.index('--delta') + 1] if '--delta' in sys.argv else None
    u = 1; O = 18
    idx = 0
    for K, ds, th, ys in types(u):
        if th_filter is not None and th != th_filter: continue
        dstr = ''.join(map(str, ds))
        if d_filter and dstr != d_filter: continue
        js = tuple(sum(a in K[c] for a in ys) for c in range(3))
        opts = {(c, B): list(options(B, K[c], O, u, js[c])) for c in range(3) for B in range(1, 25)}
        pseen = set(); profs = []
        for B0 in range(1, 24):
            for B1 in range(1, 25 - B0):
                B = (B0, B1, 25 - B0 - B1)
                ol = [opts[c, B[c]] for c in range(3)]
                if any(not l for l in ol): continue
                for V in product(*ol):
                    if sum(v[0] for v in V) < 14: continue
                    gaps = tuple(B[c] - V[c][0] for c in range(3))
                    if any(g >= 2 for g in gaps): continue  # strictly rho' = 0
                    rho = 0
                    need = O - kappa_max(rho, O)
                    ts = tuple(V[c][1] for c in range(3))
                    Qs = tuple(sp_mask(V[c][2]) for c in range(3))
                    g0 = tuple(1 if g == 0 else 0 for g in gaps)
                    gl1 = (1, 1, 1)
                    caps = tuple(colour_cap(K[c], V[c][2], gaps[c]) for c in range(3))
                    key = (need, rho, ts, Qs, g0, gl1, caps)
                    if key not in pseen:
                        pseen.add(key); profs.append(key)
        out = [f'TYPE {th} {dstr} {sp_mask(K[0])} {sp_mask(K[1])} {sp_mask(K[2])} {len(profs)}']
        for need, rho, ts, Qs, g0, gl1, caps in profs:
            row = [str(need), str(rho)]
            for c in range(3):
                row.extend([str(ts[c]), str(Qs[c]), str(g0[c]), str(gl1[c])])
                cd = dict(caps[c])
                for lm in (1, 2, 3): row.append(str(cd.get(lm, 0)))
            out.append(' '.join(row))
        print('\n'.join(out))
        for pl, refs in refsets(u, K, ys):
            refkeys = {(l[0], l[1], a) for a, l in refs if not (0 in l or l[0] == l[1])}
            B = kernel(constraints(K, refs))
            for S in sorted(subspaces(B), key=sorted):
                if len(S) != 2 or common_normal(S): continue
                ks = allowed(S, K)
                if capacity(ks) < O - 15: continue
                Sb = basis_of(S)
                vv = vvis_refs(Sb, refs, 1)
                if not uc1_ok(u, vv, *delta_vectors(Sb, ks, 1)): continue
                my = idx; idx += 1
                assert len(ks) <= 128
                print(f'MASK {my} {th} {dstr} 1 {len(refs)} {len(vv)} {len(ks)}')
                for a, l in refs: print(a, l[0], l[1], l[2])
                print(*vv)
                print(wval(Sb[0], 0, 1), wval(Sb[0], 1, 1), wval(Sb[0], 2, 1))
                for p, q, b in ks:
                    ns = Nb(Sb, p, q, b)
                    print(p, q, b, 1 if (p, q, b) in refkeys else 0, epsN(ns, 0, 1), epsN(ns, 1, 1), epsN(ns, 2, 1))

if __name__ == '__main__':
    main()
