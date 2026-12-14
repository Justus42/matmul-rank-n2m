"""Positive control for erkundung/n2n/chatgpt-rechteck-dreierkette.md at <n,2,m>, m >= n.

At p = (1,z), v = (-z,1)^T, z random: J, l, h, rho, N (common kernel), delta, dim H(Gamma),
rk Lbar, rk Hbar, rk Phi; checks Yang's (1), Lemma 10, Lemma 14, (2), (3) and (8).
If the common kernel N is nonzero: (S_y) and (R) for E_y (injective, not surjective when
m > n), with z + eps (dual numbers).  If dim N >= 2: the shortening of section 3.2 with
dim(C + M C) and (12).  Positive control, not a proof.
"""
import os
import random
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "nachtrag-allgemein"))
from felder import rank, nullspace, transpose, matmul, dot, rref, Dual  # noqa: E402


def vsum(F, xs):
    s = F.zero
    for x in xs:
        s = F.add(s, x)
    return s


def run(F, algo, n, m, seed, out):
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
    B = [[dot(F, [be[0][j], be[1][j]], v) for j in range(m)] for _, be, _ in algo]
    Bd = [[dot(F, [be[0][j], be[1][j]], Dv) for j in range(m)] for _, be, _ in algo]
    W = [[C[a][b] for (_, _, C) in algo] for a in range(n) for b in range(m)]
    ev = lambda M, x: [dot(F, row, x) for row in M]
    had = lambda u, w: [F.mul(s, t) for s, t in zip(u, w)]
    Wap = lambda c: [dot(F, row, c) for row in W]
    outer = lambda x, y: [F.mul(s, t) for s in x for t in y]
    res = {"field": F.name, "n": n, "m": m, "r": r, "seed": seed}
    x, y = rv(n), rv(m)
    res["(8)"] = (Wap(had(ev(A, x), ev(B, y))) == [zero] * (n * m) and
                  Wap(had(ev(Ad, x), ev(B, y))) == outer(x, y) and
                  Wap(had(ev(A, x), ev(Bd, y))) == [F.neg(s) for s in outer(x, y)])
    res["a,b injective"] = rank(F, A) == n and rank(F, B) == m
    res["dim kerW"] = len(nullspace(F, W))
    while True:
        x0 = rv(n)
        if all(not F.is_zero(s) for s in ev(A, x0)):
            xs = [x0] + [rv(n) for _ in range(d)]
            if rank(F, xs) == n:
                break
    Ey = [[one if i == j else zero for i in range(m)] for j in range(m)]
    f = lambda xv, yv: had(ev(A, xv), ev(B, yv))
    J = [f(x0, e) for e in Ey]
    res["dim J"] = rank(F, J)
    lam = nullspace(F, J)
    nl = len(lam)
    dimQ = r - n * m - m
    res["dim Q"] = dimQ

    def Fmat(xv):
        return transpose([[dot(F, row, f(xv, e)) for row in lam] for e in Ey])

    def skew_cols(Fs, rowsz):
        k = len(Fs)
        cols = []
        for a_ in range(k):
            for b_ in range(a_ + 1, k):
                for c in range(m):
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
    g = lambda yv: [F.add(s, t) for s, t in zip(had(ev(Ad, x0), ev(B, yv)),
                                                 had(ev(A, x0), ev(Bd, yv)))]
    gl = [[dot(F, row, g(e)) for row in lam] for e in Ey]
    Phi = []
    for i in range(d):
        for c in range(m):
            col = [Fs[i][q][c] for q in range(nl)]
            for blk in range(d):
                col += [F.neg(s) for s in gl[c]] if blk == i else [zero] * nl
            Phi.append(col)
    Phi += [[zero] * nl + hc for hc in Hc]
    res["rk Phi"] = rank(F, transpose(Phi))
    best, bg = -1, None
    for _ in range(6):
        gam = rv(d)
        M = [[vsum(F, [F.mul(gam[i], Fs[i][q][c]) for i in range(d)]) for c in range(m)]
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
    res["dim ker F1"] = len(N)
    FN = [[dot(F, row, nv) for row in Fj] for Fj in Fs[1:] for nv in N]
    delta = rank(F, FN) if FN else 0
    res["delta"] = delta
    G = []
    for j in range(1, d):
        for c in range(m):
            col = [Fs[j][q][c] for q in range(nl)]
            for blk in range(1, d):
                col += [F.neg(F1[q][c]) for q in range(nl)] if blk == j else [zero] * nl
            G.append(col)
    dHG = rank(F, transpose(G))
    res["dim H(Gamma)"] = dHG
    pi = nullspace(F, transpose(F1))
    piF = [matmul(F, pi, Fj) for Fj in Fs[1:]]
    rkLb = rank(F, [sum((piF[i][q] for i in range(d - 1)), []) for q in range(len(pi))])
    rkHb = rank(F, transpose(skew_cols(piF, len(pi))))
    res["rk Lbar"], res["rk Hbar"] = rkLb, rkHb
    Kc = nullspace(F, [row for Fi in Fs for row in Fi])
    res["dim common kernel"] = len(Kc)
    ch = {}
    ch["(1) (n-1)m + h <= l + (n-1) dimQ"] = (n - 1) * m + h <= l + (n - 1) * dimQ
    ch["Lemma 10: rk Phi = (n-1)m + h"] = res["rk Phi"] == (n - 1) * m + h
    ch["Lemma 14: rho >= n-1"] = rho >= n - 1
    ch["(2) dim H(Gamma) = (n-2) rho + delta"] = dHG == (n - 2) * rho + delta
    ch["rk Lbar = l - rho"] = rkLb == l - rho
    ch["2 rk Hbar >= (n-3)(l-rho)"] = 2 * rkHb >= (n - 3) * (l - rho)
    ch["h >= dim H(Gamma) + rk Hbar"] = h >= dHG + rkHb
    ch["(3) 2(h-l) >= 2(n-3)rho + 2 delta + (n-5)(l-rho)"] = \
        2 * (h - l) >= 2 * (n - 3) * rho + 2 * delta + (n - 5) * (l - rho)
    ch["m = n or dim common kernel <= m - n (else section 3 would contradict)"] = m == n or len(Kc) <= m - n
    res["checks"] = ch
    res["h-l vs (n-1)(n-3) + (n-1)(r - r_Yang)"] = (h - l, (n - 1) * (r - (n + 2) * m - n + 3) + (n - 1) * (n - 3))
    # common kernel in the original coordinates: y with Psi(e_i, y) in J for all i
    rows = []
    for i in range(n):
        ei = [one if q == i else zero for q in range(n)]
        for row in lam:
            rows.append([dot(F, row, f(ei, e)) for e in Ey])
    Nc = nullspace(F, rows)
    res["dim N (direct)"] = len(Nc)
    if Nc:
        res.update(sym_checks(F, algo, n, m, z, x0, Nc, rnd))
    out.write(repr(res) + "\n")
    return res


def sym_checks(F, algo, n, m, z, x0, Nc, rnd):
    """(S_y), (R) for injective E_y via dual numbers; for dim N >= 2 the shortening."""
    D = Dual(F)
    L = D.lift
    r = len(algo)
    out = {}
    ze = (z, F.one)
    v = [D.neg(ze), D.one]
    A = [[D.add(L(al[i][0]), D.mul(L(al[i][1]), ze)) for i in range(n)] for al, _, _ in algo]
    B = [[D.add(D.mul(L(be[0][j]), v[0]), L(be[1][j])) for j in range(m)] for _, be, _ in algo]
    Wm = [[C[a][b] for (_, _, C) in algo] for a in range(n) for b in range(m)]
    A0 = [[x[0] for x in row] for row in A]
    B0 = [[x[0] for x in row] for row in B]
    a0d = [vsum(D, [D.mul(A[t][i], L(x0[i])) for i in range(n)]) for t in range(r)]
    # a rational y(z) in N: solve, over dual numbers, Psi(e_i, y) = Psi(x_0, w_i) with a
    # normalisation that fixes y in the (dim N)-dim kernel: y_k = c_k for a pivot set
    coeffs = [F.random(rnd) for _ in Nc]
    y_real = [vsum(F, [F.mul(cf, vec[j]) for cf, vec in zip(coeffs, Nc)]) for j in range(m)]
    # pivot coordinates of Nc to fix the free parameters
    R, piv = rref(F, Nc)
    fixed = {piv[q]: vsum(F, [F.mul(coeffs[a], Nc[a][piv[q]]) for a in range(len(Nc))])
             for q in range(len(piv))}
    unk = [("y", j) for j in range(m) if j not in fixed] + \
          [("w", i, j) for i in range(n) for j in range(m)]
    eqs, rhs = [], []
    for i in range(n):
        for t in range(r):
            row = []
            for u in unk:
                if u[0] == "y":
                    row.append(D.mul(A[t][i], B[t][u[1]]))
                else:
                    row.append(D.neg(D.mul(a0d[t], B[t][u[2]])) if u[1] == i else D.zero)
            eqs.append(row)
            rhs.append(D.neg(vsum(D, [D.mul(D.mul(A[t][i], B[t][j]), L(fixed[j])) for j in fixed])))
    sol = solve_overdet(D, eqs, rhs)
    yst = [L(fixed[j]) if j in fixed else None for j in range(m)]
    for u, val in zip(unk, sol):
        if u[0] == "y":
            yst[u[1]] = val
    Ecols = [[val for u, val in zip(unk, sol) if u[0] == "w" and u[1] == i] for i in range(n)]
    by = [vsum(D, [D.mul(B[t][j], yst[j]) for j in range(m)]) for t in range(r)]
    mu = [D.mul(by[t], D.inv(a0d[t])) for t in range(r)]
    okS = all(vsum(D, [D.mul(B[t][j], Ecols[i][j]) for j in range(m)]) == D.mul(mu[t], A[t][i])
              for t in range(r) for i in range(n))
    out["(S_y) incl. d/dz"] = okS
    Er = transpose([[c[0] for c in col] for col in Ecols])  # m x n
    out["E_y injective (rank n)"] = rank(F, transpose(Er)) == n
    out["zero weights mu_t (count)"] = sum(1 for x in mu if F.is_zero(x[0]))
    out["zero weights have d mu_t = 0"] = all(F.is_zero(x[1]) for x in mu if F.is_zero(x[0]))
    Dmu = [x[1] for x in mu]
    okR = True
    for i in range(n):
        for j in range(n):
            c = [F.mul(Dmu[t], F.mul(A0[t][i], A0[t][j])) for t in range(r)]
            lhs = [dot(F, row, c) for row in Wm]
            rhsm = []
            for a in range(n):
                for b in range(m):
                    val = F.zero
                    if a == j:
                        val = F.add(val, Er[b][i])
                    if a == i:
                        val = F.add(val, Er[b][j])
                    rhsm.append(F.neg(val))
            okR &= lhs == rhsm
    out["(R)"] = okR
    if len(Nc) >= 2:
        out.update(shortening(F, A0, B0, x0, Nc, rnd, n, m))
    return out


def rand_coeffs(F, rnd, k):
    return [F.random(rnd) for _ in range(k)]


def shortening(F, A0, B0, x0, Nc, rnd, n, m):
    """Section 3.2 with s' = dim N: Z of size s'-2, N', S_*, C, M; dim(C + M C), (12)."""
    r = len(A0)
    s = len(Nc)
    bN = [[dot(F, B0[t], y) for t in range(r)] for y in Nc]       # s x r
    # choose Z: s-2 coordinates with independent restrictions
    Z = []
    for t in range(r):
        if len(Z) == s - 2:
            break
        if rank(F, [[row[q] for q in Z + [t]] for row in bN]) == len(Z) + 1:
            Z.append(t)
    # N' = {y in N : b(y)_t = 0 for t in Z}
    cs = nullspace(F, [[bN[a][t] for a in range(s)] for t in Z], ncols=s) if Z else \
        [[F.one if a == b else F.zero for a in range(s)] for b in range(s)]
    Np = [[vsum(F, [F.mul(c[a], Nc[a][j]) for a in range(s)]) for j in range(m)] for c in cs]
    out = {"dim N'": len(Np)}
    Bfull = [[dot(F, B0[t], [1 if q == j else 0 for q in range(m)]) for t in range(r)]
             for j in range(m)]
    Bp = nullspace(F, [[row[t] for row in Bfull] for t in Z], ncols=m) if Z else None
    out["dim B'"] = len(Bp) if Z else m
    y0 = [vsum(F, [F.mul(F.random(rnd), yv[j]) for yv in Np]) for j in range(m)]
    y1 = Np[0] if rank(F, [y0, Np[0]]) == 2 else Np[1]
    b0 = [dot(F, B0[t], y0) for t in range(r)]
    b1 = [dot(F, B0[t], y1) for t in range(r)]
    Sst = [t for t in range(r) if not F.is_zero(b0[t]) or not F.is_zero(b1[t])]
    out["b(y0) full on S_*"] = all(not F.is_zero(b0[t]) for t in Sst)
    a0 = [dot(F, A0[t], x0) for t in range(r)]
    Cb = [[F.mul(dot(F, A0[t], [1 if q == i else 0 for q in range(n)]), F.inv(a0[t]))
           for t in Sst] for i in range(n)]
    Mdiag = [F.mul(b1[t], F.inv(b0[t])) for t in Sst]
    MC = [[F.mul(Mdiag[k], c[k]) for k in range(len(Sst))] for c in Cb]
    out["dim C"] = rank(F, Cb)
    out["dim(C + M C)"] = rank(F, Cb + MC)
    eig = 0
    for lamv in set(Mdiag):
        # c in C with (M - lam) c = 0
        Mm = [[F.mul(F.sub(Mdiag[k], lamv), Cb[i][k]) for i in range(n)] for k in range(len(Sst))]
        eig += len(nullspace(F, Mm))
    out["(12) no eigenvector in C"] = eig == 0
    return out


def solve_overdet(D, eqs, rhs):
    A = [row[:] + [b] for row, b in zip(eqs, rhs)]
    nun = len(eqs[0])
    r = 0
    for c in range(nun):
        p = next((i for i in range(r, len(A)) if D.is_unit(A[i][c])), None)
        assert p is not None, "no unit pivot"
        A[r], A[p] = A[p], A[r]
        iv = D.inv(A[r][c])
        A[r] = [D.mul(iv, x) for x in A[r]]
        for i in range(len(A)):
            if i != r and not D.is_zero(A[i][c]):
                f = A[i][c]
                A[i] = [D.sub(x, D.mul(f, y)) for x, y in zip(A[i], A[r])]
        r += 1
    assert all(D.is_zero(x) for row in A[r:] for x in row), "inconsistent"
    return [A[i][nun] for i in range(nun)]
