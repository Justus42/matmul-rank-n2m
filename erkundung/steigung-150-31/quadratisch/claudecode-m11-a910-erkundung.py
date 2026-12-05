# Außerhalb der Stufen, ungeprüft, kein Status.
"""Computational exploration of the rank statement (A9.10), m = 11, (11,14).

Run:  python3 -I -B claudecode-m11-a910-erkundung.py
Standard library only, fixed seeds, exact arithmetic over GF(p), p = 2^31 - 1.

Objects (A9 section 4, C36 (36.1), (36.3)):
  sites w = 0..11; A_i, B_i in F^12 (i = 0,1,2), coordinatewise products;
  V subset F^12, dim 8; L(f_0,f_1,f_2) = (sum A_i f_i, sum B_i f_i), V^3 -> F^24;
  U_H subset F^12, dim 3, A_i U_H, B_i U_H in V; n = A x B (per site);
  inverse columns f_t^p = L^{-1}(e_t,0), f_t^q = L^{-1}(0,e_t);
  D_inv = span{((f_t^p)_i, (f_t^q)_i)}, D(U_H) = D_inv + span{(-B_i u, A_i u)}.

Construction principle.  Put K' = span(A_0,A_1,A_2,B_0,B_1,B_2), k = dim K'.
A_i U_H, B_i U_H in V  <=>  K' U_H in V.  dim K' U_H equals the dimension of
the span of the twelve rank-one tensors kappa^w (x) u^w in F^k (x) F^3, where
kappa^w is the value of a basis of K' at w and u^w the value of a basis of
U_H at w.  So one chooses twelve points (kappa^w, u^w) whose Segre images span
at most 8 dimensions, sets W = K' U_H, V = W + random complement, and
A_i, B_i = Gamma * kappa (Gamma a random 6 x k matrix of rank k).
"""
import random
import sys
from collections import Counter

P = 2147483647


# ---------------------------------------------------------------- linear algebra
def inv(a):
    return pow(a, P - 2, P)


