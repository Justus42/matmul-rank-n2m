"""Streams label types, enriched budget profiles (rho' class, t_c, gap_c, Q_c, caps),
and masks from ../opus-14-3-h6-budget/src into t1_satzp.cpp.
"""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'opus-14-3-h6-budget', 'src'))
from itertools import product
from budget import options, types, colour_cap, allowed, common_normal, subspaces, kernel, constraints, refsets
from masks import capacity

u = int(sys.argv[1])
O = 17 + u
n_filter = int(sys.argv[2]) if len(sys.argv) > 2 else 0
th_filter = int(sys.argv[3]) if len(sys.argv) > 3 else 0

def sp_mask(s):
    m = 0
    for x in s: m |= (1 << x)
    return m

def rho_class(gaps):
    rs = sorted([g // 2 for g in gaps], reverse=True)
    if sum(rs) == 0: return 0
    if sum(rs) == 1: return 1
    if rs[0] == 1 and rs[1] == 1: return 2
    if rs[0] >= 2: return 3
    raise ValueError(gaps)

for K, ds, th, ys in types(u):
    if th_filter and th != th_filter: continue
    js = tuple(sum(a in K[c] for a in ys) for c in range(3))
    opts = {(c, B): list(options(B, K[c], O, u, js[c])) for c in range(3) for B in range(1, 25)}
    pseen = set()
    profs = []
    for B0 in range(1, 24):
        for B1 in range(1, 25 - B0):
            B = (B0, B1, 25 - B0 - B1)
            if min(B) <= 0: continue
            ol = [opts[c, B[c]] for c in range(3)]
            if any(not l for l in ol): continue
            for V in product(*ol):
                if sum(v[0] for v in V) < 14: continue
                gaps = tuple(B[c] - V[c][0] for c in range(3))
                rcls = rho_class(gaps)
                ts = tuple(V[c][1] for c in range(3))
                Qs = tuple(sp_mask(V[c][2]) for c in range(3))
                # Only whether gap_c == 0 matters for Satz P (d)/(e)
                g0 = tuple(1 if g == 0 else 0 for g in gaps)
                caps = tuple(colour_cap(K[c], V[c][2], gaps[c]) for c in range(3))
                key = (rcls, ts, Qs, g0, caps)
                if key not in pseen:
                    pseen.add(key)
                    profs.append(key)
    out = [f'TYPE {u} {th} {ds[0]} {ds[1]} {ds[2]} {sp_mask(K[0])} {sp_mask(K[1])} {sp_mask(K[2])} {len(profs)}']
    for rcls, ts, Qs, g0, caps in profs:
        row = [str(rcls)]
        for c in range(3):
            row.extend([str(ts[c]), str(Qs[c]), str(g0[c])])
            cd = dict(caps[c])
            for lm in (1, 2, 3):
                row.append(str(cd.get(lm, 0)))
        out.append(' '.join(row))
    print('\n'.join(out))
    for pl, refs in refsets(u, K, ys):
        B = kernel(constraints(K, refs))
        for S in sorted(subspaces(B), key=sorted):
            if not S or len(S) == 1: continue
            if common_normal(S): continue
            n = len(S).bit_length() - 1
            if n_filter and n != n_filter: continue
            ks = allowed(S, K)
            if capacity(ks) < O - 15: continue
            parts = [f'MASK {n} 1 {len(refs)}']
            for a, l in refs:
                parts.append(f'{a} {l[0]} {l[1]} {l[2]}')
            parts.append(str(len(ks)))
            for p, q, b in ks:
                parts.append(f'{p} {q} {b}')
            print(' '.join(parts))
