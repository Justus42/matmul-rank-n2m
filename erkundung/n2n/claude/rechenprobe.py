"""Positive control for the formulas of erkundung/n2n/chatgpt-525-gemeinsamer-kern.md.

Given an explicit <5,2,5> algorithm (here: r = 40), evaluate at the inner point
p = (1, z), v = (-z, 1)^T for a random z and compute J, l, h, rho, delta, dim H(Gamma),
rk Lbar, rk Hbar; then check Yang's (1), Lemma 10 (rank of Phi), Lemma 11, Lemma 13,
Lemma 14 and the claims (2), (3) of section 2.1, identity (D)/(6), and the
transposition identity (T) of section 1.2.  This is a positive control, not a proof.
"""
import random
import sys
from felder import rank, nullspace, transpose, matmul, dot, rref

n = m = 5


class Probe:
    def __init__(self, F, algo, seed):
        self.F, self.rnd = F, random.Random(seed)
        self.algo = algo
        self.r = len(algo)
        F = self.F
        self.z = self.nonzero()
        z = self.z
        self.p = [F.one, z]
        self.v = [F.neg(z), F.one]
        self.Dp = [F.zero, F.one]
        self.Dv = [F.neg(F.one), F.zero]
        # coefficient vectors of a_t, b_t, adot_t, bdot_t
        self.A = [[self.lin2(al[i], self.p) for i in range(n)] for al, _, _ in algo]
        self.Ad = [[self.lin2(al[i], self.Dp) for i in range(n)] for al, _, _ in algo]
        self.B = [[self.lin2([be[0][j], be[1][j]], self.v) for j in range(m)] for _, be, _ in algo]
        self.Bd = [[self.lin2([be[0][j], be[1][j]], self.Dv) for j in range(m)]
                   for _, be, _ in algo]
        self.W = [[C[a][b] for (_, _, C) in algo] for a in range(n) for b in range(m)]

    def nonzero(self):
        while True:
            x = self.F.random(self.rnd)
            if not self.F.is_zero(x):
                return x

    def lin2(self, coeffs, vec):
        return dot(self.F, coeffs, vec)

    def rvec(self, k):
        return [self.F.random(self.rnd) for _ in range(k)]

    # evaluations
    def a(self, x): return [dot(self.F, At, x) for At in self.A]
    def ad(self, x): return [dot(self.F, At, x) for At in self.Ad]
    def b(self, y): return [dot(self.F, Bt, y) for Bt in self.B]
    def bd(self, y): return [dot(self.F, Bt, y) for Bt in self.Bd]

    def had(self, u, w): return [self.F.mul(s, t) for s, t in zip(u, w)]

    def Wapply(self, c): return [dot(self.F, row, c) for row in self.W]

    def outer(self, x, y): return [self.F.mul(s, t) for s in x for t in y]

    def neg(self, u): return [self.F.neg(s) for s in u]


def stack_cols(F, cols, nrows):
    if not cols:
        return [[] for _ in range(nrows)]
    return transpose(cols)


