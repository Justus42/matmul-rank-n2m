"""Support tables for exact <3,2,m> schemes, with emphasis on Delta_A = 0.

Outside the stages, unchecked, no status.

Call from the repository root:
    python3 -I -B erkundung/claudecode-traeger-deltaA0.py            # default output
    python3 -I -B erkundung/claudecode-traeger-deltaA0.py --voll     # every union row

Only the standard library is used.  All arithmetic is exact: Brent equations,
cross identities and the Gram matrix use fractions.Fraction; subspace
computations use primitive integer rows of a reduced row echelon basis
(fraction-free elimination, equivalent to a rational reduced basis up to
row scaling).  No floating point number is used anywhere.

Conventions (verfahren/README.md): u is 3x2 (alpha), v is 2xm (beta),
w is 3xm and NOT transposed, gamma = w^T.  V_t = rowspan(v_t) in E^*,
W_t = rowspan(w_t) in E, E = K^m.  Criterion (C) of
erkundung/chatgpt-kompression.md: kappa(I,J) = a + b - p.
"""
import json
import sys
from fractions import Fraction as Fr
from itertools import combinations, product
from math import gcd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FULL = "--voll" in sys.argv[1:]

# ---------------------------------------------------------------------------
# exact linear algebra
# ---------------------------------------------------------------------------


def lcm(a, b):
    return a // gcd(a, b) * b


def primitive(vec):
    """Scale a rational vector to a primitive integer vector, leading entry > 0."""
    den = 1
    for x in vec:
        den = lcm(den, Fr(x).denominator)
    w = [int(Fr(x) * den) for x in vec]
    g = 0
    for x in w:
        g = gcd(g, x)
    if g == 0:
        return tuple(w)
    w = [x // g for x in w]
    lead = next(x for x in w if x)
    if lead < 0:
        w = [-x for x in w]
    return tuple(w)


def _norm(a):
    g = 0
    for x in a:
        g = gcd(g, x)
    if g == 0:
        return a
    a = [x // g for x in a]
    if next(x for x in a if x) < 0:
        a = [-x for x in a]
    return a


def rr(rows):
    """Canonical reduced echelon basis (primitive integer rows) of span(rows).

    Port of the function rr in Appendix A of erkundung/chatgpt-kompression.md.
    Input rows must be integer sequences.
    """
    basis = []  # list of (pivot, row)
    for a in rows:
        a = _norm(list(a))
        for j, b in basis:
            if a[j]:
                a = _norm([x * b[j] - a[j] * y for x, y in zip(a, b)])
        j = next((i for i, x in enumerate(a) if x), None)
        if j is None:
            continue
        basis = [(jj, _norm([x * a[j] - b[j] * y for x, y in zip(b, a)]) if b[j] else b)
                 for jj, b in basis]
        basis.append((j, a))
        basis.sort(key=lambda pb: pb[0])
    return tuple(tuple(b) for _, b in basis)


def rank_int(rows):
    return len(rr(rows))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def pairing_rank(V, W):
    if not V or not W:
        return 0
    return rank_int([[dot(v, w) for w in W] for v in V])


def kappa(V, W):
    """Criterion (C): kappa = dim V + dim W - rank of the pairing V x W."""
    return len(V) + len(W) - pairing_rank(V, W)


def contains(S, T):
    """T subset of S (both canonical bases)."""
    if len(T) > len(S):
        return False
    if not T:
        return True
    return rank_int(list(S) + list(T)) == len(S)


def frank(M):
    """Rank of a rational matrix (list of lists of Fractions)."""
    M = [list(r) for r in M]
    rows = len(M)
    cols = len(M[0]) if rows else 0
    r = 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if M[i][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = 1 / M[r][c]
        M[r] = [x * inv for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return r


def mmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))]
            for i in range(len(A))]


def transpose(A):
    return [list(r) for r in zip(*A)]


