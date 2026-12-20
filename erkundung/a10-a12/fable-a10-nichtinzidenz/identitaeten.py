#!/usr/bin/env python3
"""Exact checks (rational arithmetic) of the small algebraic identities used in
fable-a10-nichtinzidenz.md, sections 4 and 5.  Random integer data, fixed seed.

(I1) Collinear K: sum_P lam_P P(x)P / n(P) is a multiple of Q(x)Q, Q = L_D cap L_n,
     for every relation lam of the points (any number of collinear points).
(I2) Collinear K: for g, g1 vanishing at Q in L_D the ratio g(P)/g1(P) is constant on L_D.
(I3) Four points, no three collinear: q_n = sum_P r_P P(x)P / n(P) lies in Sym^2(ker n),
     has rank two there, and pairs to zero with every conic through the four points.
(I4) Lagrange form: lam(x)(x)lam(x) = sum_j c_j rho_k rho_l Q_j(x)Q_j for three points on a line.
"""
from fractions import Fraction as Fr
import random

rng = random.Random(20261220)

def rnd(n):
    return [Fr(rng.randint(-9, 9)) for _ in range(n)]

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

def outer(a, b):
    return [[x * y for y in b] for x in a]

def madd(A, B, c=1):
    return [[x + c * y for x, y in zip(r, s)] for r, s in zip(A, B)]

def rank(M):
    M = [list(r) for r in M]
    r = 0
    for j in range(len(M[0])):
        i = next((i for i in range(r, len(M)) if M[i][j] != 0), None)
        if i is None:
            continue
        M[i], M[r] = M[r], M[i]
        M[r] = [x / M[r][j] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][j] != 0:
                c = M[i][j]
                M[i] = [x - c * y for x, y in zip(M[i], M[r])]
        r += 1
        if r == len(M):
            break
    return r

def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]

def kernel_vec(rows, n):
    # one nonzero solution x of rows*x = 0 (assumes a one-dimensional kernel)
    M = [list(r) for r in rows]
    piv = []
    r = 0
    for j in range(n):
        i = next((i for i in range(r, len(M)) if M[i][j] != 0), None)
        if i is None:
            continue
        M[i], M[r] = M[r], M[i]
        M[r] = [x / M[r][j] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][j] != 0:
                c = M[i][j]
                M[i] = [x - c * y for x, y in zip(M[i], M[r])]
        piv.append(j)
        r += 1
    free = [j for j in range(n) if j not in piv]
    assert len(free) == 1, free
    x = [Fr(0)] * n
    x[free[0]] = Fr(1)
    for i, j in enumerate(piv):
        x[j] = -M[i][free[0]]
    return x

checks = 0
for trial in range(200):
    # (I1), (I2): k collinear points U + t_i V
    U, V = rnd(3), rnd(3)
    if not any(cross(U, V)):
        continue
    k = rng.randint(3, 6)
    ts = rng.sample(range(-20, 21), k)
    pts = [[u + t * v for u, v in zip(U, V)] for t in ts]
    n = rnd(3)
    if any(dot(n, P) == 0 for P in pts):
        continue
    nD = cross(U, V)
    Q = cross(n, nD)                      # intersection point of the two lines
    if not any(Q):
        continue
    # relations among the points: in coordinates (1, t) on the line; kernel of the 2 x k matrix
    # take a random relation: choose k-2 free coefficients, solve the rest
    lam = [Fr(rng.randint(-5, 5)) for _ in range(k - 2)]
    # solve lam_a*(1,t_a) + lam_b*(1,t_b) = -(sum of the others)
    s0 = -sum(lam)
    s1 = -sum(l * t for l, t in zip(lam, ts))
    ta, tb = ts[k - 2], ts[k - 1]
    lb = (s1 - ta * s0) / (tb - ta)
    la = s0 - lb
    lam += [la, lb]
    assert all(sum(l * P[i] for l, P in zip(lam, pts)) == 0 for i in range(3))
    S = [[Fr(0)] * 3 for _ in range(3)]
    for l, P in zip(lam, pts):
        S = madd(S, outer(P, P), l / dot(n, P))
    QQ = outer(Q, Q)
    assert rank([sum(S, []), sum(QQ, [])]) <= 1, "I1 fails"
    g = cross(Q, rnd(3)); g1 = cross(Q, rnd(3))
    if all(dot(g1, P) != 0 for P in pts):
        ratios = {dot(g, P) / dot(g1, P) for P in pts}
        assert len(ratios) == 1, "I2 fails"
    checks += 1

for trial in range(200):
    # (I3): four points in general position
    pts = [rnd(3) for _ in range(4)]
    if any(dot(cross(pts[i], pts[j]), pts[l]) == 0
           for i in range(4) for j in range(i + 1, 4) for l in range(j + 1, 4)):
        continue
    r = kernel_vec([[P[i] for P in pts] for i in range(3)], 4)
    n = rnd(3)
    if any(dot(n, P) == 0 for P in pts):
        continue
    q = [[Fr(0)] * 3 for _ in range(3)]
    for c, P in zip(r, pts):
        q = madd(q, outer(P, P), c / dot(n, P))
    assert all(dot(n, row) == 0 for row in q), "I3: not in Sym^2(ker n)"
    assert rank(q) == 2, "I3: rank"
    # conics through the four points: symmetric C with P^T C P = 0
    mons = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
    rows = [[P[i] * P[j] * (1 if i == j else 2) for i, j in mons] for P in pts]
    # two independent conics: add a random linear condition each time
    for _ in range(2):
        c = kernel_vec(rows + [rnd(6)], 6)
        pairing = sum(c[m_] * q[i][j] * (1 if i == j else 2) for m_, (i, j) in enumerate(mons))
        assert pairing == 0, "I3: apolarity"
    checks += 1

for trial in range(200):
    # (I4): lam(s,t) = s a + t b, three parameters x_j = (s_j, t_j), Q_j = lam(x_j)
    a, b = rnd(3), rnd(3)
    xs = [(Fr(rng.randint(-6, 6)), Fr(rng.randint(-6, 6))) for _ in range(3)]
    wedge = lambda x, y: x[0] * y[1] - x[1] * y[0]
    if any(wedge(xs[i], xs[j]) == 0 for i in range(3) for j in range(i + 1, 3)):
        continue
    Qs = [[x[0] * u + x[1] * v for u, v in zip(a, b)] for x in xs]
    # rho_y(x) = wedge(x, y); Lagrange coefficient c_j = 1/(rho_k(x_j) rho_l(x_j))
    for _ in range(3):
        x = (Fr(rng.randint(-7, 7)), Fr(rng.randint(-7, 7)))
        lamx = [x[0] * u + x[1] * v for u, v in zip(a, b)]
        lhs = outer(lamx, lamx)
        rhs = [[Fr(0)] * 3 for _ in range(3)]
        for j in range(3):
            kk, ll = [i for i in range(3) if i != j]
            cj = 1 / (wedge(xs[j], xs[kk]) * wedge(xs[j], xs[ll]))
            rhs = madd(rhs, outer(Qs[j], Qs[j]), cj * wedge(x, xs[kk]) * wedge(x, xs[ll]))
        assert lhs == rhs, "I4 fails"
    checks += 1

print("identities I1-I4: all assertions passed in", checks, "random instances")
