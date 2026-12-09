"""Incidences of the rank-one terms with the kernel spaces at exact <3,2,m> schemes.

Outside the stages, unchecked, no status.

Call from the repository root:
    python3 -I -B erkundung/steigung-fuenf/claudecode-hk-inzidenzen.py          # summary
    python3 -I -B erkundung/steigung-fuenf/claudecode-hk-inzidenzen.py --voll   # plus per-term tables

Data: every scheme of erkundung/claudecode-traeger-deltaA0.py (files and the
schemes built there), loaded through that module, plus "<name>-b2": a scheme
after the basis change c_s := c_s + c_t inside one frame group (same x, same y,
B points and B lines different), the rational analogue of
erkundung/steigung-fuenf/opus-gegenlesung-rang-zwei-spalten.md section 2.2.
It is tried at HK5, s422e, HK6, HK7, HK8 and hk5+hk5; a line starting with "#"
reports a scheme without such a pair.  Also printed per kernel index u:
n_u = number of rank-one terms s with M_{s,u} != 0.

Conventions (Begleitdatei section 2, Fable section 5): A_t = alpha_t = u (3x2),
B_t = beta_t = v (2xm), C_t = gamma_t = w^T (mx3).  Omega = terms with rk A = 2.
A rank-one term s has A_s = x_s y_s (x_s column in K^3, y_s row in K^{1x2}).
M_{s,u} = B_u C_s A_u (2x2).

Quantities (task erkundung/steigung-fuenf/auftrag-claudecode-hk-inzidenzen.md):
  I_A(s) = {u in Omega : x_s in im A_u}
  I_B(s) = {u in Omega : rowspace B_s in rowspace B_u}
  I_M(s) = {u in Omega : M_{s,u} != 0}
  label (i,k) of a term with rk B_s = 1, B_s = u_s b_s^T: i = [y_s], k = the used
  point y_k with y_k u_s = 0 (B point [u_s] = [w_k]).
  pi_(i,k)(N) = sum_{s labelled (i,k)} tr(C_s N) g_s, g_s = (y_s u_s) x_s b_s^T,
  on X = {N in K^{3xm} : tr(C_t N) = 0 for t in Omega}.
  (L_u): sum_s (y_s phi x_s) tr(psi B_s) M_{s,u} = QP - tr(P) tr(Q) I, P = phi A_u, Q = B_u psi.
  Cancellation A: phi = eta nu_u, nu_u A_u = 0; as a tensor identity in (eta, psi):
      sum_{s not in I_A(u)} (nu_u x_s) y_s (x) B_s (x) M_{s,u} = 0.
  Cancellation B: psi = kappa zeta, B_u kappa = 0; as a tensor identity in (phi, zeta, kappa):
      sum_{s not in I_B(u)} (x_s y_s) (x) (B_s K_u) (x) M_{s,u} = 0, K_u basis of ker B_u.
  The contributing terms of a cancellation are grouped by the connected components
  of the matroid of their vectors (fundamental circuits w.r.t. a greedy basis);
  a zero sum with all coefficients one splits along these components.

Only the standard library is used.  All arithmetic is exact (fractions.Fraction).
Random phi, psi: random.Random(20261209), integer entries in [-3, 3].
"""
import importlib.util
import random
import sys
import time
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FULL = "--voll" in sys.argv[1:]

_spec = importlib.util.spec_from_file_location("traeger", ROOT / "erkundung" / "claudecode-traeger-deltaA0.py")
T = importlib.util.module_from_spec(_spec)
_argv = sys.argv
sys.argv = [_argv[0]]
_spec.loader.exec_module(T)
sys.argv = _argv

# ---------------------------------------------------------------------------
# exact linear algebra over Q
# ---------------------------------------------------------------------------


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))]
            for i in range(len(A))]


def tp(A):
    return [list(r) for r in zip(*A)]


