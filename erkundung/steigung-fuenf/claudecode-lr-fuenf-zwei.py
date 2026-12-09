"""The first open package type LR(5,2) of the localisation (LR), as a finite system.

Outside the stages, unchecked, no status.

Call from the repository root:
    python3 -I -B erkundung/steigung-fuenf/claudecode-lr-fuenf-zwei.py               # GF(2), GF(3), GF(4), GF(5)
    python3 -I -B erkundung/steigung-fuenf/claudecode-lr-fuenf-zwei.py --qs 2,3,4    # without GF(5) (about 11 min less)

Task: erkundung/steigung-fuenf/auftrag-claudecode-lr-fuenf-zwei.md.
Report: erkundung/steigung-fuenf/claudecode-lr-fuenf-zwei.md (reduction in its section 1).

Reduced system (report section 1).  After term rescaling (lambda_s = mu_s = 1) and
restriction of x to the two-dimensional span forced by h_2 = 2, an instance of the
concentrated type is given by

    x_s in K^2, y_s in K^2 (row), a_s in K^2, s = 1..5, alpha_s = x_s y_s,
    (R)  sum_s x_s (x) y_s (x) a_s = 0,
    (S)  dim span alpha_s = 3, the a_s are the coordinates of a basis of the
         relation space, a_s != 0, at least three projective points [a_s],
    (H)  rank [x_s] = rank [y_s] = 2, rank [x_s (x) a_s] = rank [y_s (x) a_s] = 3,
    (C1) ker [x_s] and ker [x_s (x) a_s] (as maps K^5 -> ...) meet only in 0.

(C1) together with (R), (S), (H) is equivalent to the solvability of the package
Gram equations  y_s (M + Phi(a_t, a_s)) x_t = delta_st  in M (2x2) and a bilinear
Phi(a, a') = F(a) G(a')  (2x2-valued); the script checks this equivalence on every
candidate.  Target: E_1 has a pure factorisation with three terms  <=>  the tensor

    T = sum_s x_s (x) y_s (x) a_s (x) a_s  in K^2 (x) K^2 (x) K^2 (x) K^2

has tensor rank 3 (its flattening (x,a)|(y,a) has rank 3).  Test 1 ("triangle"):
three independent pure points p_j of the column space U whose dual functionals
pi_j give pure rows pi_j F.  Test 2 (brute force, q <= 4): T - r has rank <= 2
for some rank-one r.

Enumeration: up to GL_2 x GL_2 the span H of the alpha_s is the symmetric matrices
("sym") or {alpha_11 = 0} ("deg").  All multisets of five rank-one matrices in H
(actual matrices, not projective points) are enumerated.  The basis of the relation
space acts by GL_2 on a, which preserves all conditions and the rank of T.

Also: the Lagrange example of chatgpt-lr-ueberlappend.md section 4.2 over Q and over
GF(p), and step 4 (Delta_B = 0) on the schemes of claudecode-hk-inzidenzen.py.

Only the standard library is used; all arithmetic is exact.
"""
import importlib.util
import io
import contextlib
import sys
import time
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

# ---------------------------------------------------------------------------
# finite fields GF(q), q in {2,3,4,5,7}; elements 0..q-1
# ---------------------------------------------------------------------------


