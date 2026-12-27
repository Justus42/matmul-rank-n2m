r"""Independent pure-Python verification that u = 2, theta = 4 (delta = (2, 2, 2))
is completely excluded under kappa0max = (11, 12, 14, 12) and Satz P:

  1) rho' = 1 (need = 7): mask-free upper bound from caps + (P-a, P-b, P-c)
     gives at most 6 < 7 active Omega in EVERY budget row and reference pair.
  2) rho' = 0 (need = 8): only two budget row types (18 oriented rows) reach
     the mask-free upper bound >= 8:
       - Row A: B=(7,9,9), w=(7,8,8), t=(1,1,1), Q=({0,b},{0,b},{0,b}), gaps=(0,1,1).
         Forces 6 Omega of label b in P0(b) x P1(b) with |P0|=2, |P1|=3 disjoint
         and |P0 ^ P1| <= 3, impossible since min |P0 ^ P1| = 4.
       - Row B: B=(7,9,9), w=(7,9,9), t=(1,0,0), Q=({0,b},D,D), gaps=(0,0,0).
         Checked directly against all 40,795 masks of u = 2, theta = 4 using
         (P-a), (P-d), (P-e), and K6 (<= 2 actives per left matrix): 0 survive.

Counter-test:
  --false-no-k6   drop K6 in Row B (must yield 64 spurious survivors, e.g. 3 labels
                  at the same left matrix (1,2) and (1,4))
"""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'opus-14-3-h6-budget', 'src'))
from itertools import combinations, product
from budget import types, options, colour_cap, allowed, common_normal, subspaces, kernel, constraints, refsets
from masks import capacity