def rref(rows, ncols):
    """Reduced row echelon form; returns (rows, pivots)."""
    M = [list(map(Fr, r)) for r in rows]
    piv = []
    r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = 1 / M[r][c]
        M[r] = [x * inv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    return M[:r], piv


def rank(rows, ncols=None):
    if not rows:
        return 0
    return len(rref(rows, ncols or len(rows[0]))[1])


def null(rows, n):
    """Basis (rows) of {v in K^n : row . v = 0 for every row}."""
    if not rows:
        return [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
    R, piv = rref(rows, n)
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


def span_basis(rows, n):
    return rref(rows, n)[0] if rows else []


def in_span(B, v):
    if not any(v):
        return True
    if not B:
        return False
    return rank(B + [v]) == rank(B)


def cap(n, *spaces):
    """Intersection of subspaces given by row bases."""
    eqs = []
    for S in spaces:
        eqs += null(S, n) if S else [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
    return null(eqs, n)


def prim(v):
    return T.primitive(v)


def flat(M):
    return [x for r in M for x in r]


def iszero(M):
    return not any(any(r) for r in M)


# ---------------------------------------------------------------------------
# the data of one scheme
# ---------------------------------------------------------------------------


class Data:
    def __init__(self, S):
        self.S = S
        m = self.m = S.m
        self.A, self.B, self.C = [], [], []
        for u, v, w in S.P:
            self.A.append([list(r) for r in u])
            self.B.append([list(r) for r in v])
            self.C.append(tp([list(r) for r in w]))
        r = S.r
        self.rkA = [rank(a, 2) for a in self.A]
        self.rkB = [rank(b, m) for b in self.B]
        self.Om = [t for t in range(r) if self.rkA[t] == 2]
        self.Y = [t for t in range(r) if self.rkA[t] == 1]
        self.dA = sum(self.rkA) - 6 * m
        self.dB = sum(self.rkB) - 6 * m
        self.x, self.y = {}, {}
        for s in self.Y:
            a = self.A[s]
            col = next(c for c in range(2) if any(a[i][c] for i in range(3)))
            x = [a[i][col] for i in range(3)]
            piv = next(i for i in range(3) if x[i])
            y = [a[piv][j] / x[piv] for j in range(2)]
            assert all(a[i][j] == x[i] * y[j] for i in range(3) for j in range(2))
            self.x[s], self.y[s] = x, y
        # rank-one B factors B_s = u_s b_s^T
        self.ub = {}
        for s in self.Y:
            if self.rkB[s] != 1:
                continue
            b = self.B[s]
            row = next(j for j in range(2) if any(b[j]))
            bv = list(b[row])
            piv = next(l for l in range(m) if bv[l])
            uu = [b[j][piv] / bv[piv] for j in range(2)]
            assert all(b[j][l] == uu[j] * bv[l] for j in range(2) for l in range(m))
            self.ub[s] = (uu, bv)
        self.pts = sorted({prim(self.y[s]) for s in self.Y})
        self.rowB = {t: span_basis(self.B[t], m) for t in range(r)}
        self.M = {(s, u): mm(mm(self.B[u], self.C[s]), self.A[u]) for s in self.Y for u in self.Om}

    def block_violations(self):
        bad = 0
        for t in self.Om:
            for u in self.Om:
                M = mm(mm(self.B[u], self.C[t]), self.A[u])
                if M != [[Fr(int(t == u and i == j)) for j in range(2)] for i in range(2)]:
                    bad += 1
        return bad

    # --- step 2 -----------------------------------------------------------
    def incidences(self):
        IA, IB, IM = {}, {}, {}
        for s in self.Y:
            IA[s] = frozenset(u for u in self.Om if in_span(tp(self.A[u]), self.x[s]))
            IB[s] = frozenset(u for u in self.Om
                              if rank(self.rowB[u] + self.rowB[s], self.m) == len(self.rowB[u]))
            IM[s] = frozenset(u for u in self.Om if not iszero(self.M[s, u]))
        return IA, IB, IM

    # --- step 3 -----------------------------------------------------------
    def labels(self):
        """label (i,k) as point tuples; k = None if no used point kills u_s; 'B2' for rk B_s = 2."""
        lab = {}
        for s in self.Y:
            i = prim(self.y[s])
            if s not in self.ub:
                lab[s] = (i, "B2")
                continue
            uu = self.ub[s][0]
            ks = [k for k in self.pts if k[0] * uu[0] + k[1] * uu[1] == 0]
            lab[s] = (i, ks[0] if ks else None)
        return lab

    @staticmethod
    def wvec(p):
        return [Fr(-p[1]), Fr(p[0])]

    def eigen_checks(self, lab):
        """(pairs (s,u) checked, w_i eigenvector, w_k eigenvector, both = diagonal in (w_i, w_k))."""
        n = ei = ek = both = 0
        for s in self.Y:
            i, k = lab[s]
            wi = self.wvec(i)
            for u in self.Om:
                M = self.M[s, u]
                n += 1
                yi = [Fr(i[0]), Fr(i[1])]
                a = sum(yi[r] * sum(M[r][c] * wi[c] for c in range(2)) for r in range(2)) == 0
                b = False
                if isinstance(k, tuple):
                    wk = self.wvec(k)
                    yk = [Fr(k[0]), Fr(k[1])]
                    b = sum(yk[r] * sum(M[r][c] * wk[c] for c in range(2)) for r in range(2)) == 0
                ei += a
                ek += b
                both += a and b
        return n, ei, ek, both

    def X_basis(self):
        n = 3 * self.m
        eqs = [flat(tp(self.C[t])) for t in self.Om]  # tr(C N) = <C^T, N>
        return null(eqs, n)

    def g(self, s):
        uu, bv = self.ub[s]
        c = self.y[s][0] * uu[0] + self.y[s][1] * uu[1]
        return [c * self.x[s][a] * bv[l] for a in range(3) for l in range(self.m)]

    def pi_checks(self, lab):
        """Projector tests on X.  Returns a dict of results, or None if a label is not a point pair."""
        n = 3 * self.m
        if any(not isinstance(lab[s][1], tuple) or lab[s][1] == lab[s][0] for s in self.Y):
            return None
        Xb = self.X_basis()
        dX = len(Xb)
        CT = {s: flat(tp(self.C[s])) for s in self.Y}

        def apply(group, N):
            out = [Fr(0)] * n
            for s in group:
                c = sum(a * b for a, b in zip(CT[s], N))
                if c:
                    gs = self.g(s)
                    out = [o + c * z for o, z in zip(out, gs)]
            return out
        groups = {}
        for s in self.Y:
            groups.setdefault(lab[s], []).append(s)
        res = {"dimX": dX, "pairs": {}}
        # X_j and Y_ik from the frame columns c_s = u_s (x) g_s
        Xj = {}
        for j in self.pts:
            rows = []
            for s in self.Y:
                if prim(self.y[s]) == j:
                    continue
                uu = self.ub[s][0]
                if j[0] * uu[0] + j[1] * uu[1] != 0:
                    rows.append(self.g(s))
            Xj[j] = span_basis(rows, n)
        imgs = {}
        sumP = None
        Pmats = {}
        for i, k in combinations(self.pts, 2):
            gik, gki = groups.get((i, k), []), groups.get((k, i), [])
            Pik = [apply(gik, N) for N in Xb]
            Pki = [apply(gki, N) for N in Xb]
            Pmats[i, k] = Pik
            same = Pik == Pki
            inX = all(in_span(Xb, v) for v in Pik)
            # idempotent: P(P(N)) = P(N)
            idem = all(apply(gik, v) == v for v in Pik)
            img = span_basis(Pik, n)
            others = [Xj[j] for j in self.pts if j not in (i, k)]
            Yik = cap(n, *others) if others else Xb
            img_is_Y = rank(img + Yik, n) == len(img) == len(Yik) if (img or Yik) else True
            span_g_ik = span_basis([self.g(s) for s in gik], n)
            span_g_ki = span_basis([self.g(s) for s in gki], n)
            res["pairs"][(i, k)] = dict(n_ik=len(gik), n_ki=len(gki), same=same, inX=inX, idem=idem,
                                        dim_img=len(img), dim_Yik=len(Yik), img_is_Yik=img_is_Y,
                                        dim_g_ik=len(span_g_ik), dim_g_ki=len(span_g_ki))
            imgs[i, k] = img
            sumP = Pik if sumP is None else [[a + b for a, b in zip(r1, r2)] for r1, r2 in zip(sumP, Pik)]
        res["sum_is_id"] = sumP == [list(N) for N in Xb] if sumP is not None else False
        orth = True
        for e, f in combinations(list(Pmats), 2):
            gf = groups.get(f, [])
            if any(any(apply(gf, v)) for v in Pmats[e]):
                orth = False
        res["PePf_zero"] = orth
        res["unlabelled_groups"] = sorted(str(k) for k in groups if (k[0], k[1]) not in res["pairs"]
                                          and (k[1], k[0]) not in res["pairs"])
        return res

    # --- step 4 -----------------------------------------------------------
    def Lu_check(self, rng, trials=3):
        ok = bad = 0
        for u in self.Om:
            for _ in range(trials):
                phi = [[Fr(rng.randint(-3, 3)) for _ in range(3)] for _ in range(2)]
                psi = [[Fr(rng.randint(-3, 3)) for _ in range(2)] for _ in range(self.m)]
                P = mm(phi, self.A[u])
                Q = mm(self.B[u], psi)
                trP = P[0][0] + P[1][1]
                trQ = Q[0][0] + Q[1][1]
                QP = mm(Q, P)
                rhs = [[QP[a][b] - (trP * trQ if a == b else 0) for b in range(2)] for a in range(2)]
                lhs = [[Fr(0)] * 2 for _ in range(2)]
                for s in self.Y:
                    c1 = sum(self.y[s][a] * sum(phi[a][b] * self.x[s][b] for b in range(3)) for a in range(2))
                    pb = mm(psi, self.B[s])
                    c2 = sum(pb[a][a] for a in range(self.m))
                    c = c1 * c2
                    if c:
                        Ms = self.M[s, u]
                        lhs = [[lhs[a][b] + c * Ms[a][b] for b in range(2)] for a in range(2)]
                if lhs == rhs:
                    ok += 1
                else:
                    bad += 1
        return ok, bad

    def cancel_vectors(self, u, side):
        """Vectors of the contributing terms of cancellation A or B at kernel index u."""
        vecs = {}
        if side == "A":
            nu = null([list(r) for r in tp(self.A[u])], 3)  # nu A_u = 0  <=>  A_u^T nu^T = 0
            assert len(nu) == 1
            nu = nu[0]
            for s in self.Y:
                c = sum(a * b for a, b in zip(nu, self.x[s]))
                M = self.M[s, u]
                if c and not iszero(M):
                    v = [c * ya * bb * mm_ for ya in self.y[s] for bb in flat(self.B[s]) for mm_ in flat(M)]
                    vecs[s] = v
        else:
            K = null(self.B[u], self.m)  # rows kappa with B_u kappa = 0
            for s in self.Y:
                BK = [[sum(self.B[s][a][l] * kap[l] for l in range(self.m)) for kap in K] for a in range(2)]
                M = self.M[s, u]
                if any(any(r) for r in BK) and not iszero(M):
                    xy = flat(self.A[s])
                    v = [p * q * r for p in xy for q in flat(BK) for r in flat(M)]
                    vecs[s] = v
        return vecs

    @staticmethod
    def components(vecs):
        """Sum of vectors, and the connected components of their matroid."""
        idx = sorted(vecs)
        if not idx:
            return True, []
        n = len(vecs[idx[0]])
        tot = [sum(vecs[s][j] for s in idx) for j in range(n)]
        parent = {s: s for s in idx}

        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a
        basis = []
        for s in idx:
            if rank([vecs[b] for b in basis] + [vecs[s]], n) > len(basis):
                basis.append(s)
        Bm = [vecs[b] for b in basis]
        for s in idx:
            if s in basis:
                continue
            # solve sum_b c_b v_b = v_s
            cols = tp(Bm)  # n x |basis|
            aug = [cols[j] + [vecs[s][j]] for j in range(n)]
            R, piv = rref(aug, len(basis) + 1)
            coef = [Fr(0)] * len(basis)
            for row, pc in zip(R, piv):
                coef[pc] = row[-1]
            for b, c in zip(basis, coef):
                if c:
                    parent[find(b)] = find(s)
        comp = {}
        for s in idx:
            comp.setdefault(find(s), []).append(s)
        return not any(tot), sorted(comp.values(), key=lambda c: (len(c), c))


# ---------------------------------------------------------------------------
# schemes
# ---------------------------------------------------------------------------


def schemes():
    sch = {}
    files = [
        "verfahren/3x2x5-r25-hk71.json",
        "verfahren/3x2x6-r30-hk71.json",
        "verfahren/3x2x7-r35-hk71.json",
        "verfahren/3x2x8-r40-hk71.json",
        "versuche/s4-spurB-r4/daten/3x2x5-r25-s422e.json",
        "versuche/s4-spurB-r4/daten/3x2x7-r35-s422a.json",
        "versuche/s4-spurB-r3/daten/3x2x5-r25-nf-hk71.json",
        "versuche/s4-spurB-r3/daten/3x2x7-r35-nf-hk71.json",
        "erkundung/char2-fallA/suche/hk45.json",
        "pruefer/abgleich/faelle/naiv-3x2x5/3x2x5-r30-naiv.json",
    ]
    for rel in files:
        S = T.load_json(rel)
        sch[S.name] = S
    hk6 = sch["3x2x6-r30-hk71"]
    hk3 = T.restrict(hk6, range(15), (0, 1, 2), "hk3", "3x2x6-r30-hk71, products 1-15, columns 0-2")
    st = T.strassen_plus4()
    sb1 = T.schoolbook(1)
    du = T.dual_basis_321()
    hk5 = sch["3x2x5-r25-hk71"]
    hk7 = sch["3x2x7-r35-hk71"]
    s422e = sch["3x2x5-r25-s422e"]
    s422a = sch["3x2x7-r35-s422a"]
    built = [
        hk3, st, sb1, du,
        T.direct_sum([hk3, st], "hk3+st"),
        T.direct_sum([st, st], "st+st"),
        T.direct_sum([hk3, sb1], "hk3+sb1"),
        T.direct_sum([hk5, hk3], "hk5+hk3"),
        T.direct_sum([s422e, hk3], "s422e+hk3"),
        T.direct_sum([hk5, sb1], "hk5+sb1"),
        T.direct_sum([hk5, du], "hk5+dual"),
        T.direct_sum([hk3, du], "hk3+dual"),
        T.schoolbook(8),
        T.direct_sum([hk5, hk5], "hk5+hk5"),
        T.direct_sum([hk5, s422e], "hk5+s422e"),
        T.direct_sum([hk7, hk3], "hk7+hk3"),
        T.direct_sum([s422a, hk3], "s422a+hk3"),
        T.basis_change(hk5, [[1, 1, 0], [0, 1, 1], [1, 1, 2]], [[2, 1], [1, 1]],
                       [[2, 3, 1, 0, 0], [1, 3, 1, 0, 0], [0, 2, 2, 1, 0], [1, 0, 1, 2, 1], [1, 0, 0, 1, 1]],
                       "hk5-bw"),
        T.basis_change(s422e, [[1, 0, 1], [1, 1, 1], [0, 1, 2]], [[1, 1], [0, 1]],
                       [[1, 1, 0, 0, 0], [0, 1, 1, 0, 0], [0, 0, 1, 1, 0], [0, 0, 0, 1, 1], [1, 0, 0, 0, 1]],
                       "s422e-bw"),
    ]
    out = list(sch.values()) + built
    # basis change inside a frame group (Opus 2.2); HK5 first, then substitutes
    hk55 = [S for S in built if S.name == "hk5+hk5"][0]
    for base in (hk5, s422e, hk6, hk7, sch["3x2x8-r40-hk71"], hk55):
        mix = mixed(base)
        if mix is None:
            print(f"# {base.name}: kein Paar von Rahmentermen mit gleichem x, gleichem y und Rang zwei der Summe der B")
        else:
            out.append(mix)
    print()
    return out


def mixed(hk5):
    """Scheme with c_s := c_s + c_t for two frame terms with equal points x, y and
    independent B points and B lines (rational analogue of Opus 2.2).

    Terms (x y) (x) B_s (x) C_s + (x y) (x) B_t (x) C_t
      = (x y) (x) (B_s + B_t) (x) C_s + (x y) (x) B_t (x) (C_t - C_s).
    The first matching pair (in term order) is used."""
    D = Data(hk5)
    for s, t in combinations(D.Y, 2):
        if prim(D.x[s]) != prim(D.x[t]) or prim(D.y[s]) != prim(D.y[t]):
            continue
        if s not in D.ub or t not in D.ub:
            continue
        # write A_t = lam * A_s, absorb lam into B_t
        lam = next(D.A[t][i][j] / D.A[s][i][j] for i in range(3) for j in range(2) if D.A[s][i][j])
        Bt = [[lam * z for z in r] for r in D.B[t]]
        Bsum = [[a + b for a, b in zip(r1, r2)] for r1, r2 in zip(D.B[s], Bt)]
        if rank(Bsum, D.m) != 2:
            continue
        prods = []
        for q, (uq, vq, wq) in enumerate(hk5.P):
            if q == s:
                prods.append((uq, Bsum, wq))
            elif q == t:
                # A_t (x) B_t (x) C_t = A_s (x) (lam B_t) (x) C_t; new term A_s (x) lam B_t (x) (C_t - C_s)
                ws = hk5.P[s][2]
                prods.append((hk5.P[s][0], Bt, [[a - b for a, b in zip(r1, r2)] for r1, r2 in zip(wq, ws)]))
            else:
                prods.append((uq, vq, wq))
        S = T.Scheme(hk5.name + "-b2", hk5.m, prods, f"{hk5.name}, c_{s+1} := c_{s+1} + c_{t+1}")
        S.mix = (s + 1, t + 1)
        return S
    return None


# ---------------------------------------------------------------------------
# output
# ---------------------------------------------------------------------------


def ptxt(p):
    if p is None:
        return "-"
    if p == "B2":
        return "B2"
    return "(" + ",".join(str(z) for z in p) + ")"


def cls(D, S):
    if D.dA > 0:
        return "D+"
    return "D0opt" if S.r == 5 * S.m else "D0sub"


def run(S, rng, collect):
    tot, bad = T.brent(S)
    D = Data(S)
    k = cls(D, S)
    print(f"=== {S.name}  Klasse {k}  m={S.m} r={S.r}  l=|Omega|={len(D.Om)} |Y|={len(D.Y)}  "
          f"Delta_A={D.dA} Delta_B={D.dB}  Brent verletzt {bad} von {tot}")
    if getattr(S, "mix", None):
        print(f"    Basiswechsel im Rahmen: c_{S.mix[0]} := c_{S.mix[0]} + c_{S.mix[1]} (Produktnummern ab 1)")
    if bad:
        print("    nicht exakt, uebersprungen\n")
        return
    print(f"    benutzte y-Punkte: {' '.join(ptxt(p) for p in D.pts)}   Rang-zwei-B_s: "
          f"{sum(1 for s in D.Y if D.rkB[s] == 2)}   Blockgleichungen B_u C_t A_u = delta I verletzt: "
          f"{D.block_violations()} von {len(D.Om)**2}")
    # step 2
    IA, IB, IM = D.incidences()
    dist = Counter((len(IA[s]), len(IB[s]), len(IM[s])) for s in D.Y)
    print("  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  " +
          "  ".join(f"{a},{b},{c}:{v}" for (a, b, c), v in sorted(dist.items())))
    rel = Counter()
    for s in D.Y:
        a, b, mset = IA[s], IB[s], IM[s]
        rel["I_M<=I_A|I_B"] += mset <= (a | b)
        rel["I_M<=I_A"] += mset <= a
        rel["I_M<=I_B"] += mset <= b
        rel["I_M<=I_A&I_B"] += mset <= (a & b)
        rel["I_A&I_B<=I_M"] += (a & b) <= mset
        rel["I_M=I_A|I_B"] += mset == (a | b)
        rel["I_A&I_B=0"] += not (a & b)
        rel["I_M=I_AxorI_B"] += mset == (a ^ b)
        rel["I_M=I_A&I_B"] += mset == (a & b)
        rel["I_B<=I_A"] += b <= a
    print("    Beziehungen (Zahl der Terme mit Eigenschaft, von " + str(len(D.Y)) + "): " +
          "  ".join(f"{key}:{v}" for key, v in rel.items()))
    rk = Counter()
    for s in D.Y:
        for u in D.Om:
            M = D.M[s, u]
            r_ = rank(M, 2)
            if r_ == 0:
                rk["0"] += 1
            else:
                nil = (mm(M, M) == [[0, 0], [0, 0]])
                rk[f"{r_}{'n' if nil else ''}"] += 1
    print("    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): " +
          "  ".join(f"{key}:{v}" for key, v in sorted(rk.items())))
    nu_cnt = Counter(sum(1 for s in D.Y if u in IM[s]) for u in D.Om)
    print("    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: " +
          "  ".join(f"{a}:{b}" for a, b in sorted(nu_cnt.items())))
    # joint position: where does u lie relative to (I_A, I_B) and M != 0
    pos = Counter()
    for s in D.Y:
        for u in D.Om:
            pos[(u in IA[s], u in IB[s], u in IM[s])] += 1
    print("    Paare (s,u) nach (u in I_A, u in I_B, M!=0): " +
          "  ".join(f"{''.join('1' if z else '0' for z in key)}:{v}" for key, v in sorted(pos.items())))
    # step 3
    lab = D.labels()
    lc = Counter((ptxt(i), ptxt(kk)) for i, kk in lab.values())
    nk_eq_i = sum(1 for i, kk in lab.values() if kk == i)
    print("  Schritt 3: Etiketten (i,k): Anzahl  " + "  ".join(f"{a}|{b}:{v}" for (a, b), v in sorted(lc.items())) +
          f"   k=i: {nk_eq_i}")
    # input lines with exactly two terms (pairs of (V2)): same x point, reversed labels, same incidences
    lines2 = {}
    for s in D.Y:
        lines2.setdefault(tuple(map(tuple, D.rowB[s])), []).append(s)
    lp = Counter()
    for mem in lines2.values():
        lp[f"Belegung{len(mem)}"] += 1
        if len(mem) != 2:
            continue
        s, t = mem
        lp["gleiches x"] += prim(D.x[s]) == prim(D.x[t])
        lp["Etiketten (i,k),(k,i)"] += lab[s] == (lab[t][1], lab[t][0])
        lp["gleiche I_A,I_B,I_M"] += (IA[s], IB[s], IM[s]) == (IA[t], IB[t], IM[t])
    print("    Eingabelinien der Y-Terme: " + "  ".join(f"{key}:{v}" for key, v in sorted(lp.items())))
    n, ei, ek, both = D.eigen_checks(lab)
    print(f"    Paare (s,u): {n}; w_i Eigenvektor: {ei}; w_k Eigenvektor: {ek}; diagonal in (w_i,w_k): {both}")
    pc = D.pi_checks(lab)
    if pc is None:
        print("    Projektortest: entfaellt (Term ohne Punktpaar-Etikett)")
    else:
        print(f"    dim X = {pc['dimX']}; Summe der P_e = Id_X: {pc['sum_is_id']}; P_e P_f = 0 (e != f): {pc['PePf_zero']}"
              + (f"; Etiketten ausserhalb der Paare: {pc['unlabelled_groups']}" if pc['unlabelled_groups'] else ""))
        for (i, kk), r in pc["pairs"].items():
            print(f"    e={ptxt(i)}{ptxt(kk)}: n_ik={r['n_ik']} n_ki={r['n_ki']} pi_ik=pi_ki:{r['same']} "
                  f"Bild in X:{r['inX']} idempotent:{r['idem']} dim Bild={r['dim_img']} dim Y_ik={r['dim_Yik']} "
                  f"Bild=Y_ik:{r['img_is_Yik']} dim<g_s:(i,k)>={r['dim_g_ik']} dim<g_s:(k,i)>={r['dim_g_ki']}")
    # step 4
    ok, badL = D.Lu_check(rng)
    print(f"  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt {ok}, verletzt {badL}")
    lines = {}
    for s in D.Y:
        lines.setdefault(tuple(map(tuple, D.rowB[s])), []).append(s)
    line_of = {s: key for key, mem in lines.items() for s in mem}
    for side in ("A", "B"):
        sums = Counter()
        sizes = Counter()
        compsz = Counter()
        props = Counter()
        detail = []
        for u in D.Om:
            vecs = D.cancel_vectors(u, side)
            zero, comps = D.components(vecs)
            sums[zero] += 1
            sizes[len(vecs)] += 1
            for c in comps:
                compsz[len(c)] += 1
                nlines = len({line_of[s] for s in c})
                full = all(set(lines[line_of[s]]) <= set(c) for s in c)
                labs = {lab[s] for s in c}
                ypts = {prim(D.y[s]) for s in c}
                xpts = {prim(D.x[s]) for s in c}
                props[(len(c), nlines, full, len(labs), len(ypts), len(xpts))] += 1
            detail.append((u, len(vecs), [[s + 1 for s in c] for c in comps]))
        print(f"    Ausloeschung {side}: Summe = 0 bei {sums[True]} von {len(D.Om)} Kernindizes; "
              f"Zahl der beitragenden Terme je u: " + "  ".join(f"{a}:{b}" for a, b in sorted(sizes.items())))
        print(f"      Komponentengroessen: " + "  ".join(f"{a}:{b}" for a, b in sorted(compsz.items())))
        print(f"      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): " +
              "  ".join(f"{a}:{b}" for a, b in sorted(props.items())))
        if FULL or S.name in ("3x2x5-r25-hk71", "3x2x5-r25-s422e-b2"):
            for u, nv, comps in detail:
                print(f"      u={u+1}: {nv} Terme, Komponenten {comps}")
    if FULL or S.name in ("3x2x5-r25-hk71", "3x2x5-r25-s422e-b2"):
        print("  Termtabelle: s | x | y | u_s | b_s | Etikett | I_A | I_B | I_M  (Produktnummern ab 1)")
        for s in D.Y:
            ub = D.ub.get(s)
            print(f"    {s+1:3d} | {ptxt(prim(D.x[s]))} | {ptxt(prim(D.y[s]))} | "
                  f"{ptxt(prim(ub[0])) if ub else 'rk2'} | {ptxt(prim(ub[1])) if ub else 'rk2'} | "
                  f"{ptxt(lab[s][0])}{ptxt(lab[s][1])} | {sorted(t+1 for t in IA[s])} | "
                  f"{sorted(t+1 for t in IB[s])} | {sorted(t+1 for t in IM[s])}")
    print()
    collect.append((S.name, k, S.m, S.r, len(D.Om), dist, rel, len(D.Y), D.dB, pos, nu_cnt))


def main():
    t0 = time.time()
    rng = random.Random(20261209)
    collect = []
    for S in schemes():
        run(S, rng, collect)
    print("=== Uebersicht: Name | Klasse | m | r | l | Delta_B | (|I_A|,|I_B|,|I_M|): Anzahl | "
          "I_M<=I_A|I_B | I_M=I_A|I_B")
    agg = {}
    for name, k, m, r, l, dist, rel, ny, dB, pos, nu_cnt in collect:
        print(f"  {name} | {k} | {m} | {r} | {l} | {dB} | " +
              " ".join(f"{a},{b},{c}:{v}" for (a, b, c), v in sorted(dist.items())) +
              f" | {rel['I_M<=I_A|I_B']}/{ny} | {rel['I_M=I_A|I_B']}/{ny}")
        key = k + (",Delta_B>0" if dB else "")
        a = agg.setdefault(key, [0, Counter(), Counter(), Counter(), Counter()])
        a[0] += 1
        a[4].update(nu_cnt)
        a[1].update(pos)
        a[2].update(rel)
        a[3]["Y-Terme"] += ny
    print("=== Zusammenfassung nach Klasse: Zahl der Verfahren; Paare (s,u) nach (u in I_A, u in I_B, M!=0); "
          "Terme mit I_M = I_A & I_B, I_B <= I_A, I_M <= I_A | I_B; Verteilung von n_u")
    for key, (nv, pos, rel, ny, nuc) in sorted(agg.items()):
        print(f"  {key}: {nv} Verfahren, {ny['Y-Terme']} Y-Terme; Paare " +
              "  ".join(f"{''.join('1' if z else '0' for z in kk)}:{v}" for kk, v in sorted(pos.items())) +
              f"; I_M=I_A&I_B {rel['I_M=I_A&I_B']}, I_B<=I_A {rel['I_B<=I_A']}, I_M<=I_A|I_B {rel['I_M<=I_A|I_B']}"
              f"; n_u: " + " ".join(f"{a}:{b}" for a, b in sorted(nuc.items())))
    print(f"Laufzeit: {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
