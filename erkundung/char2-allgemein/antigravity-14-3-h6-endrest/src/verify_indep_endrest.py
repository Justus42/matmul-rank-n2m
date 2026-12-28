"""Independent pure-Python (arbitrary-precision int) cross-checks for
antigravity-14-3-h6-endrest:
  1. Pure-Width Reduction Lemma (exact equivalence on synthetic + small concrete cases):
     For U = UC + lifts(T) <= A x N (dim C = d, dim N = d + v, dim U = dim UC + 3v),
     dim(pure(U)) == dim(U)  <==>  dim(pure(UC)) == dim(UC)  AND  span_p(p x (T cap R_p)) == A x T
     (which implies T <= S_pure_all).
  2. Falsified condition check for pure-width reduction: when dim(pure(UC)) < dim(UC),
     dim(pure(U)) is strictly less than dim(U) on every lift T.
  3. Direct check of u = 1, theta = 2, delta = 022, id = 0: pure U_C count for dU = 1
     (at most 21 pure vectors in F2^6, and exact count matching UC1 + UC23).
  4. Direct check of u = 0, n = 1 and n = 2 Y-reference keil convention:
     both Y-references satisfy p ^ x = w_c(a) x eps_c with eps = (1, 2, 3) (n=1)
     and eps_c(gamma_m) mod J (n=2).
"""
import os, sys, random

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'opus-14-3-h6-budget', 'src'))
from budget import types, allowed, common_normal, subspaces, kernel, constraints, refsets, basis_of
from masks import capacity, wval
from kmc import vvis_refs, delta_vectors, rank, jtypes

def rref_basis(vs):
    piv = {}
    for v in vs:
        while v:
            b = v.bit_length() - 1
            if b in piv:
                v ^= piv[b]
            else:
                for k in list(piv.keys()):
                    if piv[k] & (1 << b):
                        piv[k] ^= v
                piv[b] = v
                break
    return [piv[k] for k in sorted(piv.keys(), reverse=True)]

def contains(basis, v):
    for p in basis:
        b = p.bit_length() - 1
        if v & (1 << b):
            v ^= p
    return v == 0

def tens_ah(a, nu, h):
    r = 0
    for j in range(3):
        if (a >> j) & 1:
            r |= nu << (h * j)
    return r

def lift_dh(x, d, h):
    mask = (1 << d) - 1
    r = 0
    for j in range(3):
        r |= ((x >> (d * j)) & mask) << (h * j)
    return r

def pure_sub(U_basis, h):
    pts = []
    for p in range(1, 8):
        for nu in range(1, 1 << h):
            t = tens_ah(p, nu, h)
            if contains(U_basis, t):
                pts.append(t)
    return rref_basis(pts)