def inverse(A):
    n = len(A)
    M = [list(map(Fr, r)) + [Fr(int(i == j)) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        p = next(i for i in range(c, n) if M[i][c])
        M[c], M[p] = M[p], M[c]
        inv = 1 / M[c][c]
        M[c] = [x * inv for x in M[c]]
        for i in range(n):
            if i != c and M[i][c]:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return [r[n:] for r in M]


# ---------------------------------------------------------------------------
# schemes
# ---------------------------------------------------------------------------


class Scheme:
    def __init__(self, name, m, products, source, blocks=None):
        self.name = name
        self.m = m
        # products: list of (u, v, w) with Fraction entries
        self.P = [(tuple(tuple(Fr(x) for x in r) for r in u),
                   tuple(tuple(Fr(x) for x in r) for r in v),
                   tuple(tuple(Fr(x) for x in r) for r in w)) for u, v, w in products]
        self.r = len(self.P)
        self.source = source
        self.blocks = blocks  # optional list of column tuples of a direct sum


def load_json(rel):
    d = json.loads((ROOT / rel).read_text())
    assert (d["n"], d["k"]) == (3, 2)
    ring = d.get("ring", "Z")
    assert not ring.startswith("GF"), "only Z/Q files are used here"
    prods = [(p["u"], p["v"], p["w"]) for p in d["products"]]
    prods = [tuple([[Fr(x) for x in row] for row in M] for M in t) for t in prods]
    return Scheme(Path(rel).stem, d["m"], prods, rel)


def brent(S):
    """Return (number of equations, number violated) over Q."""
    m = S.m
    bad = 0
    total = 0
    for i, j, jj, l, ii, ll in product(range(3), range(2), range(2), range(m), range(3), range(m)):
        s = sum(u[i][j] * v[jj][l] * w[ii][ll] for u, v, w in S.P)
        total += 1
        if s != (1 if (i == ii and j == jj and l == ll) else 0):
            bad += 1
    return total, bad


def restrict(S, prod_idx, cols, name, source):
    """Restrict to a set of products and a set of columns (renumbered)."""
    prods = []
    for t in prod_idx:
        u, v, w = S.P[t]
        prods.append((u, [[row[c] for c in cols] for row in v], [[row[c] for c in cols] for row in w]))
    return Scheme(name, len(cols), prods, source)


def direct_sum(parts, name):
    m = sum(p.m for p in parts)
    prods = []
    blocks = []
    off = 0
    for p in parts:
        cols = tuple(range(off, off + p.m))
        blocks.append(cols)
        for u, v, w in p.P:
            vv = [[Fr(0)] * off + list(row) + [Fr(0)] * (m - off - p.m) for row in v]
            ww = [[Fr(0)] * off + list(row) + [Fr(0)] * (m - off - p.m) for row in w]
            prods.append((u, vv, ww))
        off += p.m
    return Scheme(name, m, prods, " + ".join(p.name for p in parts), blocks)


def basis_change(S, Pm, Qm, Rm, name):
    """(A,B) -> (P^-1 A Q, Q^-1 B R): u' = P^-T u Q^T, v' = Q^-T v R^T, w' = P w R^-1."""
    Pi, Qi, Ri = inverse(Pm), inverse(Qm), inverse(Rm)
    Pm = [list(map(Fr, r)) for r in Pm]
    Qm = [list(map(Fr, r)) for r in Qm]
    Rm = [list(map(Fr, r)) for r in Rm]
    prods = []
    for u, v, w in S.P:
        u2 = mmul(mmul(transpose(Pi), [list(r) for r in u]), transpose(Qm))
        v2 = mmul(mmul(transpose(Qi), [list(r) for r in v]), transpose(Rm))
        w2 = mmul(mmul(Pm, [list(r) for r in w]), Ri)
        prods.append((u2, v2, w2))
    return Scheme(name, S.m, prods, f"Basiswechsel von {S.name}")


def schoolbook(m):
    prods = []
    for i in range(3):
        for j in range(2):
            for l in range(m):
                u = [[int(a == i and b == j) for b in range(2)] for a in range(3)]
                v = [[int(a == j and b == l) for b in range(m)] for a in range(2)]
                w = [[int(a == i and b == l) for b in range(m)] for a in range(3)]
                prods.append((u, v, w))
    return Scheme(f"schul-{m}", m, prods, "Schulmethode, 6m Produkte")


def strassen_plus4():
    """<3,2,2> with 11 products: Strassen on rows 0,1 of A, schoolbook on row 2."""
    st = [  # (u, v, w) of the 2x2 example in verfahren/README.md, section 7
        ([[1, 0], [0, 1]], [[1, 0], [0, 1]], [[1, 0], [0, 1]]),
        ([[0, 0], [1, 1]], [[1, 0], [0, 0]], [[0, 0], [1, -1]]),
        ([[1, 0], [0, 0]], [[0, 1], [0, -1]], [[0, 1], [0, 1]]),
        ([[0, 0], [0, 1]], [[-1, 0], [1, 0]], [[1, 0], [1, 0]]),
        ([[1, 1], [0, 0]], [[0, 0], [0, 1]], [[-1, 1], [0, 0]]),
        ([[-1, 0], [1, 0]], [[1, 1], [0, 0]], [[0, 0], [0, 1]]),
        ([[0, 1], [0, -1]], [[0, 0], [1, 1]], [[1, 0], [0, 0]]),
    ]
    prods = [(u + [[0, 0]], v, w + [[0, 0]]) for u, v, w in st]
    for j in range(2):
        for l in range(2):
            u = [[0, 0], [0, 0], [int(b == j) for b in range(2)]]
            v = [[int(a == j and b == l) for b in range(2)] for a in range(2)]
            w = [[0, 0], [0, 0], [int(b == l) for b in range(2)]]
            prods.append((u, v, w))
    return Scheme("strassen+4", 2, prods, "Strassen (README 7) auf Zeilen 0,1 plus 4 Schulprodukte")


def dual_basis_321():
    """<3,2,1> with 6 products whose alpha are a dual basis of rank-one matrices.

    v_t = y_t, w_t = x_t, u_t = dual basis of X_t = x_t y_t^T under the trace
    pairing.  Fixed choice of x_t, y_t; Delta_A is computed, not assumed.
    """
    xs = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), (0, 1, 0), (1, 1, 1)]
    ys = [(1, 0), (1, 0), (1, 0), (0, 1), (0, 1), (1, 1)]
    X = [[x[i] * y[j] for i in range(3) for j in range(2)] for x, y in zip(xs, ys)]
    # rows of X are the vectors X_t in K^6; dual basis U with U X^T = I
    U = inverse(X)  # dual vector t is column t of X^-1
    prods = []
    for t in range(6):
        ut = [[U[i * 2 + j][t] for j in range(2)] for i in range(3)]
        vt = [[Fr(ys[t][0])], [Fr(ys[t][1])]]
        wt = [[Fr(xs[t][0])], [Fr(xs[t][1])], [Fr(xs[t][2])]]
        prods.append((ut, vt, wt))
    return Scheme("dual-321", 1, prods, "duale Basis zu sechs Rang-eins-Matrizen")


