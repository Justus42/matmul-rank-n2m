r"""Exact standalone verification of Satz P excluding all 120 remaining masks
at u = 2, theta = 2, delta in {112, 121, 211}, n = 1 (with rho' = 0, kappa0 = 11).

For every mask surviving T1 with kappa0max = (11, 12, 14, 12), enumerates every
budget row with rho' = 0 and every maximal selection of >= 8 active Omega, and
checks Satz P (P-d): in any colour c with gap_c = 0, K_c = {0}, t_c = 1,
Q_c = {0, b}, if the two transversal labels {b1, b2} share a single point q and
label b occupies two distinct points {p1, p2}, then q in {p1, p2} is forced.

Counter-test:
  --false-allow-third   allow q = p1 ^ p2 (must let all 120 masks survive)
"""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'opus-14-3-h6-budget', 'src'))
from itertools import product
from budget import types, options, colour_cap, allowed, common_normal, subspaces, kernel, constraints, refsets, selections
from masks import capacity

def satz_p_ok(K, Q, gaps, sel, allow_third=False):
    for c in range(3):
        if gaps[c] != 0 or len(K[c]) != 1 or len(Q[c]) != 2:
            continue
        b = next(x for x in Q[c] if x != 0)
        b1, b2 = [x for x in (1, 2, 3) if x != b]
        pts = {1: set(), 2: set(), 3: set()}
        for (p, q, lb) in sel:
            pts[lb].add((p, q, p ^ q)[c])
        if len(pts[b1]) == 1 and len(pts[b2]) == 1:
            q1 = next(iter(pts[b1])); q2 = next(iter(pts[b2]))
            if q1 == q2 and len(pts[b]) == 2:
                if q1 not in pts[b]:
                    if not allow_third:
                        return False, (c, b, q1, tuple(sorted(pts[b])))
    return True, None

def main():
    allow_third = '--false-allow-third' in sys.argv
    u = 2; O = 17 + u
    total = 0; surv = 0; killed = 0; max_sel = 0
    surv_n9 = 0
    for K, ds, th, ys in types(u):
        if th != 2 or sorted(ds) != [1, 1, 2]: continue
        opts = {(c, B): list(options(B, K[c], O, u, 0)) for c in range(3) for B in range(1, 25)}
        row_data = set()
        for B0 in range(1, 24):
            for B1 in range(1, 25 - B0):
                B = (B0, B1, 25 - B0 - B1)
                ol = [opts[c, B[c]] for c in range(3)]
                if any(not l for l in ol): continue
                for V in product(*ol):
                    if sum(v[0] for v in V) < 14: continue
                    gaps = tuple(B[c] - V[c][0] for c in range(3))
                    if any(g >= 2 for g in gaps): continue
                    Q = tuple(v[2] for v in V)
                    caps = tuple(colour_cap(K[c], Q[c], gaps[c]) for c in range(3))
                    row_data.add((caps, Q, gaps))
        row_data = list(row_data)
        for pl, refs in refsets(u, K, ys):
            B = kernel(constraints(K, refs))
            for S in subspaces(B):
                if len(S) != 2 or common_normal(S): continue
                ks = allowed(S, K)
                if capacity(ks) < O - 15: continue
                any_8 = False; any_9 = False; any_p = False
                for caps, Q, gaps in row_data:
                    for sel in selections(K, refs, ks, caps, 8):
                        any_8 = True
                        if len(sel) >= 9: any_9 = True
                        max_sel = max(max_sel, len(sel))
                        ok, info = satz_p_ok(K, Q, gaps, sel, allow_third=allow_third)
                        if ok:
                            any_p = True
                        else:
                            c, b, q1, pb = info
                            assert q1 == (pb[0] ^ pb[1])
                if any_8:
                    total += 1
                    if any_9: surv_n9 += 1
                    if any_p: surv += 1
                    else: killed += 1
    print(f'mode={"false_allow_third" if allow_third else "exact"} total={total} surv_n9={surv_n9} max_sel={max_sel} surviving_SatzP={surv} killed_q_eq_p1xp2={killed}')
    if not allow_third:
        assert total == 120 and surv_n9 == 0 and max_sel == 8 and surv == 0 and killed == 120
    else:
        assert surv == 120

if __name__ == '__main__':
    main()