def run(F, algo, seed, out):
    P = Probe(F, algo, seed)
    F_, r = F, P.r
    res = {"field": F.name, "r": r, "seed": seed}
    one = F.one

    # identity (D)/(6)
    x, y = P.rvec(n), P.rvec(m)
    ok6 = (P.Wapply(P.had(P.a(x), P.b(y))) == [F.zero] * 25 and
           P.Wapply(P.had(P.ad(x), P.b(y))) == P.outer(x, y) and
           P.Wapply(P.had(P.a(x), P.bd(y))) == P.neg(P.outer(x, y)))
    res["(6)"] = ok6

    # all a_t, b_t nonzero forms; injectivity of a, b
    res["a_t,b_t != 0"] = all(any(not F.is_zero(c) for c in At) for At in P.A) and \
        all(any(not F.is_zero(c) for c in Bt) for Bt in P.B)
    res["a,b injective"] = rank(F, P.A) == n and rank(F, P.B) == m

    kerW = nullspace(F, P.W)
    res["dim kerW"] = len(kerW)
    assert len(kerW) == r - n * m

    # outer basis x_0..x_4 with full support of a(x_0)
    while True:
        x0 = P.rvec(n)
        if all(not F.is_zero(s) for s in P.a(x0)):
            xs = [x0] + [P.rvec(n) for _ in range(4)]
            if rank(F, xs) == 5:
                break
    E = [[one if i == j else F.zero for i in range(m)] for j in range(m)]  # y-basis

    def f(xv, yv):
        return P.had(P.a(xv), P.b(yv))

    J = [f(xs[0], e) for e in E]
    res["dim J"] = rank(F, J)
    lam = nullspace(F, J)  # rows: J^perp, (r-5) x r
    dimQ = r - n * m - m

    def Fmat(xv):  # (r-5) x 5 matrix of F_x in lambda-coordinates
        cols = [[dot(F, row, f(xv, e)) for row in lam] for e in E]
        return transpose(cols)

    def invariants(xs):
        Fs = [Fmat(xs[i]) for i in range(1, 5)]
        Lm = [sum((Fs[i][row] for i in range(4)), []) for row in range(len(lam))]
        l = rank(F, Lm)
        pairs = [(a_, b_) for a_ in range(4) for b_ in range(a_ + 1, 4)]
        Hcols = []
        for (a_, b_) in pairs:
            for k in range(m):
                col = []
                for blk in range(4):
                    if blk == a_:
                        col += [Fs[b_][row][k] for row in range(len(lam))]
                    elif blk == b_:
                        col += [F.neg(Fs[a_][row][k]) for row in range(len(lam))]
                    else:
                        col += [F.zero] * len(lam)
                Hcols.append(col)
        Hm = transpose(Hcols)
        return Fs, Lm, l, Hm, rank(F, Hm), Hcols

    Fs, Lm, l, Hm, h, Hcols = invariants(xs)
    res["l"], res["h"], res["dim Q"] = l, h, dimQ

    # Lemma 10: rank of Phi equals 20 + h
    g = lambda yv: [F.add(s, t) for s, t in zip(P.had(P.ad(xs[0]), P.b(yv)),
                                                 P.had(P.a(xs[0]), P.bd(yv)))]
    res["W g = 0"] = all(P.Wapply(g(e)) == [F.zero] * 25 for e in E)
    nl = len(lam)
    gl = [[dot(F, row, g(e)) for row in lam] for e in E]  # lambda-coords of g(e_k)
    Phicols = []
    for i in range(4):
        for k in range(m):
            col = [Fs[i][row][k] for row in range(nl)]
            for blk in range(4):
                col += [F.neg(s) for s in gl[k]] if blk == i else [F.zero] * nl
            Phicols.append(col)
    for hc in Hcols:
        Phicols.append([F.zero] * nl + hc)
    res["rk Phi"] = rank(F, transpose(Phicols))
    res["Lemma 10: rk Phi = 20 + h"] = res["rk Phi"] == 20 + h

    # rho via random gamma
    best, bestg = -1, None
    for _ in range(6):
        gam = P.rvec(4)
        M = [[F.zero] * 5 for _ in range(nl)]
        for i in range(4):
            M = [[F.add(s, F.mul(gam[i], t)) for s, t in zip(r1, r2)] for r1, r2 in zip(M, Fs[i])]
        rk = rank(F, M)
        if rk > best:
            best, bestg = rk, gam
    rho = best
    res["rho"] = rho
    i0 = next(i for i in range(4) if not F.is_zero(bestg[i]))
    x1 = [F.zero] * n
    for i in range(4):
        x1 = [F.add(s, F.mul(bestg[i], t)) for s, t in zip(x1, xs[i + 1])]
    xs2 = [xs[0], x1] + [xs[i + 1] for i in range(4) if i != i0]
    Fs, Lm, l2, Hm, h2, Hcols = invariants(xs2)
    res["l,h invariant under basis change"] = (l2, h2) == (l, h)
    F1, F2, F3, F4 = Fs
    assert rank(F, F1) == rho
    N = nullspace(F, F1)
    res["dim N"] = len(N)
    FN = []
    for Fj in (F2, F3, F4):
        for nv in N:
            FN.append([dot(F, row, nv) for row in Fj])
    delta = rank(F, FN) if FN else 0
    res["delta"] = delta
    # H(Gamma): parameters u2,u3,u4
    Gcols = []
    for j, Fj in ((1, F2), (2, F3), (3, F4)):
        for k in range(m):
            col = [Fj[row][k] for row in range(nl)]
            for blk in range(1, 4):
                col += [F.neg(F1[row][k]) for row in range(nl)] if blk == j else [F.zero] * nl
            Gcols.append(col)
    dimHG = rank(F, transpose(Gcols))
    res["dim H(Gamma)"] = dimHG
    # check that H(Gamma) lies in im H (it is the image of a subspace)
    res["H(Gamma) in im H"] = rank(F, transpose(Hcols + Gcols)) == h
    # pi : Q -> Q / im F1
    pi = nullspace(F, transpose(F1))  # rows orthogonal to columns of F1
    piF = [matmul(F, pi, Fj) for Fj in (F2, F3, F4)]
    Lbar = [sum((piF[i][row] for i in range(3)), []) for row in range(len(pi))]
    rkLbar = rank(F, Lbar) if pi else 0
    Hbcols = []
    for (a_, b_) in ((0, 1), (0, 2), (1, 2)):
        for k in range(m):
            col = []
            for blk in range(3):
                if blk == a_:
                    col += [piF[b_][row][k] for row in range(len(pi))]
                elif blk == b_:
                    col += [F.neg(piF[a_][row][k]) for row in range(len(pi))]
                else:
                    col += [F.zero] * len(pi)
            Hbcols.append(col)
    rkHbar = rank(F, transpose(Hbcols)) if pi else 0
    res["rk Lbar"], res["rk Hbar"] = rkLbar, rkHbar
    # projection of im H to entries 2..4 modulo im F1
    proj = []
    for hc in Hcols:
        col = []
        for blk in range(1, 4):
            seg = hc[blk * nl:(blk + 1) * nl]
            col += [dot(F, row, seg) for row in pi]
        proj.append(col)
    rkproj = rank(F, transpose(proj)) if pi else 0
    res["rk(projection of H)"] = rkproj
    # common kernel of F_1..F_4
    allF = [sum((Fs[i][row] for i in range(4)), []) for row in range(nl)]
    Kc = nullspace(F, [r_ for Fi in Fs for r_ in Fi])
    res["dim common kernel"] = len(Kc)

    # checks
    ch = {}
    ch["(1) 4*dimU + h <= l + 4*dimQ"] = 4 * m + h <= l + 4 * dimQ
    ch["(2) dim H(Gamma) = 3 rho + delta"] = dimHG == 3 * rho + delta
    ch["rk Lbar = l - rho"] = rkLbar == l - rho
    ch["rk Hbar >= rk Lbar (Lemma 11, d=3)"] = rkHbar >= rkLbar
    ch["rk projection = rk Hbar"] = rkproj == rkHbar
    ch["h >= dim H(Gamma) + rk Hbar"] = h >= dimHG + rkHbar
    ch["(3) h >= l + 2 rho + delta"] = h >= l + 2 * rho + delta
    ch["Lemma 13 (n=5): h >= 2 rho + l"] = h >= 2 * rho + l
    ch["Lemma 11 (d=4): 2h >= 3l"] = 2 * h >= 3 * l
    ch["Lemma 14: rho >= 4"] = rho >= 4
    ch["Yang (2): 4(r - 35) >= h - l"] = 4 * (r - 35) >= h - l
    res["checks"] = ch

    # transposition identity (T) of section 1.2
    res["(T)"] = check_T(F, P, algo)
    out.write(repr(res) + "\n")
    return res