# ---------------------------------------------------------------------------
# analysis of one scheme
# ---------------------------------------------------------------------------


def int_rows(M):
    return [primitive(r) for r in M if any(r)]


class Analysis:
    def __init__(self, S):
        self.S = S
        m = S.m
        self.rkA, self.rkB, self.rkC = [], [], []
        self.V, self.W = [], []
        self.a, self.b = [], []  # rank-one factors alpha = a b^T (None for rank 2)
        for u, v, w in S.P:
            ra = frank(u)
            self.rkA.append(ra)
            self.rkB.append(frank(v))
            self.rkC.append(frank(w))
            self.V.append(rr(int_rows(v)))
            self.W.append(rr(int_rows(w)))
            if ra == 1:
                col = next(c for c in range(2) if any(u[i][c] for i in range(3)))
                a = [u[i][col] for i in range(3)]
                piv = next(i for i in range(3) if a[i])
                b = [u[piv][j] / a[piv] for j in range(2)]
                assert all(u[i][j] == a[i] * b[j] for i in range(3) for j in range(2))
                self.a.append(a)
                self.b.append(b)
            else:
                self.a.append(None)
                self.b.append(None)
        self.Y = [t for t in range(S.r) if self.rkA[t] == 1]
        self.Om = [t for t in range(S.r) if self.rkA[t] == 2]
        self.dA = sum(self.rkA) - 6 * m
        self.dB = sum(self.rkB) - 6 * m
        self.dC = sum(self.rkC) - 6 * m
        self._contracted()
        self._cacheA = {}
        self._cacheB = {}

    # --- cross identities and Gram matrix --------------------------------
    def cross_identity(self):
        """Count ordered pairs (t,s) violating alpha_t beta_s gamma_t alpha_s = delta alpha_t."""
        bad = 0
        for t, (ut, vt, wt) in enumerate(self.S.P):
            gt = transpose(wt)
            for s, (us, vs, ws) in enumerate(self.S.P):
                M = mmul(mmul(mmul([list(r) for r in ut], [list(r) for r in vs]), gt),
                         [list(r) for r in us])
                target = [list(r) if s == t else [Fr(0)] * 2 for r in ut]
                if M != target:
                    bad += 1
        return bad

    def gram(self):
        """Gamma_ts = R_t^T beta_s gamma_t L_s; return (N, idempotent?, rank Gamma, rank(I-Gamma))."""
        L, R = [], []
        for t, (u, v, w) in enumerate(self.S.P):
            if self.rkA[t] == 2:
                L.append([list(r) for r in u])
                R.append([[Fr(1), Fr(0)], [Fr(0), Fr(1)]])
            else:
                L.append([[x] for x in self.a[t]])
                R.append([[x] for x in self.b[t]])
        idx = [(t, z) for t in range(self.S.r) for z in range(len(L[t][0]))]
        N = len(idx)
        blocks = {}
        for t in range(self.S.r):
            RtT = transpose(R[t])
            gt = transpose([list(r) for r in self.S.P[t][2]])
            for s in range(self.S.r):
                vs = [list(r) for r in self.S.P[s][1]]
                blocks[t, s] = mmul(mmul(mmul(RtT, vs), gt), L[s])
        G = [[blocks[t, s][z][y] for (s, y) in idx] for (t, z) in idx]
        G2 = mmul(G, G)
        idem = G2 == G
        IG = [[(Fr(1) if i == j else Fr(0)) - G[i][j] for j in range(N)] for i in range(N)]
        return N, idem, frank(G), frank(IG)

    # --- contracted vectors ----------------------------------------------
    def _contracted(self):
        """Contracted input/output vectors from (4.1).

        Y term:  x_t = b_t^T beta_t in V_t,  y_t = gamma_t a_t in W_t.
        Omega:   rows of beta_t (= V_t) and columns of gamma_t alpha_t in W_t.
        """
        self.X, self.Yc = [], []
        for t, (u, v, w) in enumerate(self.S.P):
            g = transpose([list(r) for r in w])
            if self.rkA[t] == 1:
                x = [sum(self.b[t][j] * v[j][l] for j in range(2)) for l in range(self.S.m)]
                y = [sum(g[l][i] * self.a[t][i] for i in range(3)) for l in range(self.S.m)]
                self.X.append(rr(int_rows([x])))
                self.Yc.append(rr(int_rows([y])))
            else:
                ga = mmul(g, [list(r) for r in u])  # m x 2
                self.X.append(rr(int_rows([list(r) for r in v])))
                self.Yc.append(rr(int_rows(transpose(ga))))

    # --- kill sets --------------------------------------------------------
    def killA(self, Vs, supp=None):
        supp = supp or self.V
        key = (Vs, id(supp))
        if key not in self._cacheA:
            self._cacheA[key] = frozenset(t for t in range(self.S.r) if contains(Vs, supp[t]))
        return self._cacheA[key]

    def killB(self, Ws, supp=None):
        supp = supp or self.W
        key = (Ws, id(supp))
        if key not in self._cacheB:
            self._cacheB[key] = frozenset(t for t in range(self.S.r) if contains(Ws, supp[t]))
        return self._cacheB[key]

    def best_split(self, G, Vsupp=None, Wsupp=None):
        """Exact min kappa(I,J) over I u J = G, using the direct-sum blocks.

        For a direct sum the pairing of V = V_1 + V_2 with W = W_1 + W_2 is
        block diagonal (disjoint coordinate sets), so a, b, p, kappa and the
        hull are additive over the blocks.  Each block part is solved exactly
        by _best_split_part and cached.
        """
        Vsupp = Vsupp or self.V
        Wsupp = Wsupp or self.W
        if not hasattr(self, "_blk"):
            self._blk = {}
            for cols in self.blocks():
                for t in range(self.S.r):
                    if support(self.V[t]) | support(self.W[t]) <= set(cols):
                        self._blk[t] = cols
            self._split_cache = {}
        parts = {}
        for t in G:
            parts.setdefault(self._blk.get(t), []).append(t)
        res = []
        for part in parts.values():
            key = (frozenset(part), id(Vsupp), id(Wsupp))
            if key not in self._split_cache:
                self._split_cache[key] = self._best_split_part(part, Vsupp, Wsupp)
            res.append(self._split_cache[key])
        if len(res) == 1:
            return res[0]
        Vs = rr([x for b in res for x in b["V"]])
        Ws = rr([x for b in res for x in b["W"]])
        out = {k: sum(b[k] for b in res) for k in ("a", "b", "p", "kappa")}
        assert out["kappa"] == kappa(Vs, Ws)
        out["hull"] = (len(self.killA(Vs, Vsupp) | self.killB(Ws, Wsupp))
                       if Vsupp is self.V else None)
        out["I"] = sorted(t for b in res for t in b["I"])
        out["J"] = sorted(t for b in res for t in b["J"])
        out["V"], out["W"] = Vs, Ws
        return out

    def _best_split_part(self, G, Vsupp=None, Wsupp=None):
        """Exact min kappa(I,J) over I u J = G (I,J subsets of G).

        Enumerates every span V = sum_{t in I} V_t (closure of G's input
        supports, pruned by dim V <= current best), takes J = G minus the
        members of G with V_t in V, W = sum_{t in J} W_t.  This is exhaustive
        because kappa is monotone in V and in W.  Ties: larger hull.
        Returns dict with a, b, p, kappa, hull, I, J.
        """
        Vsupp = Vsupp or self.V
        Wsupp = Wsupp or self.W
        G = sorted(G)
        best = None

        def consider(Vs):
            nonlocal best
            inI = [t for t in G if contains(Vs, Vsupp[t])]
            J = [t for t in G if t not in inI]
            Ws = rr([x for t in J for x in Wsupp[t]])
            p = pairing_rank(Vs, Ws)
            k = len(Vs) + len(Ws) - p
            if best is not None and k > best["kappa"]:
                return
            hull = len(self.killA(Vs, Vsupp) | self.killB(Ws, Wsupp)) if Vsupp is self.V else None
            cand = {"a": len(Vs), "b": len(Ws), "p": p, "kappa": k, "hull": hull,
                    "I": inI, "J": J, "V": Vs, "W": Ws}
            if best is None or k < best["kappa"] or (
                    k == best["kappa"] and hull is not None and hull > best["hull"]):
                best = cand

        consider(())
        seen = {(): True}
        frontier = [()]
        while frontier:
            nxt = []
            for Sp in frontier:
                for t in G:
                    if contains(Sp, Vsupp[t]):
                        continue
                    N = rr(list(Sp) + list(Vsupp[t]))
                    if N in seen or len(N) > best["kappa"]:
                        continue
                    seen[N] = True
                    consider(N)
                    nxt.append(N)
            frontier = nxt
        return best

    # --- natural groups ---------------------------------------------------
    def groups(self):
        out = []
        fib = {}
        for t in self.Y:
            fib.setdefault(primitive(self.a[t]), []).append(t)
        for pt in sorted(fib):
            out.append(("Y" + "".join("%+d" % x for x in pt).replace("+", ""), "Y", tuple(fib[pt])))
        for t in self.Om:
            out.append((f"O{t+1}", "O", (t,)))
        # lines shared by at least two products: same 1-dim V_t, same 1-dim W_t
        for kind, supp in (("V", self.V), ("W", self.W)):
            lines = {}
            for t in range(self.S.r):
                if len(supp[t]) == 1:
                    lines.setdefault(supp[t], []).append(t)
            for j, (ln, mem) in enumerate(sorted(lines.items())):
                if len(mem) >= 2:
                    out.append((f"{kind}{j+1}", kind, tuple(mem)))
        for cols in self.blocks():
            mem = tuple(t for t in range(self.S.r)
                        if support(self.V[t]) | support(self.W[t]) <= set(cols))
            out.append((f"B{cols[0]}-{cols[-1]}", "B", mem))
        return out

    def blocks(self):
        """Coordinate blocks of a direct sum: connected components of the columns,
        two columns linked when one product uses both (in V_t or W_t).
        Returns [] when there is only one component."""
        parent = list(range(self.S.m))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for t in range(self.S.r):
            cols = sorted(support(self.V[t]) | support(self.W[t]))
            for c in cols[1:]:
                parent[find(c)] = find(cols[0])
        comp = {}
        for c in range(self.S.m):
            comp.setdefault(find(c), []).append(c)
        comps = sorted(tuple(v) for v in comp.values())
        return comps if len(comps) > 1 else []


