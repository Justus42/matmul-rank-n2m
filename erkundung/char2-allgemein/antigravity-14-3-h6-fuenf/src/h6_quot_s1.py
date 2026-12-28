"""Exact H6 S*-saturation s_* = 1 quotient Brent test (rho' = 0, kappa0 = 12, j = 13, b = 24).

Port of chatgpt-14-3-h5-saettigung/src/quotient.py to H6 (beta = 25, r = 69, d = 1):
  - At rho' = 0, kappa0 = 12, s_* = 25 - b = 14 - j = 1 (j = 13, b = 24),
    Z = X / X_in = F2^1, and the product-span rank bound in Z is
      rank(pair + y + act) <= 69 - 3*13 - 24 = 6,
    with tau(A x Z) <= span(pair + y + act).
  - By h6_sat_enum (k in {0, 1, 2}), dc = (0, 0, 0) in all 503 686 passing models,
    so the single missing pure basis vector p0 x v lies in one color c0 in {0, 1, 2}.
  - We use the strictly weaker 2-product Y-bundle relaxation (allowing independent
    rank-1 realizations of each visible colour component of the Y-references), so
    elimination is 100% sound (and in fact holds even with NO rank limit!).

Flags:
  --no-target    disable tau(A x Z) inclusion (counter-probe)
  --min-act N    override minimum active keys (default: 5 for u=0, 6 for u=1)
  --no-limit     disable rank <= 6 bound (test pure TARGET + cap impossibility)
"""
import os, sys

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'opus-14-3-h6-budget', 'src'))
from budget import types, allowed, common_normal, subspaces, kernel, constraints, refsets, basis_of
from masks import capacity
from kmc import vvis_refs, delta_vectors
from uc1 import uc1_ok

def bas(vs):
    b = {}
    for v in vs:
        while v:
            j = v.bit_length() - 1
            if j in b: v ^= b[j]
            else: b[j] = v; break
    return tuple(b.values())

def red(v, B):
    for x in B:
        j = x.bit_length() - 1
        if (v >> j) & 1: v ^= x
    return v

def tn(p, x): return (p & 7) * x
def prod(p, q, x, y):
    return tn(p, x) | (tn(p, y) << 3) | (tn(q, x) << 6) | (tn(q, y) << 9)

def pairprods(p, c):
    if c == 0: return (prod(p, 0, 1, 1), prod(p, p, 1, 0))
    if c == 1: return (prod(0, p, 1, 1), prod(p, p, 0, 1))
    return (prod(p, 0, 0, 1), prod(0, p, 1, 0))

TARGET = tuple((t << 3) | (t << 6) for t in (1, 2, 4))

def verify_algebra():
    for c in range(3):
        for p in range(1, 8):
            p1, p2 = pairprods(p, c)
            for pr in (p1, p2):
                c0 = pr & 7
                c1 = (pr >> 9) & 7
                c2 = (pr & 7) ^ ((pr >> 3) & 7) ^ ((pr >> 6) & 7) ^ ((pr >> 9) & 7)
                assert (c0, c1, c2)[c] == p and sum(x != 0 for x in (c0, c1, c2)) == 1
            assert (p1 ^ p2) == ((p << 3) | (p << 6))
    for i, t in enumerate(TARGET):
        p = 1 << i
        assert t == ((p << 3) | (p << 6))

def key_lab(K, b):
    """Map label b in D={0,1,2,3} to a bitmask over {ref0 (a=1), ref1 (a=2)} mod K[c]."""
    out = []
    for c in range(3):
        if b in K[c]:
            out.append(0)
        elif K[c] == frozenset({0}):
            out.append(b)
        elif K[c] == frozenset({0, 1}):
            out.append(b & 2)
        elif K[c] == frozenset({0, 2}):
            out.append(b & 1)
        elif K[c] == frozenset({0, 3}):
            # 1 and 2 are in the same coset; represent by ref0 (a=1)
            out.append(1 if b in (1, 2) else 0)
        else:
            raise AssertionError(f"Unexpected K[{c}] = {K[c]}")
    return tuple(out)

def y_choices_single(pt, v):
    tgt = tuple(pt * v[c] for c in range(3))
    out = set()
    for a in (0, pt):
        for b in (0, pt):
            for x in (0, 1):
                for y in (0, 1):
                    if (a * x, b * y, (a ^ b) * (x ^ y)) == tgt:
                        out.add(prod(a, b, x, y))
    return tuple(out)