def check_T(F, P, algo):
    rnd = P.rnd
    z = P.z
    one, zero = F.one, F.zero
    while True:
        S = [[F.random(rnd) for _ in range(n)] for _ in range(n)]
        R = [[F.random(rnd) for _ in range(m)] for _ in range(m)]
        if rank(F, S) == n and rank(F, R) == m:
            break
    T = [[one, F.neg(z)], [zero, one]]
    Tinv = [[one, z], [zero, one]]
    M = [[zero, one], [F.neg(one), zero]]
    Minv = [[zero, F.neg(one)], [one, zero]]

    def ev(form, X):
        return sum_(F, [F.mul(form[i][k], X[i][k]) for i in range(len(X)) for k in range(len(X[0]))])

    def alpha_tau(t, A):  # beta'_t(M A^T) = beta_t(T M A^T R^T)
        X = matmul(F, matmul(F, matmul(F, T, M), transpose(A)), transpose(R))
        return ev(algo[t][1], X)

    def beta_tau(t, B):  # alpha'_t(B^T M^{-1}) = alpha_t(S B^T M^{-1} T^{-1})
        X = matmul(F, matmul(F, matmul(F, S, transpose(B)), Minv), Tinv)
        return ev(algo[t][0], X)

    ok = True
    for _ in range(2):
        u, w = P.rvec(n), P.rvec(m)
        A = [[u[i], zero] for i in range(n)]            # u e_0^T  (5 x 2)
        B = [[zero] * m, list(w)]                         # e_1 w^T  (2 x 5)
        lhs = [F.mul(alpha_tau(t, A), beta_tau(t, B)) for t in range(len(algo))]
        Su = [dot(F, row, w) for row in S]                # S w
        Ru = [dot(F, row, u) for row in R]                # R u
        rhs = [F.neg(s) for s in P.had(P.a(Su), P.b(Ru))]
        ok &= lhs == rhs
    # the rotated transposition is again a decomposition: check on random A, B
    Arand = [[F.random(rnd) for _ in range(2)] for _ in range(n)]
    Brand = [[F.random(rnd) for _ in range(m)] for _ in range(2)]
    Sinv_rows = None
    tot = [[zero] * m for _ in range(n)]
    # C'_t = S^{-1} C_t R^{-T}, C^tau_t = C'_t^T
    Sinv = inverse(F, S)
    Rinv = inverse(F, R)
    for t in range(len(algo)):
        c = F.mul(alpha_tau(t, Arand), beta_tau(t, Brand))
        if F.is_zero(c):
            continue
        Cp = matmul(F, matmul(F, Sinv, algo[t][2]), transpose(Rinv))
        Ct = transpose(Cp)
        tot = [[F.add(s, F.mul(c, q)) for s, q in zip(r1, r2)] for r1, r2 in zip(tot, Ct)]
    ok &= tot == matmul(F, Arand, Brand)
    return ok


def sum_(F, xs):
    s = F.zero
    for x in xs:
        s = F.add(s, x)
    return s


def inverse(F, M):
    k = len(M)
    aug = [row + [F.one if i == j else F.zero for j in range(k)] for i, row in enumerate(M)]
    R, piv = rref(F, aug)
    assert piv[:k] == list(range(k))
    return [row[k:] for row in R]