# ---------------------------------------------------------------------------
# exact maximum M_k (port of Appendix A of erkundung/chatgpt-kompression.md)
# ---------------------------------------------------------------------------


def flats(A, K, r):
    """All spans of sums of the given spaces with dim <= K, with kill masks."""
    buckets = [dict() for _ in range(K + 1)]
    buckets[0][()] = ()
    G = list(dict.fromkeys(A))
    for j in range(K):
        for B in list(buckets[j].values()):
            for C in G:
                D = rr(list(B) + list(C))
                if j < len(D) <= K:
                    buckets[len(D)][D] = D
    out = []
    for bucket in buckets:
        lst = []
        for B in bucket.values():
            mask = 0
            n = 0
            for i, C in enumerate(A):
                if len(C) <= len(B) and rank_int(list(B) + list(C)) == len(B):
                    mask |= 1 << i
                    n += 1
            lst.append((B, mask, n))
        out.append(lst)
    return out


def exact_M(an, K, Vsupp=None, Wsupp=None):
    F = flats(Vsupp or an.V, K, an.S.r)
    G = flats(Wsupp or an.W, K, an.S.r)
    res = []
    for k in range(1, K + 1):
        A = sorted([x for lst in F[:k + 1] for x in lst], key=lambda x: -x[2])
        B = sorted([x for lst in G[:k + 1] for x in lst], key=lambda x: -x[2])
        best, win = -1, None
        for xB, xm, xn in A:
            if xn + B[0][2] <= best:
                break
            for yB, ym, yn in B:
                if xn + yn <= best:
                    break
                n = bin(xm | ym).count("1")
                if n <= best:
                    continue
                a, b = len(xB), len(yB)
                if a + b > k and pairing_rank(xB, yB) < a + b - k:
                    continue
                best = n
                win = (xB, yB, [i + 1 for i in range(an.S.r) if (xm | ym) >> i & 1])
        res.append((k, best, win))
    return [len(l) for l in F], [len(l) for l in G], res


