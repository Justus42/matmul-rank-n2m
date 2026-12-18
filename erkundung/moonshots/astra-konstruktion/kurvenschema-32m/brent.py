"""Exact check of a curve scheme and explicit bilinear algorithm for <n,p,m> by Fable's term count.

A scheme is given exactly (Fractions):
  W[i][c] : operator dict {(a,b): coeff}   (t^a d^b, normal order)
  X[c][j][k] : list of coefficients of x^c_jk(t)
  V[c][k] : operator dict
check_scheme: verifies sum_c W_ic o x^c_jk o V_ck' = delta_ij delta_kk' in the Weyl algebra.
algorithm(m): for F = K[t]_{<m}, builds terms (alpha_r, beta_r, gamma_r) with
  alpha_r(A) = x^c_A(p_r), beta_r(f) = (V f)_c (p_r), gamma_r = W applied to Lagrange basis,
  and checks the full Brent identity  sum_r alpha_r (x) beta_r (x) gamma_r = <n,p,m>.
"""
from fractions import Fraction as Fr
import itertools
from weyl import compose, add, apply


def check_scheme(W, X, V, n, p, N):
    bad = []
    for i, j, k, q in itertools.product(range(n), range(n), range(p), range(p)):
        tot = {}
        for c in range(N):
            x = {(e, 0): co for e, co in enumerate(X[c][j][k]) if co != 0}
            tot = add(tot, compose(compose(W[i][c], x), V[c][q]))
        want = {(0, 0): 1} if (i == j and k == q) else {}
        if tot != want:
            bad.append((i, j, k, q, tot))
    return bad


def deg_shift(P):
    return max([a - b for (a, b) in P] + [0])


def lagrange_basis(pts):
    """Coefficient lists of Lagrange polynomials for points pts."""
    L = []
    for r, pr in enumerate(pts):
        poly = [Fr(1)]
        den = Fr(1)
        for s, ps in enumerate(pts):
            if s == r:
                continue
            poly = [Fr(0)] + poly  # multiply by t
            for u in range(len(poly) - 1):
                poly[u] -= ps * poly[u + 1]
            den *= (pr - ps)
        L.append([co / den for co in poly])
    return L


def peval(f, x):
    return sum(co * x ** e for e, co in enumerate(f))


def algorithm(W, X, V, n, p, N, m):
    """Return list of terms (alpha, beta, gamma):
    alpha: dict (j,k)->coeff  (linear form in A)
    beta : dict (k,e)->coeff  (linear form in B, B[k][e] = coeff of t^e in f_k)
    gamma: dict (i,e)->coeff  (output position: coeff of t^e in (A f)_i)
    """
    terms = []
    for c in range(N):
        cV = max(deg_shift(V[c][k]) for k in range(p))
        g = max(len(X[c][j][k]) - 1 for j in range(n) for k in range(p))
        npts = m + cV + g
        pts = [Fr(r) for r in range(npts)]
        Lb = lagrange_basis(pts)
        for r, pr in enumerate(pts):
            alpha = {(j, k): peval(X[c][j][k], pr) for j in range(n) for k in range(p)}
            beta = {}
            for k in range(p):
                for e in range(m):
                    mono = [0] * e + [1]
                    val = peval(apply(V[c][k], mono), pr)
                    if val != 0:
                        beta[(k, e)] = val
            gamma = {}
            for i in range(n):
                out = apply(W[i][c], Lb[r])
                for e, co in enumerate(out):
                    if co != 0:
                        gamma[(i, e)] = co
            alpha = {key: v for key, v in alpha.items() if v != 0}
            if alpha and beta and gamma:
                terms.append((alpha, beta, gamma))
    return terms


def brent_check(terms, n, p, m):
    """Check sum_r alpha_r(jk) beta_r(k'e) gamma_r(i e') = [i=j][k=k'][e=e'] for all indices,
    and that gamma has no support at degree >= m."""
    T = {}
    for al, be, ga in terms:
        for ka, va in al.items():
            for kb, vb in be.items():
                for kg, vg in ga.items():
                    key = (ka, kb, kg)
                    T[key] = T.get(key, 0) + va * vb * vg
    T = {key: v for key, v in T.items() if v != 0}
    want = {((j, k), (k, e), (j, e)): 1 for j in range(n) for k in range(p) for e in range(m)}
    return T == want


def from_json(d):
    def op(o):
        return {(a, b): Fr(c) for a, b, c in o}
    W = [[op(o) for o in row] for row in d['W']]
    V = [[op(o) for o in row] for row in d['V']]
    X = [[[[Fr(c) for c in poly] for poly in row] for row in blade] for blade in d['X']]
    return W, X, V


if __name__ == '__main__':
    # Control 1: school method, n=3, p=2, N=6, constant leaves E_jk, order 0.
    n, p = 3, 2
    blades = [(j, k) for j in range(n) for k in range(p)]
    N = len(blades)
    W = [[{(0, 0): 1} if blades[c][0] == i else {} for c in range(N)] for i in range(n)]
    V = [[{(0, 0): 1} if blades[c][1] == k else {} for k in range(p)] for c in range(N)]
    X = [[[[1] if (j, k) == blades[c] else [0] for k in range(p)] for j in range(n)] for c in range(N)]
    print('school scheme exact:', check_scheme(W, X, V, n, p, N) == [])
    for m in (1, 2, 3):
        terms = algorithm(W, X, V, n, p, N, m)
        print(f'  m={m}: terms={len(terms)} (6m={6*m}) brent={brent_check(terms, n, p, m)}')
    # Control 2: product rule, n=p=1, N=2, x=t: d o t o 1 - 1 o t o d = 1.
    W = [[{(0, 1): 1}, {(0, 0): -1}]]
    V = [[{(0, 0): 1}], [{(0, 1): 1}]]
    X = [[[[0, 1]]], [[[0, 1]]]]
    print('product rule scheme exact:', check_scheme(W, X, V, 1, 1, 2) == [])
    for m in (1, 2, 3, 4):
        terms = algorithm(W, X, V, 1, 1, 2, m)
        print(f'  m={m}: terms={len(terms)} (2m+2={2*m+2}) brent={brent_check(terms, 1, 1, m)}')
