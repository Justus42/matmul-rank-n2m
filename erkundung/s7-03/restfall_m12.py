#!/usr/bin/env python3
"""S7-03: residual case of the 3x2x7 chain transferred to <3,2,12>, r = 58.

Part 1 (exact integers): enumerate (rkL, rkH, dimS) allowed by exactly the
  inequalities that K-19 uses (Lemma 10 (G), rk L <= dim Q, Lemma H (K-16),
  Lemma I (K-17), Lemma B (K-13) on S), for m = 12, r = 58, and for the whole
  equality family m = 5k+2, r = (24m+2)/5 = 24k+10.
Part 2 (exact integers): dimension bookkeeping of the later links
  (K', J^3_0, target dim K'', |Y|, |Omega|) and the identity
  3 dim N - dim S = dim J^3_0 used for the generalized (KS).
Part 3 (random linear algebra over GF(p)): for random diagonal a1, a2 and
  random subspaces J of K^r, check that the Koszul map
     delta : f0N^3 -> J^3,  (h01,h02,h12) |-> (a1 h01 + a2 h02,
                                            -h01 + a2 h12, -h02 - a1 h12)
  has kernel of dimension dim f0S, where
     f0N = {j in J : a1 j, a2 j in J},  f0S = {j in f0N : a1 j, a2 j in f0N}.
  This is a sanity check of a two-line argument, not a proof.

No external dependencies. Usage: python3 restfall_m12.py [seed]
"""
import random
import sys

P = 10007  # prime for part 3


def residual_k19(m, r):
    """All (rkL, rkH, dimN, Delta, dimS) allowed by the inequalities of K-19."""
    q = r - 4 * m  # dim Q (K-14 (i))
    out = []
    if q < 0:
        return out
    for rkL in range(0, q + 1):              # rk L <= dim Q
        for rkH in range(0, m + 1):
            if 2 * m + rkH > rkL + 2 * q:    # (G), K-15
                continue
            dimN = m - rkH
            delta = 2 * rkH - rkL
            if delta < min(2, dimN):         # Lemma I, K-17
                continue
            for dimS in range(0, dimN + 1):
                if dimS < dimN - delta:      # Lemma H, K-16
                    continue
                if dimS > 0 and dimS + 2 > dimN:  # Lemma B, K-13 on X = S
                    continue
                out.append((rkL, rkH, dimN, delta, dimS))
    return out


def part1_2():
    print("== Part 1: residual case, inequalities of K-19 only ==")
    for (m, r) in [(7, 33), (7, 34), (12, 57), (12, 58)]:
        res = residual_k19(m, r)
        print(f"<3,2,{m}> r={r} dimQ={r-4*m}: {len(res)} case(s)")
        for c in res:
            print("   rkL=%d rkH=%d dimN=%d Delta=%d dimS=%d" % c)
    print()
    print("== Part 2: equality family m = 5k+2, r = 24k+10 ==")
    hdr = ("k", "m", "r", "Q", "rkL", "rkH", "N", "S", "J", "K'",
           "J30", "3N-S", "K''", "|Y|", "|Om|", "V0P2")
    print(" ".join(f"{h:>5}" for h in hdr))
    for k in range(1, 7):
        m, r = 5 * k + 2, 24 * k + 10
        assert 5 * r == 24 * m + 2
        res = residual_k19(m, r)
        assert len(res) == 1, res
        rkL, rkH, dimN, delta, dimS = res[0]
        dimJ = m                     # K-14 (i)
        dimK1 = r - 3 * m            # K-7 (T3)
        dimJ30 = 3 * dimJ - dimK1    # K-25 (a): J^3 -> K' onto
        dimK2 = dimK1 + dimJ30       # K' + Theta(J30) (target of (GM))
        assert dimK2 == 3 * m == r - dimK1   # K-24 lower bound is attained
        Y = 2 * (r - dimK2)          # (G2): |Y| = 2 * (r - dim K'')
        Om = r - Y
        assert Om == dimJ30          # (G3): Theta(J30) = K^Omega
        v0p2 = f"{dimN+2}..{min(dimJ, 6 * dimS)}"  # K-13 on N; V0 P2 in J, dim <= dimS * dim P2
        row = (k, m, r, r - 4 * m, rkL, rkH, dimN, dimS, dimJ, dimK1,
               dimJ30, 3 * dimN - dimS, dimK2, Y, Om, v0p2)
        print(" ".join(f"{str(x):>5}" for x in row))
    print()


# ---------- part 3: linear algebra mod P ----------

def rref_basis(vecs):
    """Row-reduce a list of vectors mod P; return a basis (list of rows)."""
    rows = [list(v) for v in vecs]
    basis = []
    pivots = []
    for v in rows:
        v = v[:]
        for (pc, b) in zip(pivots, basis):
            if v[pc]:
                f = v[pc]
                v = [(x - f * y) % P for x, y in zip(v, b)]
        pc = next((i for i, x in enumerate(v) if x), None)
        if pc is None:
            continue
        inv = pow(v[pc], P - 2, P)
        v = [(x * inv) % P for x in v]
        # keep basis reduced
        nb = []
        for (qc, b) in zip(pivots, basis):
            if b[pc]:
                f = b[pc]
                b = [(x - f * y) % P for x, y in zip(b, v)]
            nb.append(b)
        basis = nb + [v]
        pivots = pivots + [pc]
    return basis