# ---------------------------------------------------------------------------
# output
# ---------------------------------------------------------------------------


def support(B):
    return {i for r in B for i, x in enumerate(r) if x}


def fmt_space(B):
    return "<" + ";".join(",".join(str(x) for x in r) for r in B) + ">" if B else "0"


def run(S, kind, do_M=True, union_depth=3):
    an = Analysis(S)
    m = S.m
    tot, bad = brent(S)
    print(f"=== {S.name}  [{kind}]  m={m} r={S.r}  Quelle: {S.source}")
    print(f"Brent: {tot} Gleichungen, verletzt {bad}")
    if bad:
        print("  -> nicht exakt, ausgeschlossen")
        return None
    print(f"|Y|={len(an.Y)} |Omega|={len(an.Om)}  Delta_A={an.dA} Delta_B={an.dB} Delta_C={an.dC}"
          f"  5m-r={5*m-S.r}")
    N, idem, rG, rIG = an.gram()
    print(f"Gram: N={N} idempotent={idem} rk Gamma={rG} rk(I-Gamma)={rIG}")
    ci = an.cross_identity()
    print(f"(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare {ci} von {S.r**2}")
    exV = sum(len(an.V[t]) - len(an.X[t]) for t in range(S.r))
    exW = sum(len(an.W[t]) - len(an.Yc[t]) for t in range(S.r))
    print(f"Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)={exV}, "
          f"Ausgabe sum(dim W_t - dim Y_t)={exW}")
    per = {}
    for t in range(S.r):
        key = ("Y" if an.rkA[t] == 1 else "O", len(an.V[t]) - len(an.X[t]), len(an.W[t]) - len(an.Yc[t]))
        per[key] = per.get(key, 0) + 1
    print("Termprofil (Typ, eV, eW): Anzahl  " + "  ".join(
        f"{k[0]},{k[1]},{k[2]}:{v}" for k, v in sorted(per.items())))
    groups = an.groups()
    sizes = {}
    for lab, kd, mem in groups:
        sizes.setdefault(kd, []).append(len(mem))
    print("Gruppen: " + "  ".join(f"{kd}: {len(v)} (Groessen {sorted(v)})" for kd, v in sizes.items()))
    print("Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c"
          " | voll: dimV dimW eV eW")
    rows = []
    for lab, kd, mem in groups:
        bs = an.best_split(mem)
        bc = an.best_split(mem, an.X, an.Yc)
        Vg = rr([x for t in mem for x in an.V[t]])
        Wg = rr([x for t in mem for x in an.W[t]])
        Xg = rr([x for t in mem for x in an.X[t]])
        Yg = rr([x for t in mem for x in an.Yc[t]])
        pc = pairing_rank(Xg, Yg)
        n = len(mem)
        rows.append((lab, kd, n, bs))
        print(f"  {lab:12s} {n:3d} {bs['a']} {bs['b']} {bs['p']} k={bs['kappa']} "
              f"{n-5*bs['kappa']:+d} H={bs['hull']} {bs['hull']-5*bs['kappa']:+d} | "
              f"{len(Xg)} {len(Yg)} {pc} k_c={bc['kappa']} | {len(Vg)} {len(Wg)} "
              f"{len(Vg)-len(Xg)} {len(Wg)-len(Yg)}  I={[t+1 for t in bs['I']]} J={[t+1 for t in bs['J']]}")
    # unions of 2 and 3 groups
    stats = {}
    allrows = []
    seen = {frozenset(mem) for _, _, mem in groups}
    dup = 0
    for depth in range(2, union_depth + 1):
        for combo in combinations(range(len(groups)), depth):
            mem = frozenset(t for g in combo for t in groups[g][2])
            if mem in seen:
                dup += 1
                continue
            seen.add(mem)
            labs = "+".join(groups[g][0] for g in combo)
            kinds = "".join(sorted(groups[g][1] for g in combo))
            bs = an.best_split(mem)
            n = len(mem)
            ex = n - 5 * bs["kappa"]
            hx = bs["hull"] - 5 * bs["kappa"]
            allrows.append((depth, labs, kinds, n, bs, ex, hx))
            st = stats.setdefault((depth, kinds), [0, None, None, 0, None, 0])
            st[0] += 1
            st[1] = ex if st[1] is None else max(st[1], ex)
            st[2] = ex if st[2] is None else min(st[2], ex)
            st[3] += ex >= 0
            if bs["kappa"] <= m - 3:
                st[4] = hx if st[4] is None else max(st[4], hx)
                st[5] += hx >= 0
    print(f"Vereinigungen von 2 bis {union_depth} Gruppen: {len(allrows)} verschiedene Mitgliedermengen, "
          f"{dup} doppelte uebersprungen")
    print("Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0;"
          " bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0")
    for key in sorted(stats):
        c, mx, mn, ok, hmx, hok = stats[key]
        hs = "-" if hmx is None else f"{hmx:+d}"
        print(f"  {key[0]} {key[1]:4s}: {c:5d}  max {mx:+d}  min {mn:+d}  >=0: {ok}   Huelle max {hs} >=0: {hok}")
    allrates = [(n / bs["kappa"] if bs["kappa"] else None, lab, n, bs["kappa"])
                for lab, kd, n, bs in rows] + \
               [(n / bs["kappa"] if bs["kappa"] else None, labs, n, bs["kappa"])
                for _, labs, _, n, bs, _, _ in allrows]
    rated = [x for x in allrates if x[0] is not None]
    if rated:
        hi = max(rated, key=lambda x: x[0])
        lo = min(rated, key=lambda x: x[0])
        print(f"Gruppenrate |IuJ|/kappa: beste {hi[2]}/{hi[3]} ({hi[1]}), schlechteste {lo[2]}/{lo[3]} ({lo[1]})")
    show = allrows if FULL else [x for x in allrows if x[5] >= 0]
    print(("Alle" if FULL else "Guenstige (|IuJ|-5k>=0)") +
          f" Vereinigungen: {len(show)} Zeilen")
    for depth, labs, kinds, n, bs, ex, hx in show:
        print(f"  {labs:30s} {n:3d} {bs['a']} {bs['b']} {bs['p']} k={bs['kappa']} {ex:+d} "
              f"H={bs['hull']} {hx:+d}")
    Mres = None
    if do_M and 4 <= m <= 8:
        K = m - 3
        fV, fW, res = exact_M(an, K)
        _, _, resc = exact_M(an, K, an.X, an.Yc)
        print(f"M_k exakt (k=1..{K}): flatV={fV} flatW={fW}")
        blocks = an.blocks()
        for k, best, win in res:
            Vb, Wb, kill = win
            ks = {t - 1 for t in kill}
            nI = len(an.killA(Vb))
            nJ = len(an.killB(Wb))
            nO = sum(1 for t in ks if an.rkA[t] == 2)
            ex = sum(len(an.W[t]) - len(an.Yc[t]) for t in ks)
            bl = [c for c in blocks if all(support(an.V[t]) | support(an.W[t]) <= set(c) for t in ks)]
            print(f"  k={k}: M_k={best} (5k={5*k}, {best-5*k:+d})  V={fmt_space(Vb)}  W={fmt_space(Wb)}  "
                  f"getoetet={kill}")
            isblock = any(len(c) == k for c in bl)
            print(f"        |A(V)|={nI} |B(W)|={nJ} Omega={nO} Y={len(ks)-nO} "
                  f"sum eW={ex} Block={'ja' if isblock else 'nein'}")
        Mres = []
        for (k, best, win) in res:
            ks = {t - 1 for t in win[2]}
            bl = [c for c in blocks if all(support(an.V[t]) | support(an.W[t]) <= set(c) for t in ks)]
            Mres.append((k, best, any(len(c) == k for c in bl)))
        print("M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: " +
              "  ".join(f"k={k}: {best} ({best-5*k:+d})" for k, best, _ in resc))
        Mres = [(k, b, isb, bc) for (k, b, isb), (_, bc, _) in zip(Mres, resc)]
    print()
    return an, rows, allrows, Mres