def split_y_opts(pt, v, nc):
    cs = [c for c in range(3) if c != nc]
    e0 = [0, 0, 0]; e0[cs[0]] = v[cs[0]]
    e1 = [0, 0, 0]; e1[cs[1]] = v[cs[1]]
    return [(a, b) for a in y_choices_single(pt, e0) for b in y_choices_single(pt, e1)]

def test_u0_mask(K, refs, ks, c0, limit=6, need_target=True, min_act=5):
    assert refs[0][0] == 1 and refs[1][0] == 2
    P = next(x for x in refs[0][1] if x)
    Q = next(x for x in refs[1][1] if x)
    nc0 = refs[0][1].index(0); nc1 = refs[1][1].index(0)
    S_keys = [(p, q, key_lab(K, b)) for p, q, b in ks]
    free_bits = [(0, c) for c in range(3) if c != nc0] + [(1, c) for c in range(3) if c != nc1]
    for p0 in range(1, 8):
        pair = pairprods(p0, c0)
        for m in range(1 << len(free_bits)):
            r = [0, 0, 0]; z = [0, 0, 0]
            for bi, (wh, cc) in enumerate(free_bits):
                if (m >> bi) & 1:
                    if wh == 0: r[cc] = 1
                    else: z[cc] = 1
            valid = []
            for p, q, lab in S_keys:
                ls = (p, q, p ^ q)
                poss = []
                for x, y in ((0, 0), (0, 1), (1, 0), (1, 1)):
                    vs = (x, y, x ^ y)
                    if all((ls[c] * vs[c] ^ (P * r[c] if lab[c] & 1 else 0) ^ (Q * z[c] if lab[c] & 2 else 0)) in ((0, p0) if c == c0 else (0,)) for c in range(3)):
                        poss.append((x, y))
                assert len(poss) <= 1
                if poss:
                    x, y = poss[0]
                    valid.append((p, q, prod(p, q, x, y)))
            c2 = {}
            for p, q, _ in valid: c2[(p, q)] = c2.get((p, q), 0) + 1
            if sum(min(2, v) for v in c2.values()) < min_act: continue
            if not need_target: return True
            yp_opts = [a + b for a in split_y_opts(P, r, nc0) for b in split_y_opts(Q, z, nc1)]
            if limit is None:
                B_all = bas(pair + tuple(x for yp in yp_opts for x in yp) + tuple(pv for _, _, pv in valid))
                if not any(red(t, B_all) for t in TARGET): return True
            else:
                for yp in yp_opts:
                    B_pyt = bas(pair + yp + TARGET)
                    if len(B_pyt) > limit: continue
                    B_all = bas(pair + yp + tuple(pv for _, _, pv in valid))
                    if not any(red(t, B_all) for t in TARGET): return True
    return False

def test_u1_mask(K, refs, ks, c0, limit=6, need_target=True, min_act=6):
    assert refs[0][0] == 1 and refs[1][0] == 2
    P = next(x for x in refs[0][1] if x)
    nc0 = refs[0][1].index(0)
    Q0, Q1, Q2 = refs[1][1]
    Qr = (Q0, Q1, Q2)
    S_keys = [(p, q, key_lab(K, b)) for p, q, b in ks]
    free_y = [c for c in range(3) if c != nc0]
    for p0 in range(1, 8):
        pair = pairprods(p0, c0)
        for m in range(1 << len(free_y)):
            r = [0, 0, 0]
            for bi, cc in enumerate(free_y):
                if (m >> bi) & 1: r[cc] = 1
            yp_opts = split_y_opts(P, r, nc0)
            for xr, yr in ((0, 0), (0, 1), (1, 0), (1, 1)):
                vr = (xr, yr, xr ^ yr)
                ref_prod = prod(Q0, Q1, xr, yr)
                valid = []
                for p, q, lab in S_keys:
                    ls = (p, q, p ^ q)
                    poss = []
                    for x, y in ((0, 0), (0, 1), (1, 0), (1, 1)):
                        vs = (x, y, x ^ y)
                        if all((ls[c] * vs[c] ^ (P * r[c] if lab[c] & 1 else 0) ^ (Qr[c] * vr[c] if lab[c] & 2 else 0)) in ((0, p0) if c == c0 else (0,)) for c in range(3)):
                            poss.append((x, y))
                    assert len(poss) <= 1
                    if poss:
                        x, y = poss[0]
                        valid.append((p, q, prod(p, q, x, y)))
                c2 = {}
                for p, q, _ in valid: c2[(p, q)] = c2.get((p, q), 0) + 1
                if sum(min(2, v) for v in c2.values()) < min_act: continue
                if not need_target: return True
                if limit is None:
                    B_all = bas(pair + tuple(x for yp in yp_opts for x in yp) + (ref_prod,) + tuple(pv for _, _, pv in valid))
                    if not any(red(t, B_all) for t in TARGET): return True
                else:
                    for yp in yp_opts:
                        yp_all = yp + (ref_prod,)
                        B_pyt = bas(pair + yp_all + TARGET)
                        if len(B_pyt) > limit: continue
                        B_all = bas(pair + yp_all + tuple(pv for _, _, pv in valid))
                        if not any(red(t, B_all) for t in TARGET): return True
    return False