def rref(M):
    M = [r[:] for r in M]
    piv = []
    r = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        k = next((i for i in range(r, len(M)) if M[i][c]), None)
        if k is None:
            continue
        M[r], M[k] = M[k], M[r]
        iv = inv(M[r][c])
        M[r] = [x * iv % P for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(x - f * y) % P for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    return M[:r], piv


def rank(rows):
    return len(rref(rows)[0]) if rows else 0


def kernel(M, ncols):
    """Basis of {x : M x = 0}."""
    R, piv = rref(M) if M else ([], [])
    basis = []
    for f in (c for c in range(ncols) if c not in piv):
        x = [0] * ncols
        x[f] = 1
        for row, pc in zip(R, piv):
            x[pc] = (-row[f]) % P
        basis.append(x)
    return basis


def mat_inv(M):
    n = len(M)
    A = [M[i][:] + [int(i == j) for j in range(n)] for i in range(n)]
    R, piv = rref(A)
    if len(R) < n or piv[n - 1] != n - 1:
        return None
    return [row[n:] for row in R]


def det(M):
    M = [r[:] for r in M]
    n = len(M)
    d = 1
    for c in range(n):
        k = next((i for i in range(c, n) if M[i][c]), None)
        if k is None:
            return 0
        if k != c:
            M[c], M[k] = M[k], M[c]
            d = -d
        d = d * M[c][c] % P
        iv = inv(M[c][c])
        for i in range(c + 1, n):
            if M[i][c]:
                f = M[i][c] * iv % P
                M[i] = [(x - f * y) % P for x, y in zip(M[i], M[c])]
    return d % P


def coords(Vb, x):
    """Coordinates of x in the basis Vb (list of vectors), or None."""
    M = [[Vb[j][w] for j in range(len(Vb))] + [x[w]] for w in range(len(x))]
    R, piv = rref(M)
    if len(Vb) in piv:
        return None
    c = [0] * len(Vb)
    for row, pc in zip(R, piv):
        c[pc] = row[-1]
    return c


def cross(a, b):
    return [(a[1] * b[2] - a[2] * b[1]) % P, (a[2] * b[0] - a[0] * b[2]) % P,
            (a[0] * b[1] - a[1] * b[0]) % P]


# ---------------------------------------------------------------- polynomials
def pnorm(a):
    a = [x % P for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def pmod(a, m):
    a = pnorm(a)
    m = pnorm(m)
    il = inv(m[-1])
    while len(a) >= len(m):
        f = a[-1] * il % P
        s = len(a) - len(m)
        for j, y in enumerate(m):
            a[s + j] = (a[s + j] - f * y) % P
        a = pnorm(a)
    return a


def pmulmod(a, b, m):
    r = [0] * (len(a) + len(b) - 1) if a and b else []
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % P
    return pmod(r, m)


def ppowmod(base, e, m):
    r = [1]
    b = pmod(base, m)
    while e:
        if e & 1:
            r = pmulmod(r, b, m)
        b = pmulmod(b, b, m)
        e >>= 1
    return r


def pgcd(a, b):
    a, b = pnorm(a), pnorm(b)
    while b:
        a, b = b, pmod(a, b)
    return a


def find_root(f, rng):
    """A root of f in GF(p), or None (Cantor-Zassenhaus on gcd(f, x^p - x))."""
    f = pnorm(f)
    if len(f) < 2:
        return None
    xp = ppowmod([0, 1], P, f)
    g = pgcd(f, pnorm([(xp[i] if i < len(xp) else 0) - (1 if i == 1 else 0)
                       for i in range(max(len(xp), 2))]))
    if len(g) < 2:
        return None
    while len(g) > 2:
        a = rng.randrange(P)
        h = ppowmod([a, 1], (P - 1) // 2, g)
        h = pnorm([(h[i] if i < len(h) else 0) - (1 if i == 0 else 0)
                   for i in range(max(len(h), 1))])
        h = pgcd(g, h)
        if 1 < len(h) < len(g):
            g = h
    return (-g[0]) * inv(g[1]) % P


# ---------------------------------------------------------------- point families
def gen_k2(rng):
    """k = 2: kappa, u arbitrary; dim K'U_H <= 6 automatically."""
    return ([[rng.randrange(P) for _ in range(2)] for _ in range(12)],
            [[rng.randrange(P) for _ in range(3)] for _ in range(12)])


def gen_k3_one(rng):
    """k = 3, one bilinear relation kappa^T M u = 0 at every site."""
    M = [[rng.randrange(P) for _ in range(3)] for _ in range(3)]
    kap, u = [], []
    for _ in range(12):
        x = [rng.randrange(P) for _ in range(3)]
        a = [sum(x[j] * M[j][l] for j in range(3)) % P for l in range(3)]
        kap.append(x)
        u.append(cross(a, [rng.randrange(P) for _ in range(3)]))
    return kap, u


def gen_k3_two(rng):
    """k = 3, two bilinear relations; u^w = (M1^T kappa) x (M2^T kappa)."""
    M1 = [[rng.randrange(P) for _ in range(3)] for _ in range(3)]
    M2 = [[rng.randrange(P) for _ in range(3)] for _ in range(3)]
    kap, u = [], []
    for _ in range(12):
        x = [rng.randrange(P) for _ in range(3)]
        a = [sum(x[j] * M1[j][l] for j in range(3)) % P for l in range(3)]
        b = [sum(x[j] * M2[j][l] for j in range(3)) % P for l in range(3)]
        kap.append(x)
        u.append(cross(a, b))
    return kap, u


def gen_k4(rng):
    """k = 4, four bilinear relations kappa^T M_j u = 0 (j = 1..4).
    For u on a random line, det[M_1 u .. M_4 u] is a quartic; a GF(p)-root
    gives u, and kappa spans the left kernel of [M_1 u .. M_4 u]."""
    Ms = [[[rng.randrange(P) for _ in range(3)] for _ in range(4)] for _ in range(4)]

    def N(uu):
        cols = [[sum(Mj[r][l] * uu[l] for l in range(3)) % P for r in range(4)] for Mj in Ms]
        return [[cols[j][r] for j in range(4)] for r in range(4)]

    kap, u = [], []
    guard = 0
    while len(kap) < 12:
        guard += 1
        if guard > 400:
            return None
        u0 = [rng.randrange(P) for _ in range(3)]
        u1 = [rng.randrange(P) for _ in range(3)]
        vals = [det(N([(u0[l] + s * u1[l]) % P for l in range(3)])) for s in range(5)]
        Vi = mat_inv([[pow(s, j, P) for j in range(5)] for s in range(5)])
        coef = [sum(Vi[j][s] * vals[s] for s in range(5)) % P for j in range(5)]
        s0 = find_root(coef, rng)
        if s0 is None:
            continue
        uu = [(u0[l] + s0 * u1[l]) % P for l in range(3)]
        Nm = N(uu)
        ker = kernel([[Nm[r][c] for r in range(4)] for c in range(4)], 4)  # N^T x = 0
        if len(ker) != 1:
            continue
        kap.append(ker[0])
        u.append(uu)
    return kap, u


def gen_curve(rng, d, e, k):
    """Rational curve model with random site weights: kappa^w = mu_w * (values of a
    random k-dim subspace of polynomials of degree <= d at t_w), u^w = lambda_w *
    (values of a random 3-dim subspace of degree <= e).  K'U_H lies in the weighted
    polynomials of degree <= d + e, of dimension d + e + 1 <= 8."""
    ts = rng.sample(range(1, P), 12)
    Ck = [[rng.randrange(P) for _ in range(d + 1)] for _ in range(k)]
    Cu = [[rng.randrange(P) for _ in range(e + 1)] for _ in range(3)]
    kap, u = [], []
    for t in ts:
        mu, la = rng.randrange(1, P), rng.randrange(1, P)
        pk = [pow(t, j, P) for j in range(d + 1)]
        pu = [pow(t, j, P) for j in range(e + 1)]
        kap.append([mu * sum(c * x for c, x in zip(row, pk)) % P for row in Ck])
        u.append([la * sum(c * x for c, x in zip(row, pu)) % P for row in Cu])
    return kap, u


def gen_groups(rng, k, groups):
    """Sites in groups with a common direction kappa_g (up to site weights) and
    u^w in a fixed r_g-dimensional subspace; dim K'U_H <= sum r_g."""
    kap, u = [], []
    for size, r in groups:
        kg = [rng.randrange(P) for _ in range(k)]
        S = [[rng.randrange(P) for _ in range(3)] for _ in range(r)]
        for _ in range(size):
            mu = rng.randrange(1, P)
            c = [rng.randrange(P) for _ in range(r)]
            kap.append([mu * x % P for x in kg])
            u.append([sum(c[a] * S[a][l] for a in range(r)) % P for l in range(3)])
    return kap, u


def build(kap, u, rng):
    """From points (kappa^w, u^w): A, B, U_H basis, V basis, dim W."""
    k = len(kap[0])
    while True:
        G = [[rng.randrange(P) for _ in range(k)] for _ in range(6)]
        if rank(G) == k:
            break
    AB = [[sum(G[r][j] * kap[w][j] for j in range(k)) % P for w in range(12)] for r in range(6)]
    A, B = AB[:3], AB[3:]
    U = [[u[w][l] for w in range(12)] for l in range(3)]
    W = [[kap[w][j] * u[w][l] % P for w in range(12)] for j in range(k) for l in range(3)]
    Wb, _ = rref(W)
    if len(Wb) > 8:
        return None
    Vb = [r[:] for r in Wb]
    while rank(Vb) < 8:
        Vb.append([rng.randrange(P) for _ in range(12)])
    Vb, _ = rref(Vb)
    return A, B, U, Vb, len(Wb)


# ---------------------------------------------------------------- checks and measurement
def normals(A, B):
    return [[(A[1][w] * B[2][w] - A[2][w] * B[1][w]) % P for w in range(12)],
            [(A[2][w] * B[0][w] - A[0][w] * B[2][w]) % P for w in range(12)],
            [(A[0][w] * B[1][w] - A[1][w] * B[0][w]) % P for w in range(12)]]


def pair_matrix(A, B, Vb):
    L = [[0] * 24 for _ in range(24)]
    for i in range(3):
        for c in range(8):
            for w in range(12):
                L[w][8 * i + c] = A[i][w] * Vb[c][w] % P
                L[12 + w][8 * i + c] = B[i][w] * Vb[c][w] % P
    return L


def u_max(A, B, Vb, skip=None):
    """Basis of {x in F^12 : A_j x, B_j x in V for all j != skip}."""
    C = kernel(Vb, 12)
    mults = [A[j] for j in range(3) if j != skip] + [B[j] for j in range(3) if j != skip]
    rows = [[c[w] * m[w] % P for w in range(12)] for m in mults for c in C]
    return kernel(rows, 12)


def check(A, B, U, Vb):
    """The hypotheses of (A9.10), each tested explicitly.  Returns (ok, reason, Linv)."""
    n = normals(A, B)
    if any(all(n[i][w] == 0 for i in range(3)) for w in range(12)):
        return False, 'Paar abhaengig', None
    if rank(Vb) != 8:
        return False, 'dim V != 8', None
    if rank(U) != 3:
        return False, 'dim U_H != 3', None
    for l in range(3):
        for m in A + B:
            if coords(Vb, [m[w] * U[l][w] % P for w in range(12)]) is None:
                return False, 'A_i U_H, B_i U_H nicht in V', None
    if rank([[n[i][w] * U[l][w] % P for w in range(12)] for i in range(3) for l in range(3)]) != 9:
        return False, 'n_i u_l abhaengig', None
    Li = mat_inv(pair_matrix(A, B, Vb))
    if Li is None:
        return False, 'L nicht bijektiv', None
    return True, 'zulaessig', Li


def theta(Li, i, w):
    """(P_i w, Q_i w) in V-coordinates (16 entries)."""
    return ([sum(Li[8 * i + c][t] * w[t] for t in range(12)) % P for c in range(8)] +
            [sum(Li[8 * i + c][12 + t] * w[t] for t in range(12)) % P for c in range(8)])


def measure(A, B, U, Vb, Li):
    inv_pairs = [[Li[8 * i + c][t] for c in range(8)] + [Li[8 * i + c][12 + t] for c in range(8)]
                 for t in range(12) for i in range(3)]
    H = []
    for l in range(3):
        for i in range(3):
            a = coords(Vb, [(-B[i][w] * U[l][w]) % P for w in range(12)])
            b = coords(Vb, [A[i][w] * U[l][w] % P for w in range(12)])
            H.append(a + b)
    d_inv = rank(inv_pairs)
    d_all = rank(inv_pairs + H)
    blocks = tuple(rank([inv_pairs[3 * t + i] for t in range(12)]) for i in range(3))
    # Koszul identity behind (36.4): Theta_{i+2}(n_i u) = (-B_{i+1} u, A_{i+1} u),
    # Theta_{i+1}(n_i u) = (B_{i+2} u, -A_{i+2} u), Theta_i(n_i u) = 0 (indices mod 3).
    n = normals(A, B)
    kos = True
    for l in range(3):
        for i in range(3):
            nu = [n[i][w] * U[l][w] % P for w in range(12)]
            j, h = (i + 1) % 3, (i + 2) % 3
            if theta(Li, i, nu) != [0] * 16:
                kos = False
            if theta(Li, h, nu) != H[3 * l + j]:
                kos = False
            if theta(Li, j, nu) != [(-x) % P for x in H[3 * l + h]]:
                kos = False
    Um = u_max(A, B, Vb)
    nUm = rank([[n[i][w] * x[w] % P for w in range(12)] for i in range(3) for x in Um])
    # ker Theta_i = n_i U^(i) when n_i has no zero coordinate (section 1.2 of the report)
    ui = tuple(len(u_max(A, B, Vb, skip=i)) for i in range(3))
    nz = all(n[i][w] for i in range(3) for w in range(12))
    kerok = nz and all(blocks[i] == 12 - ui[i] for i in range(3))
    return dict(d_inv=d_inv, d_all=d_all, eq364=(d_inv == d_all), blocks=blocks,
                umax=len(Um), nUm_full=(nUm == 3 * len(Um)), kos=kos, ui=ui, kerok=kerok)


# ---------------------------------------------------------------- driver
FAMILIES = [
    ('G2   k=2 allgemein', lambda r: gen_k2(r)),
    ('G3a  k=3, eine Relation', lambda r: gen_k3_one(r)),
    ('G3b  k=3, zwei Relationen', lambda r: gen_k3_two(r)),
    ('G4   k=4, vier Relationen', lambda r: gen_k4(r)),
    ('R526 Kurve d=5 e=2 k=6', lambda r: gen_curve(r, 5, 2, 6)),
    ('R525 Kurve d=5 e=2 k=5', lambda r: gen_curve(r, 5, 2, 5)),
    ('R435 Kurve d=4 e=3 k=5', lambda r: gen_curve(r, 4, 3, 5)),
    ('R425 Kurve d=4 e=2 k=5', lambda r: gen_curve(r, 4, 2, 5)),
    ('R434 Kurve d=4 e=3 k=4', lambda r: gen_curve(r, 4, 3, 4)),
    ('R324 Kurve d=3 e=2 k=4', lambda r: gen_curve(r, 3, 2, 4)),
    ('R344 Kurve d=3 e=4 k=4', lambda r: gen_curve(r, 3, 4, 4)),
    ('R253 Kurve d=2 e=5 k=3', lambda r: gen_curve(r, 2, 5, 3)),
    ('R162 Kurve d=1 e=6 k=2', lambda r: gen_curve(r, 1, 6, 2)),
    ('S6a  k=6, Gruppen 4+4+4, Raenge 3+3+2', lambda r: gen_groups(r, 6, [(4, 3), (4, 3), (4, 2)])),
    ('S6b  k=6, Gruppen 4+4, Raenge 2+2, vier Einzelstellen',
     lambda r: gen_groups(r, 6, [(4, 2), (4, 2)] + [(1, 1)] * 4)),
]
TARGET = 60      # admissible instances per family
MAXTRY = 90      # attempts per family


def main():
    print('p =', P)
    # Generic data do not satisfy the multiplier condition at all.
    rng = random.Random(20261205)
    gen0 = Counter()
    for _ in range(30):
        U = [[rng.randrange(P) for _ in range(12)] for _ in range(3)]
        Vb = [[rng.randrange(P) for _ in range(12)] for _ in range(8)]
        C = kernel(Vb, 12)
        rows = [[c[w] * U[l][w] % P for w in range(12)] for c in C for l in range(3)]
        gen0[12 - rank(rows)] += 1
    print('zufaellige (U_H, V): dim{a : a U_H in V} ->', dict(gen0))

    total = Counter()
    small = []
    for fi, (name, gen) in enumerate(FAMILIES):
        rng = random.Random(1000 + fi)
        reasons = Counter()
        dist = Counter()
        flags = Counter()
        acc = 0
        for _ in range(MAXTRY):
            if acc >= TARGET:
                break
            pts = gen(rng)
            if pts is None:
                reasons['keine Punkte'] += 1
                continue
            b = build(pts[0], pts[1], rng)
            if b is None:
                reasons['dim K\'U_H > 8'] += 1
                continue
            A, B, U, Vb, dw = b
            ok, why, Li = check(A, B, U, Vb)
            reasons[why] += 1
            if not ok:
                continue
            acc += 1
            m = measure(A, B, U, Vb, Li)
            dist[(dw, m['umax'], m['ui'], m['blocks'], m['d_inv'], m['d_all'])] += 1
            flags['rk Theta_i = 12 - dim U^(i)' if m['kerok'] else 'Kernformel nicht geprueft'] += 1
            flags['(36.4)' if m['eq364'] else 'nicht (36.4)'] += 1
            flags['Koszul ok' if m['kos'] else 'Koszul FEHLER'] += 1
            flags['n*U_max voll' if m['nUm_full'] else 'n*U_max FEHLER'] += 1
            total[m['d_all']] += 1
            if m['d_all'] <= 11:
                small.append((name, A, B, U, Vb))
        print()
        print(name)
        print('  Versuche:', dict(reasons))
        for key in sorted(dist):
            dw, um, ui, bl, di, da = key
            print('  dim W=%d dim U_max=%d dim U^(i)=%s rk Theta_i=%s dim D_inv=%d dim D=%d : %d'
                  % (dw, um, ui, bl, di, da, dist[key]))
        print('  Kontrollen:', dict(flags))
    print()
    print('Verteilung dim D(U_H) ueber alle zulaessigen Instanzen:', dict(sorted(total.items())))
    print('Instanzen mit dim D(U_H) <= 11:', len(small))
    if small:
        print('FALL dim <= 11 AUFGETRETEN; Segre-Test nicht implementiert')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
