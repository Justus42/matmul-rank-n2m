"""Streams u = 0 budget profiles (rho' in {0, 1, 2}) and masks of n = 1 (126) or
n = 2 (465) from ../opus-14-3-h6-budget/src (read-only), including exact Y-reference
keil values wval(Sb[m], c, lab) for BOTH Y-references.

Usage: feed_u0_full.py MODE [--delta D] [--same-y S]
  MODE in {n1, n2}
"""
import os, sys
from itertools import product

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'opus-14-3-h6-budget', 'src'))
from budget import options, types, colour_cap, allowed, common_normal, subspaces, kernel, constraints, refsets, basis_of, kappa_max
from masks import capacity, wval
from kmc import vvis_refs, delta_vectors, rank, quot_dim, jtypes, Nb, epsN
from uc1 import uc1_ok

def sp_mask(s):
    m = 0
    for x in s: m |= (1 << x)
    return m

def main():
    mode = sys.argv[1]
    if mode not in ('n1', 'n2'):
        raise ValueError(f'Unknown mode: {mode}')
    target_n = 1 if mode == 'n1' else 2
    d_filter = sys.argv[sys.argv.index('--delta') + 1] if '--delta' in sys.argv else None
    sy_filter = int(sys.argv[sys.argv.index('--same-y') + 1]) if '--same-y' in sys.argv else None
    u = 0; O = 17
    if target_n == 2:
        JT = jtypes(2)
        print(f'JLIST 2 {len(JT)}')
        for Jb in JT:
            print(len(Jb), *Jb)

    idx = 0
    for K, ds, th, ys in types(u):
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
                    rho = sum(g // 2 for g in gaps)
                    need = O - kappa_max(rho, O)
                    ts = tuple(V[c][1] for c in range(3))
                    Qs = tuple(sp_mask(V[c][2]) for c in range(3))
                    g0 = tuple(1 if g == 0 else 0 for g in gaps)
                    gl1 = tuple(1 if g <= 1 else 0 for g in gaps)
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
            sameY = 1 if pl[0] == pl[1] else 0
            B = kernel(constraints(K, refs))
            for S in sorted(subspaces(B), key=sorted):
                if not S or len(S) == 1 or common_normal(S): continue
                n = len(S).bit_length() - 1
                if n != target_n: continue
                ks = allowed(S, K)
                if capacity(ks) < O - 15: continue
                Sb = basis_of(S)
                vv = vvis_refs(Sb, refs, n)
                if n == 1:
                    if not uc1_ok(u, vv, *delta_vectors(Sb, ks, 1)): continue
                else:
                    D_all, _ = delta_vectors(Sb, ks, n)
                    if 3 * rank(vv) - 3 * n - 2 > rank(D_all): continue
                    if not any(3 * quot_dim(vv, Jb, n) - 2 - 3 * (n - len(Jb)) <= quot_dim(D_all, Jb, n, True) for Jb in JT):
                        continue
                my = idx; idx += 1
                if sy_filter is not None and sameY != sy_filter: continue
                assert len(ks) <= 128
                print(f'MASK {my} {th} {dstr} {n} {pl[0]} {pl[1]} {len(refs)} {len(vv)} {len(ks)}')
                for a, l in refs:
                    print(a, l[0], l[1], l[2])
                    # print wval(Sb[m], c, a) for m=0..n-1, c=0..2
                    vals = [wval(Sb[m], c, a) for m in range(n) for c in range(3)]
                    print(*vals)
                if vv: print(*vv)
                else: print()
                for p, q, b in ks:
                    ns = Nb(Sb, p, q, b)
                    print(p, q, b, 0, epsN(ns, 0, n), epsN(ns, 1, n), epsN(ns, 2, n))

if __name__ == '__main__':
    main()
