#!/usr/bin/env python3
"""S7-01, auxiliary computation 2 (exploration only, proves nothing).

Reads the stored algorithms verfahren/3x2x{5,6,7}-r{25,30,35}-hk71.json, reduces
them modulo a large prime p, applies a random change of basis (S, T) as in K-10,
scales as in K-12 and computes the objects of the 3x2x7 core for the result:
SN1, SN2, (FE), |Y|, |Omega|, dim Q, rk L, rk H, dim N, Delta, dim S-hat,
dim K', dim(J + a1 J + a2 J), dim K'', whether K'' is an A-module,
dim J^3_0, whether Theta(J^3_0) lies in K'', and the space
W2 = {v in J : v * P_2 subset of J} (for m = 7, r = 34 this is K * w).

Everything is computed over GF(p) with random (S, T). This is a heuristic
picture of a generic normal form over an infinite field, nothing more.
Usage: python3 hk_invarianten.py [seed]   (run from the repository root)
"""
import json
import random
import sys

P = 2147483647  # prime 2^31 - 1


def inv(a):
    return pow(a % P, P - 2, P)


def rref(rows):
    """Row-reduce a list of vectors over GF(p); return list of pivot rows."""
    rows = [[x % P for x in r] for r in rows]
    basis = []  # list of (pivot, row)
    for r in rows:
        for piv, b in basis:
            if r[piv]:
                c = r[piv]
                r = [(x - c * y) % P for x, y in zip(r, b)]
        nz = next((i for i, x in enumerate(r) if x), None)
        if nz is None:
            continue
        c = inv(r[nz])
        r = [(x * c) % P for x in r]
        new = []
        for piv, b in basis:
            if b[nz]:
                d = b[nz]
                b = [(x - d * y) % P for x, y in zip(b, r)]
            new.append((piv, b))
        basis = new + [(nz, r)]
    return basis


def span(vecs):
    return [b for _, b in rref(vecs)]


def dim(vecs):
    return len(rref(vecs))


def contains(basis_vecs, v):
    return dim(basis_vecs + [v]) == dim(basis_vecs)


def subset(A, B):
    return all(contains(B, a) for a in A)


def nullspace(M, ncols):
    """Kernel of the matrix M (list of rows) acting on column vectors."""
    basis = rref(M)
    pivs = [p for p, _ in basis]
    free = [j for j in range(ncols) if j not in pivs]
    out = []
    for f in free:
        v = [0] * ncols
        v[f] = 1
        for piv, row in basis:
            v[piv] = (-row[f]) % P
        out.append(v)
    return out


def mul(a, b):
    return [(x * y) % P for x, y in zip(a, b)]


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) % P for j in range(len(B[0]))]
            for i in range(len(A))]


def transpose(A):
    return [list(r) for r in zip(*A)]


def inv2(T):
    d = (T[0][0] * T[1][1] - T[0][1] * T[1][0]) % P
    di = inv(d)
    return [[T[1][1] * di % P, -T[0][1] * di % P], [-T[1][0] * di % P, T[0][0] * di % P]]