def main():
    sch = {}
    files = [
        ("verfahren/3x2x5-r25-hk71.json", "Datei"),
        ("verfahren/3x2x6-r30-hk71.json", "Datei"),
        ("verfahren/3x2x7-r35-hk71.json", "Datei"),
        ("verfahren/3x2x8-r40-hk71.json", "Datei"),
        ("versuche/s4-spurB-r4/daten/3x2x5-r25-s422e.json", "Datei, Flip-Suche"),
        ("versuche/s4-spurB-r4/daten/3x2x7-r35-s422a.json", "Datei, Flip-Suche"),
        ("versuche/s4-spurB-r3/daten/3x2x5-r25-nf-hk71.json", "Datei, Basiswechsel"),
        ("versuche/s4-spurB-r3/daten/3x2x7-r35-nf-hk71.json", "Datei, Basiswechsel"),
        ("erkundung/char2-fallA/suche/hk45.json", "Datei, direkte Summe"),
        ("erkundung/char2-fallA/suche/hk45_perturbed.json", "Datei, gestoert"),
        ("pruefer/abgleich/faelle/naiv-3x2x5/3x2x5-r30-naiv.json", "Datei, Schulmethode"),
    ]
    for rel, kind in files:
        S = load_json(rel)
        S.kind = kind
        sch[S.name if "perturbed" not in rel else S.name + "-gestoert"] = S
    hk6 = sch["3x2x6-r30-hk71"]
    hk3 = restrict(hk6, range(15), (0, 1, 2), "hk3", "3x2x6-r30-hk71, Produkte 1-15, Spalten 0-2")
    st = strassen_plus4()
    sb1 = schoolbook(1)
    du = dual_basis_321()
    hk5 = sch["3x2x5-r25-hk71"]
    hk7 = sch["3x2x7-r35-hk71"]
    s422e = sch["3x2x5-r25-s422e"]
    s422a = sch["3x2x7-r35-s422a"]
    built = [
        (hk3, "Block"),
        (st, "Block"),
        (sb1, "Block"),
        (du, "Block, Delta_A>0"),
        (direct_sum([hk3, st], "hk3+st"), "Summe"),
        (direct_sum([st, st], "st+st"), "Summe"),
        (direct_sum([hk3, sb1], "hk3+sb1"), "Summe"),
        (direct_sum([hk5, hk3], "hk5+hk3"), "Summe"),
        (direct_sum([s422e, hk3], "s422e+hk3"), "Summe"),
        (direct_sum([hk5, sb1], "hk5+sb1"), "Summe"),
        (direct_sum([hk5, du], "hk5+dual"), "Summe, Delta_A>0"),
        (direct_sum([hk3, du], "hk3+dual"), "Summe, Delta_A>0"),
        (schoolbook(8), "Schulmethode"),
        (direct_sum([hk5, hk5], "hk5+hk5"), "Summe"),
        (direct_sum([hk5, s422e], "hk5+s422e"), "Summe"),
        (direct_sum([hk7, hk3], "hk7+hk3"), "Summe"),
        (direct_sum([s422a, hk3], "s422a+hk3"), "Summe, Delta_A>0"),
        (basis_change(hk5, [[1, 1, 0], [0, 1, 1], [1, 1, 2]], [[2, 1], [1, 1]],
                      [[2, 3, 1, 0, 0], [1, 3, 1, 0, 0], [0, 2, 2, 1, 0], [1, 0, 1, 2, 1], [1, 0, 0, 1, 1]],
                      "hk5-bw"), "Basiswechsel"),
        (basis_change(s422e, [[1, 0, 1], [1, 1, 1], [0, 1, 2]], [[1, 1], [0, 1]],
                      [[1, 1, 0, 0, 0], [0, 1, 1, 0, 0], [0, 0, 1, 1, 0], [0, 0, 0, 1, 1], [1, 0, 0, 0, 1]],
                      "s422e-bw"), "Basiswechsel"),
    ]
    order = [(S, S.kind) for S in sch.values()] + built
    summary = []
    collected = []
    for S, kind in order:
        out = run(S, kind)
        if out is None:
            summary.append((S.name, kind, S.m, S.r, None))
            continue
        an, rows, allrows, Mres = out
        summary.append((S.name, kind, S.m, S.r, an))
        collected.append((S, kind, an, rows, allrows, Mres))
    print("=== Uebersicht")
    print("Name | Art | m | r | Delta_A Delta_B Delta_C | |Y| |Omega|")
    for name, kind, m, r, an in summary:
        if an is None:
            print(f"  {name} | {kind} | {m} | {r} | nicht exakt")
        else:
            print(f"  {name} | {kind} | {m} | {r} | {an.dA} {an.dB} {an.dC} | {len(an.Y)} {len(an.Om)}")


    patterns(collected)