class Field:
    def __init__(self, q):
        self.q = q
        if q in (2, 3, 5, 7, 11, 13):
            self.p = q
            self.add = [[(a + b) % q for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        elif q == 4:
            # 0, 1, w = 2, w^2 = w + 1 = 3; addition = xor
            self.p = 2
            self.add = [[a ^ b for b in range(4)] for a in range(4)]
            exp = [1, 2, 3]
            log = {1: 0, 2: 1, 3: 2}
            self.mul = [[0 if a == 0 or b == 0 else exp[(log[a] + log[b]) % 3] for b in range(4)]
                        for a in range(4)]
        else:
            raise ValueError(q)
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
        self.inv = [None] + [next(b for b in range(q) if self.mul[a][b] == 1) for a in range(1, q)]
        self.units = list(range(1, q))
        self.sub = [[self.add[a][self.neg[b]] for b in range(q)] for a in range(q)]

    def proj_points(self):
        """Representatives of P^1(K): (1, t) and (0, 1)."""
        return [(1, t) for t in range(self.q)] + [(0, 1)]

    def dot(self, u, v):
        s = 0
        A, M = self.add, self.mul
        for a, b in zip(u, v):
            if a and b:
                s = A[s][M[a][b]]
        return s

    def rref(self, rows, n):
        A, M, inv, neg = self.add, self.mul, self.inv, self.neg
        R = [list(r) for r in rows]
        piv = []
        r = 0
        for c in range(n):
            p = next((i for i in range(r, len(R)) if R[i][c]), None)
            if p is None:
                continue
            R[r], R[p] = R[p], R[r]
            iv = inv[R[r][c]]
            R[r] = [M[iv][x] for x in R[r]]
            for i in range(len(R)):
                if i != r and R[i][c]:
                    f = neg[R[i][c]]
                    R[i] = [A[x][M[f][y]] for x, y in zip(R[i], R[r])]
            piv.append(c)
            r += 1
        return R[:r], piv

    def rank(self, rows, n):
        if not rows:
            return 0
        return len(self.rref(rows, n)[1])

    def null(self, rows, n):
        """Basis of {v : r . v = 0 for all rows r}."""
        if not rows:
            return [[int(i == j) for j in range(n)] for i in range(n)]
        R, piv = self.rref(rows, n)
        out = []
        for f in range(n):
            if f in piv:
                continue
            v = [0] * n
            v[f] = 1
            for i, pc in enumerate(piv):
                v[pc] = self.neg[R[i][f]]
            out.append(v)
        return out

    def solvable(self, rows, rhs, n):
        """Is rows . v = rhs solvable?"""
        aug = [list(r) + [b] for r, b in zip(rows, rhs)]
        return self.rank(rows, n) == self.rank(aug, n + 1)

    def kron(self, u, v):
        M = self.mul
        return tuple(M[a][b] for a in u for b in v)

    def proj_key(self, v):
        """Normalised representative of the projective point of v != 0."""
        i = next(k for k, a in enumerate(v) if a)
        iv = self.inv[v[i]]
        return tuple(self.mul[iv][a] for a in v)


# ---------------------------------------------------------------------------
# one candidate
# ---------------------------------------------------------------------------


def factor_rank_one(K, al):
    """alpha (4-tuple, row-major 2x2) = x y^T; returns (x, y)."""
    a = [[al[0], al[1]], [al[2], al[3]]]
    j = next(c for c in range(2) if a[0][c] or a[1][c])
    x = (a[0][j], a[1][j])
    i = next(r for r in range(2) if x[r])
    iv = K.inv[x[i]]
    y = (K.mul[iv][a[i][0]], K.mul[iv][a[i][1]])
    assert all(a[r][c] == K.mul[x[r]][y[c]] for r in range(2) for c in range(2))
    return x, y


def analyse(K, alphas):
    """Return (status, data).  status is the first failed condition or 'ok'."""
    cols = [list(a) for a in alphas]  # 5 vectors in K^4
    if K.rank(cols, 4) != 3:
        return "S:span", None
    # relations: c in K^5 with sum c_s alpha_s = 0; rows of the system are coordinates
    rows = [[alphas[s][i] for s in range(5)] for i in range(4)]
    rel = K.null(rows, 5)
    assert len(rel) == 2
    u, v = rel
    a = [(u[s], v[s]) for s in range(5)]
    if any(not any(x) for x in a):
        return "S:a=0", None
    if len({K.proj_key(x) for x in a}) < 3:
        return "S:<3 Richtungen", None
    xy = [factor_rank_one(K, al) for al in alphas]
    x = [p[0] for p in xy]
    y = [p[1] for p in xy]
    if K.rank([list(z) for z in x], 2) != 2 or K.rank([list(z) for z in y], 2) != 2:
        return "H:rank x,y", None
    xa = [K.kron(x[s], a[s]) for s in range(5)]
    ya = [K.kron(y[s], a[s]) for s in range(5)]
    if K.rank([list(z) for z in xa], 4) != 3 or K.rank([list(z) for z in ya], 4) != 3:
        return "H:rank xa,ya", None
    # (R) check
    for i, j, k in product(range(2), repeat=3):
        s = 0
        for t in range(5):
            s = K.add[s][K.mul[K.mul[x[t][i]][y[t][j]]][a[t][k]]]
        assert s == 0
    stack = [[x[s][i] for s in range(5)] for i in range(2)] + [[xa[s][i] for s in range(5)] for i in range(4)]
    c1 = K.rank(stack, 5) == 5
    return ("ok" if c1 else "C1"), (x, y, a, xa, ya)


def gram_solvable(K, x, y, a):
    """Solvability of y_s (M + Phi(a_t, a_s)) x_t = delta_st; unknowns M_ij (4), Phi_kk'ij (16)."""
    rows, rhs = [], []
    for s in range(5):
        for t in range(5):
            r = []
            for i in range(2):
                for j in range(2):
                    r.append(K.mul[y[s][i]][x[t][j]])
            for k in range(2):
                for kk in range(2):
                    for i in range(2):
                        for j in range(2):
                            r.append(K.mul[K.mul[a[t][k]][a[s][kk]]][K.mul[y[s][i]][x[t][j]]])
            rows.append(r)
            rhs.append(int(s == t))
    return K.solvable(rows, rhs, 20), rows, rhs


def flattening(K, x, y, a):
    """F[(i,k)][(j,l)] = sum_s x_i a_k y_j a_l."""
    F = [[0] * 4 for _ in range(4)]
    for s in range(5):
        p = K.kron(x[s], a[s])
        d = K.kron(y[s], a[s])
        for r in range(4):
            if p[r]:
                for c in range(4):
                    F[r][c] = K.add[F[r][c]][K.mul[p[r]][d[c]]]
    return F


def pure_vectors(K):
    """Projective representatives of pure vectors u (x) v in K^2 (x) K^2."""
    pts = K.proj_points()
    return [K.kron(u, v) for u in pts for v in pts]


def is_pure(K, r):
    if not any(r):
        return False
    return K.sub[K.mul[r[0]][r[3]]][K.mul[r[1]][r[2]]] == 0


def triangle_test(K, F, PURE):
    """Rank-3 decomposition of the 4x4 matrix F (rank 3) into pure columns and pure rows.

    Returns (found, number of pure points in U, number of pure points in D, a decomposition)."""
    colsF = [[F[r][c] for r in range(4)] for c in range(4)]
    nu = K.null(colsF, 4)  # functionals vanishing on the column space U
    assert len(nu) == 1
    nu = nu[0]
    PU = [p for p in PURE if K.dot(nu, p) == 0]
    nuD = K.null([list(r) for r in F], 4)
    assert len(nuD) == 1
    PD = [p for p in PURE if K.dot(nuD[0], p) == 0]
    edge = {}
    for i, j in combinations(range(len(PU)), 2):
        ann = K.null([list(PU[i]), list(PU[j])], 4)  # 2-dim, contains nu
        pi = next(w for w in ann if K.rank([w, nu], 4) == 2)
        r = tuple(K.dot(pi, colsF[c]) for c in range(4))
        edge[i, j] = is_pure(K, r)
    for i, j, k in combinations(range(len(PU)), 3):
        if edge[i, j] and edge[i, k] and edge[j, k]:
            if K.rank([list(PU[i]), list(PU[j]), list(PU[k])], 4) == 3:
                return True, len(PU), len(PD), (PU[i], PU[j], PU[k])
    return False, len(PU), len(PD), None


def decomposition_rows(K, F, ps):
    """Given a pure basis ps of U, the rows r_j with F = sum p_j r_j."""
    # solve P R = F, P = [p1 p2 p3] (4x3)
    out = []
    for c in range(4):
        rows = [[ps[j][r] for j in range(3)] for r in range(4)]
        aug = [rows[r] + [F[r][c]] for r in range(4)]
        R, piv = K.rref(aug, 4)
        assert 3 not in piv
        sol = [0, 0, 0]
        for i, pc in enumerate(piv):
            sol[pc] = R[i][3]
        out.append(sol)
    return [tuple(out[c][j] for c in range(4)) for j in range(3)]


class BruteRank:
    """Rank <= 3 test for tensors in (K^2)^(x)4 by meet in the middle (q <= 4)."""

    def __init__(self, K):
        self.K = K
        q = K.q
        vecs = [v for v in product(range(q), repeat=2) if any(v)]
        r1 = set()
        for x, y, u, w in product(vecs, repeat=4):
            r1.add(self.enc(self.outer(x, y, u, w)))
        self.R1 = [self.dec(e) for e in r1]
        s2 = {0}
        s2 |= r1
        R1 = self.R1
        for i in range(len(R1)):
            ti = R1[i]
            for j in range(i, len(R1)):
                s2.add(self.enc(tuple(K.add[a][b] for a, b in zip(ti, R1[j]))))
        self.S2 = s2

    def outer(self, x, y, u, w):
        M = self.K.mul
        return tuple(M[M[x[i]][y[j]]][M[u[k]][w[l]]] for i in range(2) for j in range(2)
                     for k in range(2) for l in range(2))

    def enc(self, t):
        e = 0
        for z in t:
            e = e * self.K.q + z
        return e

    def dec(self, e):
        out = []
        for _ in range(16):
            out.append(e % self.K.q)
            e //= self.K.q
        return tuple(reversed(out))

    def rank_le3(self, T):
        K = self.K
        if self.enc(T) in self.S2:
            return True
        for r in self.R1:
            if self.enc(tuple(K.sub[a][b] for a, b in zip(T, r))) in self.S2:
                return True
        return False


def tensor_T(K, x, y, a):
    T = [0] * 16
    for s in range(5):
        for i, j, k, l in product(range(2), repeat=4):
            z = K.mul[K.mul[x[s][i]][y[s][j]]][K.mul[a[s][k]][a[s][l]]]
            if z:
                idx = ((i * 2 + j) * 2 + k) * 2 + l
                T[idx] = K.add[T[idx]][z]
    return tuple(T)


def H_elements(K, kind):
    """Rank-one 2x2 matrices (row-major 4-tuples) in H."""
    out = []
    if kind == "sym":
        for p in K.proj_points():
            for c in K.units:
                out.append(tuple(K.mul[c][K.mul[p[i]][p[j]]] for i in range(2) for j in range(2)))
    else:
        for m in product(range(K.q), repeat=4):
            if m[0] == 0 and any(m) and K.mul[m[1]][m[2]] == 0:
                out.append(m)
    assert len(set(out)) == len(out)
    return out


def conic_type(K, pts):
    """Classify the pure points of a 3-dim U by their number (smooth: q+1, line pair: 2q+1)."""
    n = len(pts)
    if n == K.q + 1:
        return "glatt"
    if n == 2 * K.q + 1:
        return "Geradenpaar"
    return f"{n} Punkte"


def run_field(q, brute_limit):
    t0 = time.time()
    K = Field(q)
    PURE = pure_vectors(K)
    BR = BruteRank(K) if q <= 4 else None
    tb = time.time() - t0
    print(f"=== GF({q})" + (f"  (Brute-Force-Tabelle in {tb:.1f} s, |R1| = {len(BR.R1)}, |S2| = {len(BR.S2)})"
                            if BR else ""))
    total = Counter()
    res = Counter()
    eq_fail = 0
    brute_cmp = Counter()
    cnt_types = Counter()
    example_bad = None
    example_good = None
    brute_done = 0
    Tseen = {}
    for kind in ("sym", "deg"):
        L = H_elements(K, kind)
        for combo in combinations_with_replacement(range(len(L)), 5):
            alphas = [L[i] for i in combo]
            st, data = analyse(K, alphas)
            total[kind, st] += 1
            if data is None:
                continue
            x, y, a, xa, ya = data
            sol, grows, grhs = gram_solvable(K, x, y, a)
            if sol != (st == "ok"):
                eq_fail += 1
            if st != "ok":
                continue
            F = flattening(K, x, y, a)
            rkF = K.rank([list(r) for r in F], 4)
            assert rkF == 3
            found, nU, nD, dec = triangle_test(K, F, PURE)
            ndir = len({K.proj_key(z) for z in a})
            typU = conic_type(K, [None] * nU)
            typD = conic_type(K, [None] * nD)
            key = (kind, typU, typD, ndir)
            cnt_types[key, found] += 1
            res[found] += 1
            T = tensor_T(K, x, y, a)
            if found:
                rows = decomposition_rows(K, F, dec)
                assert all(is_pure(K, r) for r in rows)
                # rebuild F
                for r_ in range(4):
                    for c_ in range(4):
                        s = 0
                        for j in range(3):
                            s = K.add[s][K.mul[dec[j][r_]][rows[j][c_]]]
                        assert s == F[r_][c_]
                if example_good is None:
                    example_good = (combo, alphas, x, y, a, dec, rows)
            elif example_bad is None:
                example_bad = (combo, alphas, x, y, a, F, nU, nD)
            if BR is not None and (brute_limit is None or brute_done < brute_limit):
                if T not in Tseen:
                    Tseen[T] = BR.rank_le3(T)
                    brute_done += 1
                brute_cmp[found, Tseen[T]] += 1
    print(f"Kandidaten nach Bedingung (H-Typ, erster Ausfall): " +
          ", ".join(f"{k[0]}/{k[1]}: {v}" for k, v in sorted(total.items())))
    nok = res[True] + res[False]
    print(f"gueltige Instanzen: {nok}; davon Rang T = 3 (Dreieckstest): {res[True]}, Rang T >= 4: {res[False]}")
    print(f"Abgleich (C1) <=> Gram-System loesbar: Abweichungen {eq_fail}")
    if BR is not None:
        print("Abgleich Dreieckstest gegen Brute Force (Dreieck, Brute): " +
              ", ".join(f"{k}: {v}" for k, v in sorted(brute_cmp.items())) +
              f"; verschiedene T: {len(Tseen)}")
    print("nach (H-Typ, Kegelschnitt U, Kegelschnitt D, Zahl der a-Richtungen, Rang 3?):")
    for k, v in sorted(cnt_types.items(), key=lambda kv: str(kv[0])):
        print(f"  {k[0]} -> {'Rang 3' if k[1] else 'Rang >= 4'}: {v}")
    if example_good:
        combo, alphas, x, y, a, dec, rows = example_good
        print(f"Beispiel Rang 3: alpha = {alphas}; x = {x}; y = {y}; a = {a}; "
              f"Spalten p_j = {dec}; Zeilen r_j = {rows}")
    if example_bad:
        combo, alphas, x, y, a, F, nU, nD = example_bad
        print(f"Beispiel Rang >= 4: alpha = {alphas}; x = {x}; y = {y}; a = {a}; F = {F}; "
              f"reine Punkte in U: {nU}, in D: {nD}")
    print(f"Laufzeit GF({q}): {time.time() - t0:.1f} s")
    print()
    return example_bad


# ---------------------------------------------------------------------------
# realisation of an instance as five global frame terms (empty kernels)
# ---------------------------------------------------------------------------


def realise(K, x, y, a):
    """Build B_s = (B_s1 | B_s2), C_s = (C_s1 ; C_s2) with m_1 = 6, m_2 = 2, x padded to K^3,
    and check: Gram = I_5, cross sums zero, E_1 / E_2 projectors of ranks 3 / 2,
    rank B_s = 2 for all s.  Returns a dict of checks."""
    ok, grows, grhs = gram_solvable(K, x, y, a)
    assert ok
    R, piv = K.rref([r + [b] for r, b in zip(grows, grhs)], 21)
    sol = [0] * 20
    for i, pc in enumerate(piv):
        sol[pc] = R[i][20]
    M = [[sol[0], sol[1]], [sol[2], sol[3]]]
    Phi = {}  # Phi[k][kk] = 2x2 matrix, Phi(a,a')_{ij} = sum a_k a'_kk Phi[k][kk][i][j]
    idx = 4
    for k in range(2):
        for kk in range(2):
            Phi[k, kk] = [[sol[idx + 2 * i + j] for j in range(2)] for i in range(2)]
            idx += 4
    # factor Phi: P (4 x 4) with rows (i,k), Q (4 x 4) with cols (j,kk): Phi_(i,k),(j,kk) = sum_l P Q
    # simplest: P = the 4x4 matrix itself, Q = identity; then F(e_k)[i][l] = Phi_(i,k),l , G(e_kk)[l][j] = [l == (j,kk)]
    m1 = 6  # 4 columns for Phi, 2 extra columns to make F and G injective
    m2 = 2

    def Fmat(av):
        out = [[0] * m1 for _ in range(2)]
        for i in range(2):
            for l in range(4):
                j, kk = divmod(l, 2)
                s = 0
                for k in range(2):
                    s = K.add[s][K.mul[av[k]][Phi[k, kk][i][j]]]
                out[i][l] = s
            out[i][4] = av[0] if i == 0 else 0  # injectivity, paired with G column 0
            out[i][5] = av[1] if i == 0 else 0
        return out

    def Gmat(av):
        out = [[0] * 3 for _ in range(m1)]
        for l in range(4):
            j, kk = divmod(l, 2)
            out[l][j] = av[kk]
        # rows 4, 5 zero: F's extra columns do not contribute; G injective already (rows 0..3)
        return out
    B2 = [[M[i][j] for j in range(m2)] for i in range(2)]
    C2 = [[int(l == j) for j in range(3)] for l in range(m2)]
    X = [(x[s][0], x[s][1], 0) for s in range(5)]
    B = [[Fmat(a[s])[i] + B2[i] for i in range(2)] for s in range(5)]          # 2 x (m1+m2)
    C = [Gmat(a[s]) + C2 for s in range(5)]                                      # (m1+m2) x 3
    m = m1 + m2

    def pair(s, t, grp=None):
        # y_s B_t C_s x_t restricted to a column group
        cols = range(m) if grp is None else (range(m1) if grp == 1 else range(m1, m))
        tot = 0
        for i in range(2):
            for l in cols:
                for c in range(3):
                    z = K.mul[K.mul[y[s][i]][B[t][i][l]]][K.mul[C[s][l][c]][X[t][c]]]
                    tot = K.add[tot][z]
        return tot
    G = [[pair(s, t) for t in range(5)] for s in range(5)]
    Q1 = [[pair(s, t, 1) for t in range(5)] for s in range(5)]
    Q2 = [[pair(s, t, 2) for t in range(5)] for s in range(5)]
    checks = {}
    checks["Gram = I_5"] = G == [[int(s == t) for t in range(5)] for s in range(5)]

    def mm(A_, B_):
        return [[(lambda r, c: _sum(K, (K.mul[A_[r][k]][B_[k][c]] for k in range(len(B_)))))(r, c)
                 for c in range(len(B_[0]))] for r in range(len(A_))]
    checks["Q1^2 = Q1, Q2^2 = Q2"] = mm(Q1, Q1) == Q1 and mm(Q2, Q2) == Q2
    checks["rk Q1, rk Q2"] = (K.rank(Q1, 5), K.rank(Q2, 5))
    # cross sums: sum_s alpha_s (x) B_s1 (x) C_s2 and sum_s alpha_s (x) B_s2 (x) C_s1
    cross_zero = True
    for g1, g2 in ((range(m1), range(m1, m)), (range(m1, m), range(m1))):
        for i3, j2, jj, l, l2, c in product(range(3), range(2), range(2), g1, g2, range(3)):
            s_ = 0
            for s in range(5):
                al = K.mul[X[s][i3]][y[s][j2]]
                s_ = K.add[s_][K.mul[al][K.mul[B[s][jj][l]][C[s][l2][c]]]]
            if s_:
                cross_zero = False
    checks["Kreuzsummen = 0"] = cross_zero
    checks["rk B_s"] = [K.rank([list(r) for r in B[s]], m) for s in range(5)]
    checks["rk B_s2 (= rk M)"] = K.rank([list(r) for r in M], 2)
    return checks


def _sum(K, it):
    s = 0
    for z in it:
        s = K.add[s][z]
    return s


# ---------------------------------------------------------------------------
# completion of a package to a local frame: three-point method (report section 2.4)
# ---------------------------------------------------------------------------


def _idx(a, j, l, m):
    return (a * 2 + j) * m + l


def _cap(K, A, B, n):
    if not A or not B:
        return []
    return K.null(K.null(A, n) + K.null(B, n), n)


def complete_three_points(K, cols, rows, m, ytriple):
    """Group with m columns, x in K^2.  cols = [(x, B)], rows = [(y, C)] of the package part
    (B 2 x m, C as C[l][a]).  Tries to write I - E as a sum of pure pairs whose row labels are the
    three points ytriple: U_i = S_j cap S_k with S_i = (I - E)(w_i (x) X).  Returns the number of
    new pure pairs or None.  (For m = 3, h = 3 and dim S_i = 6 everything is determined.)"""
    N = 4 * m
    ps = [[K.mul[x[a]][B[j][l]] for a in range(2) for j in range(2) for l in range(m)] for x, B in cols]
    ds = [[K.mul[y[j]][C[l][a]] for a in range(2) for j in range(2) for l in range(m)] for y, C in rows]
    E = [[0] * N for _ in range(N)]
    for p, d in zip(ps, ds):
        for r in range(N):
            if p[r]:
                for c in range(N):
                    if d[c]:
                        E[r][c] = K.add[E[r][c]][K.mul[p[r]][d[c]]]
    W = K.null(E, N)
    P = K.rref(ps, N)[0]
    h = len(P)

    def IminusE(v):
        return [K.sub[v[r]][K.dot(E[r], v)] for r in range(N)]
    S = []
    for yv in ytriple:
        w = (K.neg[yv[1]], yv[0])
        vs = []
        for a in range(2):
            for l in range(m):
                v = [0] * N
                for j in range(2):
                    v[_idx(a, j, l, m)] = w[j]
                vs.append(IminusE(v))
        S.append(K.rref(vs, N)[0])
    U = [_cap(K, S[1], S[2], N), _cap(K, S[0], S[2], N), _cap(K, S[0], S[1], N)]
    allU = U[0] + U[1] + U[2]
    if len(allU) != len(W) or K.rank(allU, N) != len(W):
        return None
    for i in range(3):
        j, k = [t for t in range(3) if t != i]
        if K.rank(U[j] + U[k] + S[i], N) != len(U[j]) + len(U[k]):
            return None
    pures = []
    for i in range(3):
        basis = []
        for xp in K.proj_points():
            Pi = []
            for j in range(2):
                for l in range(m):
                    v = [0] * N
                    for a in range(2):
                        v[_idx(a, j, l, m)] = xp[a]
                    Pi.append(v)
            for v in _cap(K, U[i], Pi, N):
                if K.rank([b for b in basis] + [v], N) > len(basis):
                    basis.append(v)
        if len(basis) != len(U[i]):
            return None
        pures.append(basis)
    allcols = P + [v for i in range(3) for v in pures[i]]
    Mt = [[allcols[c][r] for c in range(N)] for r in range(N)]
    Rr, piv = K.rref([Mt[r] + [int(r == c) for c in range(N)] for r in range(N)], 2 * N)
    assert piv[:N] == list(range(N))
    inv = [row[N:] for row in Rr]
    k = h
    for i in range(3):
        yv = ytriple[i]
        jj = next(j for j in range(2) if yv[j])
        for _ in pures[i]:
            d = inv[k]
            k += 1
            c = [[K.mul[d[_idx(a, jj, l, m)]][K.inv[yv[jj]]] for a in range(2)] for l in range(m)]
            if any(d[_idx(a, j, l, m)] != K.mul[yv[j]][c[l][a]] for a in range(2) for j in range(2) for l in range(m)):
                return None
    # check: E + sum of the new pairs = identity
    tot = [row[:] for row in E]
    k = h
    for i in range(3):
        for v in pures[i]:
            d = inv[k]
            k += 1
            for r in range(N):
                if v[r]:
                    for c_ in range(N):
                        if d[c_]:
                            tot[r][c_] = K.add[tot[r][c_]][K.mul[v[r]][d[c_]]]
    assert tot == [[int(r == c_) for c_ in range(N)] for r in range(N)]
    return N - h


def gram_space(K, x, y, a):
    ok, rows, rhs = gram_solvable(K, x, y, a)
    R, piv = K.rref([r + [b] for r, b in zip(rows, rhs)], 21)
    part = [0] * 20
    for i, pc in enumerate(piv):
        part[pc] = R[i][20]
    return part, K.null(rows, 20)


def group_parts(K, x, y, a, sol, m1):
    """F, G from a Gram solution with rank Phi-hat <= m1; None if not possible or not injective."""
    Ph = [[0] * 4 for _ in range(4)]
    for k in range(2):
        for kk in range(2):
            for i in range(2):
                for j in range(2):
                    Ph[i * 2 + k][j * 2 + kk] = sol[4 + ((k * 2 + kk) * 2 + i) * 2 + j]
    if K.rank([r[:] for r in Ph], 4) > m1:
        return None
    Pc = K.rref([[Ph[r][c] for r in range(4)] for c in range(4)], 4)[0]
    P = [[Pc[l][r] if l < len(Pc) else 0 for l in range(m1)] for r in range(4)]
    Q = [[0] * 4 for _ in range(m1)]
    for c in range(4):
        A_ = [[Pc[l][r] for l in range(len(Pc))] + [Ph[r][c]] for r in range(4)]
        Rr, pv = K.rref(A_, len(Pc) + 1)
        for i, pc in enumerate(pv):
            Q[pc][c] = Rr[i][len(Pc)]

    def Fm(av):
        return [[K.add[K.mul[av[0]][P[i * 2][l]]][K.mul[av[1]][P[i * 2 + 1][l]]] for l in range(m1)] for i in range(2)]

    def Gm(av):
        return [[K.add[K.mul[av[0]][Q[l][j * 2]]][K.mul[av[1]][Q[l][j * 2 + 1]]] for j in range(2)] for l in range(m1)]
    for av in product(range(K.q), repeat=2):
        if any(av) and (not any(any(r) for r in Fm(av)) or not any(any(r) for r in Gm(av))):
            return None
    return [(x[s], Fm(a[s])) for s in range(5)], [(y[s], Gm(a[s])) for s in range(5)]


def completion_attempts(qs, bad):
    print("=== Ergaenzung zu lokalen Rahmen mit der Drei-Punkte-Methode (leere Kerne, x in K^2)")
    for q in qs:
        if q > 4:
            continue
        K = Field(q)
        PURE = pure_vectors(K)
        insts = []
        for kind in ("deg", "sym"):
            L = H_elements(K, kind)
            for combo in combinations_with_replacement(range(len(L)), 5):
                st, data = analyse(K, [L[i] for i in combo])
                if st != "ok":
                    continue
                x, y, a, _, _ = data
                good = triangle_test(K, flattening(K, x, y, a), PURE)[0]
                if not any(g == good for g, _ in insts):
                    insts.append((good, (x, y, a)))
                if len(insts) == 2:
                    break
            if len(insts) == 2:
                break
        trip = list(combinations(K.proj_points(), 3))
        for good, (x, y, a) in insts:
            part, nul = gram_space(K, x, y, a)
            M = [[part[0], part[1]], [part[2], part[3]]]
            cols2 = [(x[s], [[1, 0], [0, 1]]) for s in range(5)]
            rows2 = [(y[s], [[M[0][0], M[0][1]], [M[1][0], M[1][1]]]) for s in range(5)]
            g2 = [t for t in trip if complete_three_points(K, cols2, rows2, 2, t)]
            nphi = tried = hits = 0
            cap_phi = None if q <= 3 else 300
            for coef in product(range(q), repeat=len(nul)):
                sol = list(part)
                for c, v in zip(coef, nul):
                    if c:
                        sol = [K.add[s_][K.mul[c][z]] for s_, z in zip(sol, v)]
                gp = group_parts(K, x, y, a, sol, 3)
                if gp is None:
                    continue
                nphi += 1
                for t in trip:
                    tried += 1
                    if complete_three_points(K, gp[0], gp[1], 3, t):
                        hits += 1
                if cap_phi and nphi >= cap_phi:
                    break
            print(f"  GF({q}), Instanz mit Rang T {'= 3' if good else '>= 4'}: Gruppe 2 (m2 = 2, B2 = I, C2 = M): "
                  f"Ergaenzung mit {len(g2)} von {len(trip)} Punkttripeln; Gruppe 1 (m1 = 3): {nphi} zulaessige Phi"
                  f"{' (Obergrenze)' if cap_phi and nphi >= cap_phi else ''}, {tried} Versuche, {hits} Ergaenzungen")
    print()


# ---------------------------------------------------------------------------
# step 3: the Lagrange example
# ---------------------------------------------------------------------------


def lagrange_Q():
    print("=== Lagrange-Beispiel ueber Q (chatgpt-lr-ueberlappend.md 4.2)")
    ts = [Fr(t) for t in range(5)]
    eta = []
    for s in range(5):
        p = Fr(1)
        for j in range(5):
            if j != s:
                p *= ts[s] - ts[j]
        eta.append(1 / p)
    mom = [sum(eta[s] * ts[s] ** k for s in range(5)) for k in range(5)]
    print(f"t = 0..4, eta = {[str(e) for e in eta]}, Momente sum eta t^k (k=0..4) = {[str(z) for z in mom]}")
    # normalised data: x_s = kappa_s (1,t), y_s = (1,t), a_s = (eta_s/kappa_s)(1,t), kappa_s = lambda_s mu_s
    # (C1) <=> det [[sum k, sum k t],[sum k t, sum k t^2]] != 0
    for kap in ([1, 1, 1, 1, 1], [1, 2, 3, 4, 5], [1, -1, 1, -1, 1], [6, 1, 1, 1, 1]):
        kap = [Fr(z) for z in kap]
        S0 = sum(kap)
        S1 = sum(k * t for k, t in zip(kap, ts))
        S2 = sum(k * t * t for k, t in zip(kap, ts))
        det = S0 * S2 - S1 * S1
        # direct check of (C1) and the ranks over Q
        x = [(kap[s], kap[s] * ts[s]) for s in range(5)]
        a = [(eta[s] / kap[s], eta[s] / kap[s] * ts[s]) for s in range(5)]
        y = [(Fr(1), ts[s]) for s in range(5)]
        xa = [tuple(p * q for p in x[s] for q in a[s]) for s in range(5)]
        ya = [tuple(p * q for p in y[s] for q in a[s]) for s in range(5)]
        stack = [[x[s][i] for s in range(5)] for i in range(2)] + [[xa[s][i] for s in range(5)] for i in range(4)]
        rel = [sum(x[s][i] * y[s][j] * a[s][k] for s in range(5)) for i, j, k in product(range(2), repeat=3)]
        print(f"  kappa = {[str(z) for z in kap]}: (R) = 0: {not any(rel)}; rk x = {qrank([list(z) for z in x])}, "
              f"rk y = {qrank([list(z) for z in y])}, rk xa = {qrank([list(z) for z in xa])}, "
              f"rk ya = {qrank([list(z) for z in ya])}; (C1): rk = {qrank(stack)} (5 noetig), "
              f"Hankel-Determinante = {det}")
    # Waring question for kappa = 1: T = sum eta_s^2 (1,t_s)^(x)4.  Apolar cubics g: sum w_s g(v_s) v_s = 0.
    w = [e * e for e in eta]
    print("  Ziel bei kappa = 1: T = sum eta_s^2 (1,t_s)^(x4) symmetrisch, U = D = Sym^2; Rang 3 <=> "
          "Waring-Zerlegung mit drei Termen ueber Q <=> ein apolarer Kubus mit drei verschiedenen rationalen Nullstellen.")
    # cubic g(X,Y) = c0 X^3 + c1 X^2 Y + c2 X Y^2 + c3 Y^3, evaluated at v = (1,t)
    rows = []
    for comp in range(2):
        rows.append([sum(w[s] * (ts[s] ** k) * (ts[s] ** comp) for s in range(5)) for k in range(4)])
    nb = qnull(rows, 4)
    print(f"  Buschel apolarer Kuben (Koeffizienten von X^3, X^2Y, XY^2, Y^3): {[[str(z) for z in v] for v in nb]}")
    found = None
    H = 30
    from math import gcd as _g
    cand = sorted({Fr(p, qq) for qq in range(1, H + 1) for p in range(-H * qq, H * qq + 1) if _g(p, qq) == 1})
    # member of the pencil vanishing at (1, t0); split off (t - t0); the quotient must have two further
    # distinct rational roots (or degree one, the third root then being the point at infinity)
    for t0 in cand:
        g0 = [sum(nb[0][k] * t0 ** k for k in range(4)), sum(nb[1][k] * t0 ** k for k in range(4))]
        if g0 == [0, 0]:
            continue
        g = [g0[1] * nb[0][k] - g0[0] * nb[1][k] for k in range(4)]  # g(1,t) = sum g_k t^k
        # synthetic division by (t - t0)
        c2 = g[3]
        c1 = g[2] + t0 * c2
        c0 = g[1] + t0 * c1
        assert g[0] + t0 * c0 == 0
        if c2 != 0:
            disc = c1 * c1 - 4 * c2 * c0
            if disc <= 0:
                continue
            sq = rat_sqrt(disc)
            if sq is None:
                continue
            r1, r2 = (-c1 + sq) / (2 * c2), (-c1 - sq) / (2 * c2)
            roots = [t0, r1, r2]
        elif c1 != 0:
            roots = [t0, -c0 / c1, "inf"]
        else:
            continue
        if len(set(map(str, roots))) == 3:
            found = (roots, g)
            break
    if found:
        roots, g = found
        print(f"  gefunden: apolarer Kubus (Koeffizienten von 1, t, t^2, t^3 in g(1,t)) {[str(z) for z in g]} "
              f"mit Nullstellen t = {[str(r) for r in roots]}")
        pts = [(Fr(1), r) if r != "inf" else (Fr(0), Fr(1)) for r in roots]
        Tm = [sum(w[s] * ts[s] ** e for s in range(5)) for e in range(5)]  # T_(e) = sum_s w_s t_s^e
        A = [[p[0] ** (4 - e) * p[1] ** e for p in pts] for e in range(5)]
        sol = qsolve(A, Tm)
        print(f"  Probe: T = sum_j c_j v_j^(x)4 loesbar: c = {None if sol is None else [str(z) for z in sol]}"
              f" -> Rang T = 3 ueber Q" if sol else "  Probe gescheitert")
    else:
        print(f"  kein apolarer Kubus mit drei rationalen Nullstellen bei Starthoehe <= {H} gefunden")
    print()


def rat_sqrt(x):
    """Square root of a positive Fraction if it is a rational square, else None."""
    from math import isqrt
    n, d = x.numerator, x.denominator
    a, b = isqrt(n), isqrt(d)
    if a * a == n and b * b == d:
        return Fr(a, b)
    return None


def rational_roots(g):
    """Rational roots of sum g_k t^k (Fractions), with multiplicity ignored."""
    from math import gcd as _g
    while g and g[-1] == 0:
        g = g[:-1]
    if len(g) <= 1:
        return []
    den = 1
    for c in g:
        den = den * c.denominator // _g(den, c.denominator)
    G = [int(c * den) for c in g]
    roots = []
    # zero root
    while G and G[0] == 0:
        roots.append(Fr(0))
        G = G[1:]
    if len(G) <= 1:
        return roots

    def divisors(n):
        n = abs(n)
        return [d for d in range(1, n + 1) if n % d == 0]
    for p in divisors(G[0]):
        for qq in divisors(G[-1]):
            for sg in (1, -1):
                r = Fr(sg * p, qq)
                if sum(c * r ** k for k, c in enumerate(G)) == 0 and r not in roots:
                    roots.append(r)
    return roots


def qrank(rows):
    return len(qrref(rows)[1])


def qrref(rows):
    M = [list(map(Fr, r)) for r in rows]
    n = len(M[0]) if M else 0
    piv = []
    r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        iv = 1 / M[r][c]
        M[r] = [z * iv for z in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [z - f * w for z, w in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    return M[:r], piv


def qnull(rows, n):
    R, piv = qrref(rows)
    out = []
    for f in range(n):
        if f in piv:
            continue
        v = [Fr(0)] * n
        v[f] = Fr(1)
        for i, pc in enumerate(piv):
            v[pc] = -R[i][f]
        out.append(v)
    return out


def qsolve(A, b):
    aug = [list(r) + [z] for r, z in zip(A, b)]
    R, piv = qrref(aug)
    n = len(A[0])
    if n in piv:
        return None
    sol = [Fr(0)] * n
    for i, pc in enumerate(piv):
        sol[pc] = R[i][n]
    return sol


def lagrange_GF(q):
    """Lagrange example over GF(q) (q prime, q >= 5): all 5-subsets of affine points, all kappa."""
    K = Field(q)
    PURE = pure_vectors(K)
    stat = Counter()
    ex = None
    for tsub in combinations(range(q), 5):
        eta = []
        for s in range(5):
            p = 1
            for j in range(5):
                if j != s:
                    p = K.mul[p][K.sub[tsub[s]][tsub[j]]]
            eta.append(K.inv[p])
        for kap in product(K.units, repeat=5):
            if kap[0] != 1:
                continue  # overall scale of kappa: T scales, conditions invariant
            x = [(kap[s], K.mul[kap[s]][tsub[s]]) for s in range(5)]
            y = [(1, tsub[s]) for s in range(5)]
            a = [(K.mul[eta[s]][K.inv[kap[s]]], K.mul[K.mul[eta[s]][K.inv[kap[s]]]][tsub[s]]) for s in range(5)]
            alphas = [tuple(K.mul[x[s][i]][y[s][j]] for i in range(2) for j in range(2)) for s in range(5)]
            st, data = analyse(K, alphas)
            if st != "ok":
                stat[st] += 1
                continue
            # analyse() recomputes a from a relation basis; rank of T is GL_2(a)-invariant
            x2, y2, a2, _, _ = data
            F = flattening(K, x2, y2, a2)
            found, nU, nD, dec = triangle_test(K, F, PURE)
            stat["ok, Rang 3" if found else "ok, Rang >= 4"] += 1
            if not found and ex is None:
                ex = (tsub, kap)
    print(f"  Lagrange ueber GF({q}) (alle 5-Teilmengen affiner Punkte, alle kappa mit kappa_1 = 1): " +
          ", ".join(f"{k}: {v}" for k, v in sorted(stat.items())) +
          (f"; Beispiel Rang >= 4: t = {ex[0]}, kappa = {ex[1]}" if ex else ""))


# ---------------------------------------------------------------------------
# step 4: existing schemes with Delta_A = 0
# ---------------------------------------------------------------------------


def step4_schemes():
    print("=== Schritt 4: vorhandene Verfahren mit Delta_A = 0 (Daten ueber claudecode-hk-inzidenzen.py)")
    spec = importlib.util.spec_from_file_location("hkinz", HERE / "claudecode-hk-inzidenzen.py")
    HK = importlib.util.module_from_spec(spec)
    argv = sys.argv
    sys.argv = [argv[0]]
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(HK)
        schemes = HK.schemes()
    sys.argv = argv
    for S in schemes:
        D = HK.Data(S)
        if D.dA != 0:
            print(f"  {S.name}: Delta_A = {D.dA}, uebergangen")
            continue
        m = S.m
        # support of kernel terms in the columns
        sup = []
        for t in D.Om:
            cols = {l for l in range(m) if any(D.B[t][i][l] for i in range(2)) or any(D.C[t][l][c] for c in range(3))}
            sup.append(cols)
        # connected components of the kernel column supports; a coordinate split with local kernels
        # is a union of components on each side
        comp = []
        for cs in sup:
            merged = [c for c in comp if c & cs]
            new = set(cs)
            for c in merged:
                new |= c
                comp.remove(c)
            comp.append(new)
        covered = set().union(*comp) if comp else set()
        free = [l for l in range(m) if l not in covered]
        units = comp + [{l} for l in free]
        nsplit = 2 ** (len(units) - 1) - 1
        b2 = sum(1 for s in D.Y if D.rkB[s] == 2)
        best = Counter()
        n_cross_splits = 0
        hit = 0
        for mask in range(1, 2 ** (len(units) - 1)):
            g1 = set()
            for i, u in enumerate(units):
                if mask >> i & 1:
                    g1 |= u
            g2 = set(range(m)) - g1
            # cross parts
            cross = []
            for s in D.Y:
                z12 = any(D.B[s][i][l] and D.C[s][l2][c] for i in range(2) for l in g1 for l2 in g2 for c in range(3))
                z21 = any(D.B[s][i][l] and D.C[s][l2][c] for i in range(2) for l in g2 for l2 in g1 for c in range(3))
                if z12 or z21:
                    cross.append(s)
            if cross:
                n_cross_splits += 1
                k = len(cross)
                arank = HK.rank([HK.flat(D.A[s]) for s in cross], 6)
                best[k, arank] += 1
                rkB2 = [D.rkB[s] for s in cross]
                if k >= 5 and k - arank >= 2 and all(r == 2 for r in rkB2):
                    hit += 1
        print(f"  {S.name}: m = {m}, ell = {len(D.Om)}, Delta_B = {D.dB}, Rang-zwei-B-Spalten b2 = {b2}; "
              f"Kernkomponenten {len(comp)}, freie Spalten {len(free)}; Koordinatenschnitte mit lokalem Kern: "
              f"{nsplit}, davon mit Kreuzanteilen: {n_cross_splits}"
              + (f"; (Kreuzterme k, alpha-Spann a): {dict(best)}; Kandidaten fuer LR(5,2) mit lauter rk B = 2: {hit}"
                 if n_cross_splits else ""))
    print()


# ---------------------------------------------------------------------------


def main():
    t0 = time.time()
    qs = [2, 3, 4, 5]
    if "--qs" in sys.argv:
        qs = [int(z) for z in sys.argv[sys.argv.index("--qs") + 1].split(",")]
    bad = {}
    for q in qs:
        bad[q] = run_field(q, None if q <= 3 else 4000)
    completion_attempts(qs, bad)
    # realisation check for one valid instance per field
    print("=== Realisierung je einer gueltigen Instanz als fuenf globale Rahmenterme (leere Kerne, m1 = 6, m2 = 2)")
    for q in qs:
        K = Field(q)
        done = False
        for kind in ("sym", "deg"):
            L = H_elements(K, kind)
            for combo in combinations_with_replacement(range(len(L)), 5):
                st, data = analyse(K, [L[i] for i in combo])
                if st == "ok":
                    x, y, a, _, _ = data
                    print(f"  GF({q}) {kind}: {realise(K, x, y, a)}")
                    done = True
                    break
            if done:
                break
        if bad[q]:
            _, alphas, x, y, a, F, nU, nD = bad[q]
            print(f"  GF({q}) Instanz mit Rang T >= 4: {realise(K, x, y, a)}")
    print()
    lagrange_Q()
    for q in (5, 7):
        lagrange_GF(q)
    print()
    step4_schemes()
    print(f"Gesamtlaufzeit: {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
