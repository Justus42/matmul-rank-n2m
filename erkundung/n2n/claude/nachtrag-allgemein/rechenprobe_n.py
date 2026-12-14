"""Positive control for erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md at general n.

Given an explicit <n,2,n> algorithm of length r, evaluate at p = (1,z), v = (-z,1)^T for a
random z and compute J, l, h, rho, N, delta, dim H(Gamma), rk Lbar, rk Hbar, rk Phi; check
Yang's (1), Lemma 10, Lemma 14, the star formula (2), the bound (3) for n-2 components,
the inequality (4) and identity (8) (= (D) for the three derivative cases).
This is a positive control, not a proof.
"""
import random
from felder import rank, nullspace, transpose, matmul, dot


def vsum(F, xs):
    s = F.zero
    for x in xs:
        s = F.add(s, x)
    return s


def run(F, algo, n, seed, out):
    rnd = random.Random(seed)
    r = len(algo)
    d = n - 1
    one, zero = F.one, F.zero

    def nonzero():
        while True:
            x = F.random(rnd)
            if not F.is_zero(x):
                return x

    rv = lambda k: [F.random(rnd) for _ in range(k)]
    z = nonzero()
    p, v, Dp, Dv = [one, z], [F.neg(z), one], [zero, one], [F.neg(one), zero]
    A = [[dot(F, al[i], p) for i in range(n)] for al, _, _ in algo]
    Ad = [[dot(F, al[i], Dp) for i in range(n)] for al, _, _ in algo]
    B = [[dot(F, [be[0][j], be[1][j]], v) for j in range(n)] for _, be, _ in algo]
    Bd = [[dot(F, [be[0][j], be[1][j]], Dv) for j in range(n)] for _, be, _ in algo]
    W = [[C[a][b] for (_, _, C) in algo] for a in range(n) for b in range(n)]
    ev = lambda M, x: [dot(F, row, x) for row in M]
    had = lambda u, w: [F.mul(s, t) for s, t in zip(u, w)]
    Wap = lambda c: [dot(F, row, c) for row in W]
    outer = lambda x, y: [F.mul(s, t) for s in x for t in y]
    res = {"field": F.name, "n": n, "r": r, "seed": seed}

    x, y = rv(n), rv(n)
    res["(8)"] = (Wap(had(ev(A, x), ev(B, y))) == [zero] * (n * n) and
                  Wap(had(ev(Ad, x), ev(B, y))) == outer(x, y) and
                  Wap(had(ev(A, x), ev(Bd, y))) == [F.neg(s) for s in outer(x, y)])
    res["a,b injective"] = rank(F, A) == n and rank(F, B) == n
    kerW = nullspace(F, W)
    res["dim kerW"] = len(kerW)
    while True:
        x0 = rv(n)
        if all(not F.is_zero(s) for s in ev(A, x0)):
            xs = [x0] + [rv(n) for _ in range(d)]
            if rank(F, xs) == n:
                break
    E = [[one if i == j else zero for i in range(n)] for j in range(n)]
    f = lambda xv, yv: had(ev(A, xv), ev(B, yv))
    J = [f(x0, e) for e in E]
    res["dim J"] = rank(F, J)
    lam = nullspace(F, J)
    nl = len(lam)
    dimQ = r - n * n - n
    res["dim Q"] = dimQ

    def Fmat(xv):
        return transpose([[dot(F, row, f(xv, e)) for row in lam] for e in E])

    def skew_cols(Fs, rowsz):
        k = len(Fs)
        cols = []
        for a_ in range(k):
            for b_ in range(a_ + 1, k):
                for c in range(n):
                    col = []
                    for blk in range(k):
                        if blk == a_:
                            col += [Fs[b_][q][c] for q in range(rowsz)]
                        elif blk == b_:
                            col += [F.neg(Fs[a_][q][c]) for q in range(rowsz)]
                        else:
                            col += [zero] * rowsz
                    cols.append(col)
        return cols

    def invariants(xs):
        Fs = [Fmat(xs[i]) for i in range(1, n)]
        Lm = [sum((Fs[i][q] for i in range(d)), []) for q in range(nl)]
        Hc = skew_cols(Fs, nl)
        return Fs, rank(F, Lm), rank(F, transpose(Hc)), Hc

    Fs, l, h, Hc = invariants(xs)
    res["l"], res["h"] = l, h
    # Lemma 10: rank Phi = (n-1) n + h
    g = lambda yv: [F.add(s, t) for s, t in zip(had(ev(Ad, x0), ev(B, yv)),
                                                 had(ev(A, x0), ev(Bd, yv)))]
    gl = [[dot(F, row, g(e)) for row in lam] for e in E]
    Phi = []
    for i in range(d):
        for c in range(n):
            col = [Fs[i][q][c] for q in range(nl)]
            for blk in range(d):
                col += [F.neg(s) for s in gl[c]] if blk == i else [zero] * nl
            Phi.append(col)
    Phi += [[zero] * nl + hc for hc in Hc]
    res["rk Phi"] = rank(F, transpose(Phi))
    # rho via random gamma
    best, bg = -1, None
    for _ in range(6):
        gam = rv(d)
        M = [[vsum(F, [F.mul(gam[i], Fs[i][q][c]) for i in range(d)]) for c in range(n)]
             for q in range(nl)]
        rk = rank(F, M)
        if rk > best:
            best, bg = rk, gam
    rho = best
    res["rho"] = rho
    i0 = next(i for i in range(d) if not F.is_zero(bg[i]))
    x1 = [vsum(F, [F.mul(bg[i], xs[i + 1][c]) for i in range(d)]) for c in range(n)]
    xs2 = [xs[0], x1] + [xs[i + 1] for i in range(d) if i != i0]
    Fs, l2, h2, Hc = invariants(xs2)
    res["l,h invariant"] = (l2, h2) == (l, h)
    F1 = Fs[0]
    N = nullspace(F, F1)
    res["dim N"] = len(N)
    FN = [[dot(F, row, nv) for row in Fj] for Fj in Fs[1:] for nv in N]
    delta = rank(F, FN) if FN else 0
    res["delta"] = delta
    G = []
    for j in range(1, d):
        for c in range(n):
            col = [Fs[j][q][c] for q in range(nl)]
            for blk in range(1, d):
                col += [F.neg(F1[q][c]) for q in range(nl)] if blk == j else [zero] * nl
            G.append(col)
    dHG = rank(F, transpose(G))
    res["dim H(Gamma)"] = dHG
    res["H(Gamma) in im H"] = rank(F, transpose(Hc + G)) == h
    pi = nullspace(F, transpose(F1))
    piF = [matmul(F, pi, Fj) for Fj in Fs[1:]]
    rkLb = rank(F, [sum((piF[i][q] for i in range(d - 1)), []) for q in range(len(pi))])
    rkHb = rank(F, transpose(skew_cols(piF, len(pi))))
    proj = []
    for hc in Hc:
        col = []
        for blk in range(1, d):
            col += [dot(F, row, hc[blk * nl:(blk + 1) * nl]) for row in pi]
        proj.append(col)
    rkproj = rank(F, transpose(proj))
    res["rk Lbar"], res["rk Hbar"], res["rk T(H)"] = rkLb, rkHb, rkproj
    Kc = nullspace(F, [row for Fi in Fs for row in Fi])
    res["dim common kernel"] = len(Kc)
    ch = {}
    ch["(1) (n-1)n + h <= l + (n-1) dimQ"] = (n - 1) * n + h <= l + (n - 1) * dimQ
    ch["Lemma 10: rk Phi = (n-1)n + h"] = res["rk Phi"] == (n - 1) * n + h
    ch["Lemma 14: rho >= n-1"] = rho >= n - 1
    ch["(2) dim H(Gamma) = (n-2) rho + delta"] = dHG == (n - 2) * rho + delta
    ch["rk Lbar = l - rho"] = rkLb == l - rho
    ch["rk T(H) = rk Hbar"] = rkproj == rkHb
    ch["(3) 2 rk Hbar >= (n-3)(l - rho)"] = 2 * rkHb >= (n - 3) * (l - rho)
    ch["h >= dim H(Gamma) + rk Hbar"] = h >= dHG + rkHb
    ch["(4) 2(h-l) >= 2(n-3)rho + 2 delta + (n-5)(l-rho)"] = \
        2 * (h - l) >= 2 * (n - 3) * rho + 2 * delta + (n - 5) * (l - rho)
    ch["Lemma 11 (d=n-1): 2h >= (n-2) l"] = 2 * h >= (n - 2) * l
    res["checks"] = ch
    res["(h-l) vs (n-1)(r - (n+2)n)"] = (h - l, (n - 1) * (r - (n + 2) * n))
    out.write(repr(res) + "\n")
    return res
