"""Streams all rho' = 0 budget profiles (gap_c in {0, 1} for all colours) and all
masks of the four open u = 1 registers (theta=2 n=1; theta=3 n=1,2,3) from
../opus-14-3-h6-budget/src (read-only) with deterministic ordering.

Usage: feed_rho0_raw.py MODE [--delta D]
  MODE in {n3, n2, n1, th2, th3n1}
    n3    : theta = 3, n = 3 (pre-filtered by standard KMC)
    n2    : theta = 3, n = 2 (pre-filtered by standard KMC)
    n1    : theta in {2, 3}, n = 1 (pre-filtered by standard UC1)
    th2   : theta = 2, n = 1
    th3n1 : theta = 3, n = 1
  --delta D : optional filter, e.g. --delta 122 (for fast counter-tests)
"""
import os, sys
from itertools import product

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'opus-14-3-h6-budget', 'src'))
from budget import options, types, colour_cap, allowed, common_normal, subspaces, kernel, constraints, refsets, basis_of
from masks import capacity
from kmc import vvis_refs, delta_vectors, rank, quot_dim, jtypes, Nb, epsN
from uc1 import uc1_ok

def sp_mask(s):
    m = 0
    for x in s: m |= (1 << x)
    return m

def main():
    mode = sys.argv[1]
    d_filter = None
    if '--delta' in sys.argv:
        d_filter = sys.argv[sys.argv.index('--delta') + 1]
    if mode == 'n3':
        targets = {(3, 3)}
    elif mode == 'n2':
        targets = {(3, 2)}
    elif mode == 'n1':
        targets = {(2, 1), (3, 1)}
    elif mode == 'th2':
        targets = {(2, 1)}
    elif mode == 'th3n1':
        targets = {(3, 1)}
    else:
        raise ValueError(f'Unknown mode: {mode}')

    u = 1; O = 18
    need_ns = sorted({n for _, n in targets})
    JT = {n: jtypes(n) for n in need_ns if n >= 2}
    for n in sorted(JT):
        print(f'JLIST {n} {len(JT[n])}')
        for Jb in JT[n]:
            print(len(Jb), *Jb)

    idx = 0
    for K, ds, th, ys in types(u):
        dstr = ''.join(map(str, ds))
        if d_filter and dstr != d_filter: continue
        match_ns = [n for t, n in targets if t == th]
        if not match_ns: continue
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
                    ts = tuple(V[c][1] for c in range(3))
                    Qs = tuple(sp_mask(V[c][2]) for c in range(3))
                    g0 = tuple(1 if g == 0 else 0 for g in gaps)
                    caps = tuple(colour_cap(K[c], V[c][2], gaps[c]) for c in range(3))
                    key = (ts, Qs, g0, caps)
                    if key not in pseen:
                        pseen.add(key); profs.append(key)
        out = [f'TYPE {th} {dstr} {sp_mask(K[0])} {sp_mask(K[1])} {sp_mask(K[2])} {len(profs)}']
        for ts, Qs, g0, caps in profs:
            row = []
            for c in range(3):
                row.extend([str(ts[c]), str(Qs[c]), str(g0[c])])
                cd = dict(caps[c])
                for lm in (1, 2, 3):
                    row.append(str(cd.get(lm, 0)))
            out.append(' '.join(row))
        print('\n'.join(out))

        for pl, refs in refsets(u, K, ys):
            refkeys = {(l[0], l[1], a) for a, l in refs if not (0 in l or l[0] == l[1])}
            B = kernel(constraints(K, refs))
            for S in sorted(subspaces(B), key=sorted):
                if not S or len(S) == 1 or common_normal(S): continue
                n = len(S).bit_length() - 1
                if n not in match_ns: continue
                ks = allowed(S, K)
                if capacity(ks) < O - 15: continue
                my = idx; idx += 1
                Sb = basis_of(S)
                vv = vvis_refs(Sb, refs, n)
                if n == 1:
                    if not uc1_ok(u, vv, *delta_vectors(Sb, ks, 1)): continue
                else:
                    D_all, _ = delta_vectors(Sb, ks, n)
                    if 3 * rank(vv) - 3 * n - 2 > rank(D_all): continue
                    if not any(3 * quot_dim(vv, Jb, n) - 2 - 3 * (n - len(Jb)) <= quot_dim(D_all, Jb, n, True) for Jb in JT[n]):
                        continue
                assert len(ks) <= 128, f'Too many keys: {len(ks)}'
                print(f'MASK {my} {th} {dstr} {n} {len(refs)} {len(vv)} {len(ks)}')
                for a, l in refs:
                    print(a, l[0], l[1], l[2])
                if vv:
                    print(*vv)
                else:
                    print()
                for p, q, b in ks:
                    ns = Nb(Sb, p, q, b)
                    print(p, q, b, 1 if (p, q, b) in refkeys else 0, epsN(ns, 0, n), epsN(ns, 1, n), epsN(ns, 2, n))

if __name__ == '__main__':
    main()