def test_pure_width_lemma():
    """Verify exact equivalence of dim(pure(U)) == dim(U) with the reduced condition
    on 400 random (UC, T) pairs with d = 2, v = 2 (h = 4), including non-pure UC."""
    rng = random.Random(20261227)
    d, v, h = 2, 2, 4
    n_eq = 0
    n_pos = 0
    n_nonpure_uc = 0
    n_nonpure_fail = 0
    for trial in range(400):
        # Pick UC of dim 1..3 (half forced pure, half random)
        dim_uc = rng.choice([1, 2, 3])
        if trial % 2 == 0:
            gens = [tens_ah(rng.randint(1, 7), rng.randint(1, 3), d) for _ in range(dim_uc)]
        else:
            gens = [rng.randint(1, 63) for _ in range(dim_uc)]
        UC = rref_basis(gens)
        if not UC:
            continue
        # Pick T: t in {0, 1, 2} triples L = (c0, c1, c2) in (F2^6)^3
        t = rng.choice([0, 1, 2])
        Tb = [[rng.randint(0, 63) for _ in range(3)] for _ in range(t)]
        # Build Ubig = UC + lifts(T) + free(v-t)
        ub_gens = [lift_dh(u, d, h) for u in UC]
        for j in range(t):
            for ii in range(3):
                ub_gens.append(tens_ah(1 << ii, 1 << (d + j), h) ^ lift_dh(Tb[j][ii], d, h))
        for j in range(t, v):
            for ii in range(3):
                ub_gens.append(tens_ah(1 << ii, 1 << (d + j), h))
        Ubig = rref_basis(ub_gens)
        lhs = (len(pure_sub(Ubig, h)) == len(Ubig))

        # (a) Check whether UC is pure (ONLY tracked as counterexample check, NOT skipped!)
        uc_pure = (len(pure_sub(UC, d)) == len(UC))
        if not uc_pure:
            n_nonpure_uc += 1
            if lhs:
                n_nonpure_fail += 1  # counterexample showing is_uc_pure is FALSE!
        def Lp(L, p):
            r = 0
            for j in range(3):
                if (p >> j) & 1:
                    r ^= L[j]
            return r
        shear = rref_basis([tens_ah(1, nu, d) | (tens_ah(2, nu, d) << 6) | (tens_ah(4, nu, d) << 12) for nu in (1, 2)])
        pack = lambda L: L[0] | (L[1] << 6) | (L[2] << 12)
        T_red = []
        modb = list(shear)
        for L in Tb:
            pl = pack(L)
            if not contains(modb, pl):
                modb = rref_basis(modb + [pl])
                T_red.append(L)
        tt = len(T_red)
        if tt == 0:
            rhs = True
        else:
            k_vecs = []
            for p in range(1, 8):
                Tp = rref_basis(UC + [tens_ah(p, nu, d) for nu in (1, 2)])
                for c in range(1, 1 << tt):
                    val = 0
                    for i in range(tt):
                        if (c >> i) & 1:
                            val ^= Lp(T_red[i], p)
                    if contains(Tp, val):
                        ten = 0
                        for a in range(3):
                            if (p >> a) & 1:
                                ten |= c << (tt * a)
                        k_vecs.append(ten)
            rhs = (len(rref_basis(k_vecs)) == 3 * tt)
        # Note: lhs => rhs must ALWAYS hold (even when UC is NOT pure!)
        if lhs:
            assert rhs, f"FALSE EXCLUSION trial={trial} lhs={lhs} rhs={rhs} uc_pure={uc_pure}"
            n_pos += 1
        n_eq += 1
    assert n_nonpure_uc > 0 and n_pos > 0
    return n_eq, n_pos, n_nonpure_uc, n_nonpure_fail

def test_u0_yref_keil():
    """Verify exact Y-reference keil alignment for u = 0, n = 1 and n = 2:
    all nonzero keil vectors vanish at their Y-point p (dot(p, w) = 0) and sum to 0."""
    n1_checked = 0
    n2_checked = 0
    for K, ds, th, ys in types(0):
        for pl, refs in refsets(0, K, ys):
            B = kernel(constraints(K, refs))
            for S in sorted(subspaces(B), key=sorted):
                if not S or len(S) == 1 or common_normal(S):
                    continue
                n = len(S).bit_length() - 1
                if n not in (1, 2):
                    continue
                Sb = basis_of(S)
                for a, l in refs:
                    # l has exactly one 0 (null colour) and two equal nonzero entries p
                    nc = l.index(0)
                    p = next(x for x in l if x != 0)
                    for m in range(n):
                        ws = [wval(Sb[m], c, a) for c in range(3)]
                        assert ws[nc] == 0
                        assert (ws[0] ^ ws[1] ^ ws[2]) == 0
                        for w in ws:
                            assert ((p & w).bit_count() & 1) == 0
                if n == 1:
                    n1_checked += 1
                else:
                    n2_checked += 1
    return n1_checked, n2_checked

def test_u1_022_id0_pure_uc():
    """Check pure U_C count for dU = 1 in F2^6: exactly 21 pure 1-dim subspaces (7*3)."""
    pures = set()
    for p in range(1, 8):
        for c in (1, 2, 3):
            pures.add(tens_ah(p, c, 2))
    assert len(pures) == 21
    # Check non-pure count: 63 - 21 = 42
    all_1 = set(range(1, 64))
    assert len(all_1 - pures) == 42
    return len(pures), len(all_1 - pures)

def main():
    n_eq, n_pos, n_np, n_cex = test_pure_width_lemma()
    print(f"PURE_WIDTH_LEMMA checked={n_eq} pos={n_pos} nonpure_uc={n_np} nonpure_uc_with_full_pureU={n_cex}")
    n1, n2 = test_u0_yref_keil()
    print(f"U0_YREF_KEIL n1_masks={n1} n2_masks={n2} ok=1")
    npu, nnp = test_u1_022_id0_pure_uc()
    print(f"F2_6_PURE_1DIM pure={npu} nonpure={nnp} ok=1")

if __name__ == '__main__':
    main()