def dim(vecs):
    return len(rref_basis(vecs))


def nullspace(cols, n):
    """Kernel of the linear map whose images of the n unit vectors are cols."""
    # solve sum x_i cols[i] = 0 ; build matrix rows = coordinates
    if n == 0:
        return []
    L = len(cols[0])
    M = [[cols[i][j] for i in range(n)] for j in range(L)]
    # gaussian elimination on M (L x n)
    piv = []
    row = 0
    for c in range(n):
        p = next((i for i in range(row, L) if M[i][c]), None)
        if p is None:
            continue
        M[row], M[p] = M[p], M[row]
        inv = pow(M[row][c], P - 2, P)
        M[row] = [(x * inv) % P for x in M[row]]
        for i in range(L):
            if i != row and M[i][c]:
                f = M[i][c]
                M[i] = [(x - f * y) % P for x, y in zip(M[i], M[row])]
        piv.append(c)
        row += 1
        if row == L:
            break
    free = [c for c in range(n) if c not in piv]
    ker = []
    for fc in free:
        x = [0] * n
        x[fc] = 1
        for i, pc in enumerate(piv):
            x[pc] = (-M[i][fc]) % P
        ker.append(x)
    return ker


def mul(a, v):
    return [(x * y) % P for x, y in zip(a, v)]


def comb(basis, coeffs):
    out = [0] * len(basis[0])
    for c, b in zip(coeffs, basis):
        if c:
            out = [(x + c * y) % P for x, y in zip(out, b)]
    return out


def subspace_mult_in(Jb, a_list, Tb):
    """{j in span Jb : a j in span Tb for all a in a_list} as a basis."""
    # unknown x (coeffs of j) and y_a (coeffs of a j in Tb): a*J x - Tb y_a = 0
    nJ, nT = len(Jb), len(Tb)
    cols = []
    L = len(Jb[0])
    na = len(a_list)
    for i in range(nJ):
        col = []
        for a in a_list:
            col += mul(a, Jb[i])
        cols.append(col)
    for ai in range(na):
        for t in range(nT):
            col = [0] * (L * na)
            for s in range(L):
                col[ai * L + s] = (-Tb[t][s]) % P
            cols.append(col)
    ker = nullspace(cols, nJ + na * nT)
    vecs = [comb(Jb, x[:nJ]) for x in ker]
    return rref_basis(vecs)


def part3(seed, trials=30):
    rnd = random.Random(seed)
    print(f"== Part 3: random check of dim ker(delta) = dim f0S (GF({P}), seed {seed}) ==")
    stats = {}
    for t in range(trials):
        r = rnd.choice([20, 30, 58])
        npts = rnd.randint(4, r)
        pts = [(rnd.randrange(P), rnd.randrange(P)) for _ in range(npts)]
        xi = [rnd.choice(pts) for _ in range(r)]
        a1 = [p[0] for p in xi]
        a2 = [p[1] for p in xi]
        # J: span of v*P_d pieces plus random vectors, so that f0N, f0S can be nonzero
        gens = []
        for _ in range(rnd.randint(1, 3)):
            v = [rnd.randrange(P) for _ in range(r)]
            d = rnd.randint(0, 2)
            monos = [(i, j) for i in range(d + 1) for j in range(d + 1 - i)]
            for (i, j) in monos:
                w = v
                for _ in range(i):
                    w = mul(a1, w)
                for _ in range(j):
                    w = mul(a2, w)
                gens.append(w)
        for _ in range(rnd.randint(0, 3)):
            gens.append([rnd.randrange(P) for _ in range(r)])
        Jb = rref_basis(gens)
        Nb = subspace_mult_in(Jb, [a1, a2], Jb) if Jb else []
        Sb = subspace_mult_in(Nb, [a1, a2], Nb) if Nb else []
        n = len(Nb)
        # delta on f0N^3, coordinates (h01, h02, h12) each in basis Nb
        cols = []
        for slot in range(3):
            for b in Nb:
                h = [[0] * r for _ in range(3)]
                h[slot] = b
                h01, h02, h12 = h
                j0 = [(x + y) % P for x, y in zip(mul(a1, h01), mul(a2, h02))]
                j1 = [(-x + y) % P for x, y in zip(h01, mul(a2, h12))]
                j2 = [(-x - y) % P for x, y in zip(h02, mul(a1, h12))]
                cols.append(j0 + j1 + j2)
        kd = len(nullspace(cols, 3 * n)) if n else 0
        ok = (kd == len(Sb))
        key = (len(Jb), n, len(Sb), kd, ok)
        stats[key] = stats.get(key, 0) + 1
        if not ok:
            print("   MISMATCH", key)
    for key in sorted(stats):
        print("   dimJ=%d dimf0N=%d dimf0S=%d dimker=%d ok=%s" % key, "x", stats[key])
    print("   all ok:", all(k[-1] for k in stats))


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261129
    part1_2()
    part3(seed)