def patterns(collected):
    """Checks of the three conjectures over every exact scheme analysed above."""
    print()
    print("=== Musterpruefung")

    def cls(S, an):
        if an.dA > 0:
            return "D+"           # Delta_A > 0
        return "D0opt" if S.r == 5 * S.m else "D0sub"
    # (V1) Delta_A = 0  =>  Delta_B = 0
    c = {}
    for S, kind, an, rows, allrows, Mres in collected:
        key = (cls(S, an), an.dB == 0)
        c[key] = c.get(key, 0) + 1
    print("(V1) Klasse, Delta_B=0: Anzahl  " + "  ".join(f"{k[0]},{k[1]}:{v}" for k, v in sorted(c.items())))
    # (V2) Delta_A = 0, r = 5m: every Y-term has dim V_t = 1 and every input line
    #      carries exactly two Y-terms (and no Omega-term has a 1-dim V_t)
    c = {}
    for S, kind, an, rows, allrows, Mres in collected:
        lines = {}
        ok = all(len(an.V[t]) == 1 for t in an.Y)
        for t in an.Y:
            lines.setdefault(an.V[t], []).append(t)
        ok = ok and all(len(v) == 2 for v in lines.values()) and len(lines) == 2 * S.m
        # the two terms on a line: same point a?  (recorded, not part of V2)
        same_a = all(primitive(an.a[v[0]]) == primitive(an.a[v[1]]) for v in lines.values() if len(v) == 2)
        key = (cls(S, an), ok, same_a)
        c[key] = c.get(key, 0) + 1
        print(f"  {S.name}: Klasse {cls(S, an)}, Linien {len(lines)}, Linienbelegung "
              f"{sorted(len(v) for v in lines.values())[:1]}..{sorted(len(v) for v in lines.values())[-1:]}, "
              f"V2 {'ja' if ok else 'nein'}, Paare mit gleichem Punkt a: {'ja' if same_a else 'nein'}")
    print("(V2) Klasse, V2 erfuellt, gleicher Punkt: Anzahl  " +
          "  ".join(f"{k[0]},{k[1]},{k[2]}:{v}" for k, v in sorted(c.items())))
    # (V3) Delta_A = 0, r = 5m, 4 <= m <= 8: M_k = 5k exactly at block widths, else 5k-1
    c = {}
    cc = {}
    for S, kind, an, rows, allrows, Mres in collected:
        if not Mres:
            continue
        for k, best, isb, bc in Mres:
            key = (cls(S, an), "Block" if isb else "kein Block", best - 5 * k)
            c[key] = c.get(key, 0) + 1
            key2 = (cls(S, an), "Block" if isb else "kein Block", bc - 5 * k)
            cc[key2] = cc.get(key2, 0) + 1
    print("(V3) Klasse, Zeuge, M_k-5k: Anzahl  " + "  ".join(f"{k[0]},{k[1]},{k[2]:+d}:{v}" for k, v in sorted(c.items())))
    print("     dasselbe mit kontrahierten Traegern:  " +
          "  ".join(f"{k[0]},{k[1]},{k[2]:+d}:{v}" for k, v in sorted(cc.items())))
    # rates over natural groups and unions
    for klass in ("D0opt", "D0sub", "D+"):
        best = worst = None
        bestnb = None
        for S, kind, an, rows, allrows, Mres in collected:
            if cls(S, an) != klass:
                continue
            items = [(lab, n, bs) for lab, kd, n, bs in rows] + \
                    [(labs, n, bs) for _, labs, _, n, bs, _, _ in allrows]
            for lab, n, bs in items:
                if not bs["kappa"] or bs["kappa"] > S.m - 3:
                    continue
                q = Fr(n, bs["kappa"])
                rec = (q, n, bs["kappa"], S.name, lab)
                if best is None or q > best[0]:
                    best = rec
                if worst is None or q < worst[0]:
                    worst = rec
                if not any(part.startswith("B") for part in lab.split("+")):
                    if bestnb is None or q > bestnb[0]:
                        bestnb = rec
        if best:
            print(f"Rate |IuJ|/kappa bei kappa<=m-3, Klasse {klass}: beste {best[1]}/{best[2]} ({best[3]} {best[4]}), "
                  f"beste ohne Blockgruppe {bestnb[1]}/{bestnb[2]} ({bestnb[3]} {bestnb[4]}), "
                  f"schlechteste {worst[1]}/{worst[2]} ({worst[3]} {worst[4]})")


if __name__ == "__main__":
    main()