def collect_u0_neq(deltas):
    out = []
    for K, ds, th, ys in types(0):
        dstr = ''.join(map(str, ds))
        if dstr not in deltas: continue
        for pl, refs in refsets(0, K, ys):
            if pl[0] == pl[1]: continue
            B = kernel(constraints(K, refs))
            for S in sorted(subspaces(B), key=sorted):
                if len(S) != 2 or common_normal(S): continue
                ks = allowed(S, K)
                if capacity(ks) < 2: continue
                Sb = basis_of(S)
                if not uc1_ok(0, vvis_refs(Sb, refs, 1), *delta_vectors(Sb, ks, 1)): continue
                out.append((dstr, K, refs, ks))
    return out

def collect_u1_th2(deltas):
    out = []
    for K, ds, th, ys in types(1):
        dstr = ''.join(map(str, ds))
        if th != 2 or dstr not in deltas: continue
        for pl, refs in refsets(1, K, ys):
            B = kernel(constraints(K, refs))
            for S in sorted(subspaces(B), key=sorted):
                if len(S) != 2 or common_normal(S): continue
                ks = allowed(S, K)
                if capacity(ks) < 3: continue
                Sb = basis_of(S)
                if not uc1_ok(1, vvis_refs(Sb, refs, 1), *delta_vectors(Sb, ks, 1)): continue
                out.append((dstr, K, refs, ks))
    return out

def main():
    verify_algebra()
    need_target = '--no-target' not in sys.argv
    limit = None if '--no-limit' in sys.argv else 6
    min_act_override = int(sys.argv[sys.argv.index('--min-act') + 1]) if '--min-act' in sys.argv else None
    print(f"H6_QUOT_S1 limit={limit if limit is not None else 'inf'} need_target={int(need_target)} min_act_override={min_act_override}")

    u0_ma = min_act_override if min_act_override is not None else 5
    u0_masks = collect_u0_neq(('022', '202', '220', '112', '121', '211'))
    u0_by = {}
    for dstr, K, refs, ks in u0_masks:
        ok = any(test_u0_mask(K, refs, ks, c0, limit=limit, need_target=need_target, min_act=u0_ma) for c0 in range(3))
        st = u0_by.setdefault(dstr, [0, 0])
        st[0] += 1; st[1] += int(ok)
    u0_tot = sum(v[0] for v in u0_by.values())
    u0_surv = sum(v[1] for v in u0_by.values())
    for d in sorted(u0_by):
        print(f"U0_NEQ delta={d} in={u0_by[d][0]} surv={u0_by[d][1]}")
    print(f"U0_NEQ TOTAL in={u0_tot} surv={u0_surv}")

    u1_ma = min_act_override if min_act_override is not None else 6
    u1_masks = collect_u1_th2(('022', '112'))
    u1_by = {}
    for dstr, K, refs, ks in u1_masks:
        ok = any(test_u1_mask(K, refs, ks, c0, limit=limit, need_target=need_target, min_act=u1_ma) for c0 in range(3))
        st = u1_by.setdefault(dstr, [0, 0])
        st[0] += 1; st[1] += int(ok)
    for d in sorted(u1_by):
        print(f"U1_TH2 delta={d} in={u1_by[d][0]} surv={u1_by[d][1]}")
    print(f"U1_TH2 REP_TOTAL in={sum(v[0] for v in u1_by.values())} surv={sum(v[1] for v in u1_by.values())}")

if __name__ == '__main__':
    main()
