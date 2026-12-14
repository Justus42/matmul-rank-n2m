"""Sections 2.1-2.4 of the general proposal (= 3.2 and 4 of the n = 5 file) at general n,
on an algorithm that has a common kernel N of F_1..F_{n-1}.  Adapted from
erkundung/n2n/claude/symmetrie.py (branch of PR #1116).

Numbering of the general file: computes y_* in N, checks (7) Psi(X, y_*) = J, builds E and
mu from (S) as functions of z (dual numbers z + eps give D = d/dz), checks (S), identity (9)
with its sign, and the dimension of the space of quadrics q with mu_t q(A_t) = 0 (2.3).
"""
import random
from felder import Dual, solve_dual, rank, nullspace, transpose, dot, rref


def check(F, algo, seed, out, n=5):
    rnd = random.Random(seed)
    D = Dual(F)
    L = D.lift
    m = n
    r = len(algo)
    z = F.random(rnd)
    ze = (z, F.one)                              # z + eps
    p = [D.one, ze]
    v = [D.neg(ze), D.one]
    A = [[D.add(L(al[i][0]), D.mul(L(al[i][1]), ze)) for i in range(n)] for al, _, _ in algo]
    B = [[D.add(D.mul(L(be[0][j]), v[0]), L(be[1][j])) for j in range(m)] for _, be, _ in algo]
    Wm = [[C[a][b] for (_, _, C) in algo] for a in range(n) for b in range(m)]
    real = lambda M: [[x[0] for x in row] for row in M]
    eps = lambda M: [[x[1] for x in row] for row in M]
    # common kernel of F_1..F_4 at the real point: N = {y : Psi(x, y) in J for all x}
    while True:
        x0 = [F.random(rnd) for _ in range(n)]
        if all(not F.is_zero(dot(F, At, x0)) for At in real(A)):
            break
    A0, B0 = real(A), real(B)
    a0 = [dot(F, At, x0) for At in A0]
    J = [[F.mul(a0[t], B0[t][j]) for t in range(r)] for j in range(m)]
    lam = nullspace(F, J)
    # y in N  <=>  lam . (A_t[i] * B_t . y)_t = 0 for all i
    rows = []
    for i in range(n):
        for row in lam:
            rows.append([sum_(F, [F.mul(F.mul(row[t], A0[t][i]), B0[t][j]) for t in range(r)])
                         for j in range(m)])
    Nb = nullspace(F, rows)
    res = {"field": F.name, "n": n, "seed": seed, "dim N (real point)": len(Nb)}
    if len(Nb) != 1:
        out.write(repr(res) + "\n")
        return res
    # rational choice of y_*(z): solve the same linear system over dual numbers with a
    # normalisation y_k = 1 at a coordinate k where the real solution is nonzero
    k = next(j for j in range(m) if not F.is_zero(Nb[0][j]))
    a0d = [sum_(D, [D.mul(A[t][i], L(x0[i])) for i in range(n)]) for t in range(r)]
    Jd = [[D.mul(a0d[t], B[t][j]) for t in range(r)] for j in range(m)]
    # lam over dual numbers: complement of J; take lam_d = nullspace computed from the
    # real part is not valid at eps-order, so instead solve Psi(x_i, y) = Psi(x_0, w_i)
    # for unknowns y (with y_k = 1) and w_i: linear system over dual numbers.
    # unknowns: y_j (j != k), w_{i,j}
    eqs, rhs = [], []
    unk = [("y", j) for j in range(m) if j != k] + [("w", i, j) for i in range(n) for j in range(m)]
    for i in range(n):
        for t in range(r):
            ei = [F.one if q == i else F.zero for q in range(n)]
            # A_t . e_i * B_t . y - a0_t * B_t . w_i = 0
            row = []
            for u in unk:
                if u[0] == "y":
                    row.append(D.mul(A[t][i], B[t][u[1]]))
                else:
                    row.append(D.neg(D.mul(a0d[t], B[t][u[2]])) if u[1] == i else D.zero)
            eqs.append(row)
            rhs.append(D.neg(D.mul(A[t][i], B[t][k])))
    sol = least_solve(D, eqs, rhs)
    ystar = [None] * m
    ystar[k] = D.one
    for u, val in zip(unk, sol):
        if u[0] == "y":
            ystar[u[1]] = val
    # E: columns E e_i defined by a0_t b_t(E e_i) = b_t(y_*) a_t(e_i); E e_i = w_i / ...
    by = [sum_(D, [D.mul(B[t][j], ystar[j]) for j in range(m)]) for t in range(r)]
    mu = [D.mul(by[t], D.inv(a0d[t])) for t in range(r)]
    Ecols = []
    for i in range(n):
        Ecols.append([val for u, val in zip(unk, sol) if u[0] == "w" and u[1] == i])
    # check (S): b_t(E e_i) = mu_t a_t(e_i), to order eps
    okS = all(D.sub(sum_(D, [D.mul(B[t][j], Ecols[i][j]) for j in range(m)]),
                    D.mul(mu[t], A[t][i])) == D.zero for t in range(r) for i in range(n))
    res["(S) incl. d/dz"] = okS
    res["mu_t != 0"] = all(not F.is_zero(x[0]) for x in mu)
    Ereal = transpose([[c[0] for c in col] for col in Ecols])
    res["E invertible"] = rank(F, Ereal) == n
    # (7) of the general file: Psi(X, y_*) = J at the real point
    Pxy = [[F.mul(A0[t][i], by[t][0]) for t in range(r)] for i in range(n)]
    res["(7) Psi(X,y*) = J"] = rank(F, J) == n and rank(F, J + Pxy) == n
    # (9): W(Dmu . a(x) . a(y)) = -[y (Ex)^T + x (Ey)^T] for x = e_i, y = e_j
    Dmu = [x[1] for x in mu]
    ok7 = True
    for i in range(n):
        for j in range(n):
            c = [F.mul(Dmu[t], F.mul(A0[t][i], A0[t][j])) for t in range(r)]
            lhs = [dot(F, row, c) for row in Wm]
            Ei = Ereal_col(Ereal, i)
            Ej = Ereal_col(Ereal, j)
            rhsm = [F.zero] * (n * m)
            for a in range(n):
                for b in range(m):
                    val = F.zero
                    if a == j:
                        val = F.add(val, Ei[b])
                    if a == i:
                        val = F.add(val, Ej[b])
                    rhsm[a * m + b] = F.neg(val)
            ok7 &= lhs == rhsm
    res["(9)"] = ok7
    # quadrics: q -> (mu_t q(A_t))_t, dimension of kernel (section 4.2)
    mons = [(i, j) for i in range(n) for j in range(i, n)]
    cols = [[F.mul(mu[t][0], F.mul(A0[t][i], A0[t][j])) for t in range(r)] for (i, j) in mons]
    rk = rank(F, transpose(cols))
    res["rank of quadric map"] = rk
    res["dim of quadric kernel"] = len(mons) - rk
    out.write(repr(res) + "\n")
    return res


def Ereal_col(E, i):
    return [E[a][i] for a in range(len(E))]


def sum_(F, xs):
    s = F.zero
    for x in xs:
        s = F.add(s, x)
    return s


def least_solve(D, eqs, rhs):
    """Solve an overdetermined consistent system over dual numbers by pivoting on units."""
    A = [row[:] + [b] for row, b in zip(eqs, rhs)]
    nun = len(eqs[0])
    piv_rows = []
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
    # consistency: remaining rows must be zero
    assert all(D.is_zero(x) for row in A[r:] for x in row), "inconsistent"
    return [A[i][nun] for i in range(nun)]