def inv3(S):
    # adjugate / det
    a = S
    det = (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
           - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
           + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])) % P
    di = inv(det)
    cof = [[0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            mi = [[a[x][y] for y in range(3) if y != j] for x in range(3) if x != i]
            cof[i][j] = ((-1) ** (i + j)) * (mi[0][0] * mi[1][1] - mi[0][1] * mi[1][0])
    return [[cof[j][i] * di % P for j in range(3)] for i in range(3)], det


def brent_ok(al, be, C, m):
    r = len(al)
    for i in range(3):
        for j in range(2):
            for k in range(2):
                for l in range(m):
                    for i2 in range(3):
                        for l2 in range(m):
                            s = sum(al[t][i][j] * be[t][k][l] * C[t][i2][l2] for t in range(r)) % P
                            want = 1 if (j == k and i == i2 and l == l2) else 0
                            if s != want:
                                return False
    return True


def rank_mat(M):
    return dim([list(r) for r in M])


def analyse(path, rng):
    d = json.load(open(path))
    m, r = d["m"], d["rank"]
    al = [[[int(x) % P for x in row] for row in pr["u"]] for pr in d["products"]]
    be = [[[int(x) % P for x in row] for row in pr["v"]] for pr in d["products"]]
    C = [[[int(x) % P for x in row] for row in pr["w"]] for pr in d["products"]]
    assert brent_ok(al, be, C, m), "input fails Brent equations mod p"
    ranks_before = [rank_mat(a) for a in al]
    # random change of basis (K-10)
    while True:
        S = [[rng.randrange(P) for _ in range(3)] for _ in range(3)]
        T = [[rng.randrange(P) for _ in range(2)] for _ in range(2)]
        Si, detS = inv3(S)
        if detS and (T[0][0] * T[1][1] - T[0][1] * T[1][0]) % P:
            break
    Ti = inv2(T)
    al2 = [matmul(matmul(transpose(S), a), transpose(T)) for a in al]
    be2 = [matmul(transpose(Ti), b) for b in be]
    C2 = [matmul(Si, c) for c in C]
    assert brent_ok(al2, be2, C2, m)
    # SN1 and scaling (K-12)
    sn1 = all(a[0][0] for a in al2)
    assert sn1, "SN1 fails for this (S, T); rerun with another seed"
    alh = [[[x * inv(a[0][0]) % P for x in row] for row in a] for a in al2]
    Ch = [[[x * a[0][0] % P for x in row] for row in c] for a, c in zip(al2, C2)]
    beh = be2
    assert brent_ok(alh, beh, Ch, m)
    ranks = [rank_mat(a) for a in alh]
    assert ranks == ranks_before
    a = [[alh[t][i][0] for t in range(r)] for i in range(3)]
    b = [[alh[t][i][1] for t in range(r)] for i in range(3)]
    p_ = [[beh[t][0][k] for t in range(r)] for k in range(m)]
    q_ = [[beh[t][1][k] for t in range(r)] for k in range(m)]
    pts = [(a[1][t], a[2][t]) for t in range(r)]
    Y = [t for t in range(r) if ranks[t] == 1]
    Om = [t for t in range(r) if ranks[t] == 2]
    # (FE)
    fe = True
    for t in range(r):
        for t2 in range(t + 1, r):
            if pts[t] == pts[t2] and not (alh[t] == alh[t2] or (ranks[t] == 1 and ranks[t2] == 1)):
                fe = False
    # SN2: for every line through two distinct a-points, beta restricted to the
    # complement must be injective on K^{2 x m}
    Bmat = [[beh[t][j][l] for j in range(2) for l in range(m)] for t in range(r)]
    distinct = sorted(set(pts))
    sn2 = True
    lines = set()
    if len(distinct) == 1:
        lines.add(tuple(range(r)))
    for i1 in range(len(distinct)):
        for i2 in range(i1 + 1, len(distinct)):
            (x1, y1), (x2, y2) = distinct[i1], distinct[i2]
            # line g0 + g1 x + g2 y = 0 through both points
            g1, g2 = (y2 - y1) % P, (x1 - x2) % P
            g0 = (-(g1 * x1 + g2 * y1)) % P
            Z = tuple(t for t in range(r) if (g0 + g1 * pts[t][0] + g2 * pts[t][1]) % P == 0)
            lines.add(Z)
    for Z in lines:
        rows = [Bmat[t] for t in range(r) if t not in Z]
        if dim(rows) < 2 * m:
            sn2 = False
    # W and K'
    Wrows = [[Ch[t][i][l] for t in range(r)] for i in range(3) for l in range(m)]
    Kp = nullspace(Wrows, r)
    J = span(q_)
    dimJ = len(J)
    aJ = span(J + [mul(a[1], j) for j in J] + [mul(a[2], j) for j in J])
    dimQ = len(Kp) - dimJ
    rkL = len(aJ) - dimJ
    # N via coordinates y: j(y) = sum y_k q_k; a_i * j(y) in J
    # compute f0(N) = {j in J : a1 j in J, a2 j in J}
    # parametrise J by its basis (J has dim m if q_k independent)
    Jb = J
    def in_J_condition_space(basis, conds):
        # subspace of span(basis) of vectors v with c*v in target for each (c, target)
        n = len(basis)
        # unknown coefficients x in K^n; for each (c, target): c*(sum x_i b_i) in span(target)
        # use complement test: build matrix whose kernel is the solution
        rows_all = []
        for c, target in conds:
            tb = span(target)
            # projection modulo span(target): find linear functionals vanishing on target
            # functionals = nullspace of target (as rows) acting on K^r
            funcs = nullspace(tb, r) if tb else [[1 if i == j else 0 for i in range(r)] for j in range(r)]
            # nullspace(tb) gives vectors x with tb x = 0; we need functionals phi with phi(target)=0:
            # those are exactly rows phi with tb . phi = 0, i.e. phi in nullspace(tb)
            for phi in funcs:
                rows_all.append([sum(phi[t] * c[t] * bv[t] for t in range(r)) % P for bv in basis])
        if not rows_all:
            return basis
        ker = nullspace(rows_all, n)
        return span([[sum(x[i] * basis[i][t] for i in range(n)) % P for t in range(r)] for x in ker])
    f0N = in_J_condition_space(Jb, [(a[1], J), (a[2], J)])
    dimN = len(f0N)
    rkH = m - dimN
    f0S = in_J_condition_space(f0N, [(a[1], f0N), (a[2], f0N)]) if f0N else []
    dimS = len(f0S)
    # W2 = {v in J : v*P_2 in J}: v, a_i v, a_i a_k v in J
    ones = [1] * r
    monos2 = [ones, a[1], a[2], mul(a[1], a[1]), mul(a[1], a[2]), mul(a[2], a[2])]
    W2 = in_J_condition_space(J, [(mo, J) for mo in monos2[1:]])
    # K'' and A-module property
    Kpp = span(Kp + [mul(a[1], v) for v in Kp] + [mul(a[2], v) for v in Kp])
    amod = subset([mul(a[1], v) for v in Kpp] + [mul(a[2], v) for v in Kpp], Kpp)
    # J^3_0 and Theta
    # J^3_0 = kernel of (j0,j1,j2) -> j0 + a1 j1 + a2 j2 on J^3
    n = dimJ
    gens = J + [mul(a[1], j) for j in J] + [mul(a[2], j) for j in J]
    M = [[gens[c][t] for c in range(3 * n)] for t in range(r)]
    ker = nullspace(M, 3 * n)
    dimJ30 = len(ker)
    theta = []
    for x in ker:
        j = [[sum(x[i * n + c] * J[c][t] for c in range(n)) % P for t in range(r)] for i in range(3)]
        theta.append([sum(b[i][t] * j[i][t] for i in range(3)) % P for t in range(r)])
    theta_in_Kpp = subset(theta, Kpp)
    dimTheta = dim(theta)
    theta_cap_Kp = dimTheta + len(Kp) - dim(theta + Kp)
    # Theta(J^3_0) inside K^Omega ?
    theta_on_Om = all(all(v[t] == 0 for t in Y) for v in theta)
    # does W2 vanish on Omega ?
    W2_on_Om_zero = all(all(v[t] == 0 for t in Om) for v in W2)
    fibres = {}
    for t in range(r):
        fibres.setdefault(pts[t], []).append(t)
    om_fibre_sizes = sorted(len(v) for v in fibres.values() if v[0] in Om)
    y_fibre_ok = True
    for xi, ts in fibres.items():
        if ts[0] in Y:
            M = [[v[t] if t in ts else 0 for t in range(r)] for v in Kpp]
            if len(ts) != 2 * dim(M):
                y_fibre_ok = False
    KOm = [[1 if t == z else 0 for t in range(r)] for z in Om]
    Kp_cap_KOm = len(Kp) + len(KOm) - dim(Kp + KOm)
    Kpp_eq_Kp_plus_KOm = dim(Kp + KOm) == len(Kpp) and subset(Kp + KOm, Kpp)
    res = dict(
        file=path.split("/")[-1], m=m, r=r, SN1=sn1, SN2=sn2, FE=fe,
        Y=len(Y), Om=len(Om), fibres=len(fibres),
        max_fibre=max(len(v) for v in fibres.values()),
        dimJ=dimJ, dimKp=len(Kp), dimQ=dimQ, rkL=rkL, rkH=rkH, dimN=dimN,
        Delta=2 * rkH - rkL, dimS=dimS, dim_J_aJ=len(aJ),
        dimKpp=len(Kpp), Kpp_A_module=amod, dimJ30=dimJ30, dimTheta=dimTheta,
        Theta_cap_Kp=theta_cap_Kp, Theta_in_Kpp=theta_in_Kpp, Theta_in_KOmega=theta_on_Om,
        dimW2=len(W2), W2_zero_on_Omega=W2_on_Om_zero,
        Omega_fibre_sizes=om_fibre_sizes, Y_fibres_size_2d=y_fibre_ok,
        Kp_cap_KOmega=Kp_cap_KOm, Kpp_eq_Kp_plus_KOmega=Kpp_eq_Kp_plus_KOm,
    )
    return res


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rng = random.Random(seed)
    for f in ["verfahren/3x2x5-r25-hk71.json", "verfahren/3x2x6-r30-hk71.json",
              "verfahren/3x2x7-r35-hk71.json"]:
        res = analyse(f, rng)
        print(json.dumps(res))


if __name__ == "__main__":
    main()