def rcls(gaps):
    rs = sorted([g // 2 for g in gaps], reverse=True)
    if sum(rs) == 0: return 0
    if sum(rs) == 1: return 1
    if rs[0] == 1 and rs[1] == 1: return 2
    return 3

def ref_ok(t, Q, r1, r2):
    for c in range(3):
        if t[c] == 0: continue
        if len(Q[c]) == 2:
            b = next(x for x in Q[c] if x != 0)
            if b == 3 and r1[c] != r2[c]: return False
        elif len(Q[c]) == 1:
            if t[c] == 1 and r1[c] == r2[c]: return False
            if t[c] == 2 and r1[c] != r2[c]: return False
    return True

def max_omega_pure(t, Q, caps, r1, r2):
    if not ref_ok(t, Q, r1, r2): return 0
    tot = 0
    for lb in (1, 2, 3):
        cs = sorted(dict(caps[c])[lb] for c in range(3))
        if cs[0] == 1 and cs[1] == 1: tot += 1
        elif cs[0] == 1: tot += min(cs[1], cs[2])
        else: tot += cs[0] * cs[1]
    return tot

def k6_count(blk, u12, v12):
    seen = {}
    for t in list(blk) + list(u12) + list(v12):
        pq = (t[0], t[1])
        seen[pq] = seen.get(pq, 0) + 1
    return sum(min(2, v) for v in seen.values())

def row_b_ok(ks, refs, ct, b, use_k6=True):
    c1, c2 = [c for c in range(3) if c != ct]
    b1, b2 = [x for x in (1, 2, 3) if x != b]
    ref_pts = {1: None, 2: None}
    for (a, l) in refs: ref_pts[a] = l
    by_lb = {1: [], 2: [], 3: []}
    for (p, q, lb) in ks: by_lb[lb].append((p, q, p ^ q))
    if b1 in (1, 2) and b2 in (1, 2) and ref_pts[b1][ct] != ref_pts[b2][ct]: return False
    q_cands = [ref_pts[b1][ct]] if b1 in (1, 2) else ([ref_pts[b2][ct]] if b2 in (1, 2) else list(range(1, 8)))
    for q in q_cands:
        kb1 = [t for t in by_lb[b1] if t[ct] == q]
        kb2 = [t for t in by_lb[b2] if t[ct] == q]
        if len(kb1) < 2 or len(kb2) < 2: continue
        if b1 in (1, 2) and ref_pts[b1] not in kb1: continue
        if b2 in (1, 2) and ref_pts[b2] not in kb2: continue
        def pairs_of(lst, lb):
            out = []
            for t1, t2 in combinations(lst, 2):
                if lb in (1, 2) and ref_pts[lb] not in (t1, t2): continue
                if t1[c1] == t2[c1] or t1[c2] == t2[c2]: continue
                out.append((t1, t2))
            return out
        pb1 = pairs_of(kb1, b1); pb2 = pairs_of(kb2, b2)
        if not pb1 or not pb2: continue
        kb = by_lb[b]
        if len(kb) < 4 or q not in {t[ct] for t in kb}: continue
        c1_pts = sorted({t[c1] for t in kb}); c2_pts = sorted({t[c2] for t in kb})
        for x1, x2 in combinations(c1_pts, 2):
            r = x1 ^ x2
            for y1, y2 in combinations(c2_pts, 2):
                if (y1 ^ y2) != r: continue
                blk = [t for t in kb if t[c1] in (x1, x2) and t[c2] in (y1, y2)]
                if len(blk) != 4: continue
                if b in (1, 2) and ref_pts[b] not in blk: continue
                pct = {t[ct] for t in blk}
                if len(pct) != 2 or q not in pct: continue
                cos_r = lambda z: min(z, z ^ r)
                c1_b = cos_r(x1); c2_b = cos_r(y1)
                for (u1, u2) in pb1:
                    if (u1[c1] ^ u2[c1]) != r or (u1[c2] ^ u2[c2]) != r: continue
                    c1_1 = cos_r(u1[c1]); c2_1 = cos_r(u1[c2])
                    for (v1, v2) in pb2:
                        if (v1[c1] ^ v2[c1]) != r or (v1[c2] ^ v2[c2]) != r: continue
                        c1_2 = cos_r(v1[c1]); c2_2 = cos_r(v1[c2])
                        n1 = len({c1_b, c1_1, c1_2}); n2 = len({c2_b, c2_1, c2_2})
                        if n1 in (1, 3) and n2 in (1, 3):
                            if not use_k6 or k6_count(blk, (u1, u2), (v1, v2)) >= 8:
                                return True
    return False

def main():
    no_k6 = '--false-no-k6' in sys.argv
    u = 2; O = 17 + u
    K, ds, th, ys = [x for x in types(u) if x[1] == (2, 2, 2)][0]
    if not no_k6:
        opts = {(c, B): list(options(B, K[c], O, u, 0)) for c in range(3) for B in range(1, 25)}
        profs = set()
        for B0 in range(1, 24):
            for B1 in range(1, 25 - B0):
                B = (B0, B1, 25 - B0 - B1)
                ol = [opts[c, B[c]] for c in range(3)]
                if any(not l for l in ol): continue
                for V in product(*ol):
                    if sum(v[0] for v in V) < 14: continue
                    gaps = tuple(B[c] - V[c][0] for c in range(3))
                    rc = rcls(gaps)
                    if rc >= 2: continue
                    t = tuple(v[1] for v in V); Q = tuple(v[2] for v in V)
                    caps = tuple(colour_cap(K[c], Q[c], gaps[c]) for c in range(3))
                    profs.add((rc, t, Q, caps))
        r1 = (1, 2, 3)
        mx1 = 0; hit0 = set()
        for q0 in range(1, 8):
            for q1 in range(1, 8):
                if q0 == q1: continue
                r2 = (q0, q1, q0 ^ q1)
                for p in profs:
                    m = max_omega_pure(p[1], p[2], p[3], r1, r2)
                    if p[0] == 1:
                        mx1 = max(mx1, m)
                    elif m >= 8:
                        hit0.add((p[1], tuple(tuple(sorted(x)) for x in p[2]), p[3]))
        assert mx1 == 6
        print(f'rho1_pure_max={mx1} (<7)')
        # Check Row A sumset bound
        PTS = list(range(1, 8))
        min_sum = min(len({p ^ q for p in P0 for q in P1})
                      for P0 in combinations(PTS, 2)
                      for P1 in combinations([x for x in PTS if x not in P0], 3))
        assert min_sum == 4
        print(f'rowA_min_sumset={min_sum} (>3)')
        print(f'rho0_hit_types={len(hit0)}')
        assert len(hit0) == 18

    surv = 0; checked = 0
    for pl, refs in refsets(u, K, ys):
        B = kernel(constraints(K, refs))
        for S in subspaces(B):
            if len(S) == 1 or common_normal(S): continue
            ks = allowed(S, K)
            if capacity(ks) < O - 15: continue
            checked += 1
            hit = False
            for ct in range(3):
                for b in (1, 2, 3):
                    if row_b_ok(ks, refs, ct, b, use_k6=not no_k6):
                        hit = True; break
                if hit: break
            if hit: surv += 1
    print(f'mode={"false_no_k6" if no_k6 else "exact"} rowB_checked={checked} rowB_surviving={surv}')
    if not no_k6:
        assert checked == 40795 and surv == 0
    else:
        assert surv > 0

if __name__ == '__main__':
    main()
