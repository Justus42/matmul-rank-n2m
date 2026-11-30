#!/usr/bin/env python3
"""S10-07 (stage 10, question 4): extended copy of erkundung/s7-01/hk_invarianten.py.
Exploration only, proves nothing.

Changes against the original (which stays unchanged in erkundung/s7-01/):
  * exact arithmetic over Q (fractions.Fraction) instead of GF(2^31 - 1);
  * any n (formats <n,2,m>), not only n = 3;
  * random change of basis (S, T) with small integer entries in [-3, 3],
    repeated until every alpha'_t(e_00) != 0, then scaling (SC) as in K-12;
  * new output: the Hilbert-type sequences dim J*P_d and dim K'*P_d for
    d = 0, 1, 2, ... until they stop growing, the excess e, delta, eta,
    dim D_N, dim V_0, the rank profiles of alpha, beta, w, and checks of
    dim V_0 <= 2e (lemma (A_n)) and e <= 2 delta + 2 eta (inequality (B_n))
    in the notation of erkundung/s10-01-lemma-ungleichung.md.
  * structural checks: J*P_1 = K' (as spaces), K^Omega inside K'',
    dim(K' cap K^Omega), where K^Omega = vectors supported on {t : rk alpha_t = 2};
  * the old SN2 / Delta / Theta / W2 quantities of S7-01 are dropped.

Definitions (as computed below; notation of s10-01, sections 1.3 and 5.1):
  after (S, T) and scaling, a_i(t) = alpha_t(e_{i0}), b_i(t) = alpha_t(e_{i1}),
  p_k(t) = beta_t(e_{0k}), q_k(t) = beta_t(e_{1k}); a_0 = 1 by (SC).
  W : Q^r -> Q^{n x m}, W(v) = sum_t v(t) C_t;  K' = ker W;  J = span{q_k}.
  P_d = polynomials of degree <= d in x_1, ..., x_{n-1}; f acts on Q^r by
  (f.v)(t) = f(a_1(t), ..., a_{n-1}(t)) v(t).  For a subspace X,
  X*P_d = span{f.x : x in X, deg f <= d}; computed as
  X*P_0 = X, X*P_{d+1} = X*P_d + a_1 X*P_d + ... + a_{n-1} X*P_d.
  Once dim X*P_{d+1} = dim X*P_d the sequence is constant ("Stillstand").
  K'' = K'*P_1, M = K'*P_infinity (smallest A-module containing K').
  e = sum_t rk alpha_t - 2nm, delta = dim K'' - nm, eta = dim M - dim K''.
  D_N = {g in J : a_i g in J for all i >= 1},
  V_0 = {g in D_N : a_i g in D_N for all i >= 1}.
  (FE): t != t', xi(t) = xi(t')  =>  alpha_t = alpha_t' or both of rank 1,
  with xi(t) = (a_1(t), ..., a_{n-1}(t)) after scaling.

Usage (from the repository root):
  python3 -I erkundung/s10-07/hk_invarianten.py [--range=N] SEEDS FILE...
SEEDS is a comma separated list of integers.  Every FILE must be a project
format file (verfahren/README.md) that pruefer/ has accepted; foreign files
stay outside the repository (PROTOKOLL.md 11.3).  One JSON line per file and
seed is printed.  The output contains no coefficients of the algorithm.
"""
import hashlib
import json
import random
import sys
from fractions import Fraction as Fr

sys.set_int_max_str_digits(0)


# ----------------------------------------------------------- linear algebra

class Echelon:
    """Incrementally built reduced echelon basis of a subspace of Q^r."""

    def __init__(self, r):
        self.r = r
        self.rows = {}  # pivot -> row (pivot entry 1, zero in other pivots)

    def reduce(self, v):
        v = list(v)
        for piv, row in self.rows.items():
            c = v[piv]
            if c:
                v = [x - c * y for x, y in zip(v, row)]
        return v

    def add(self, v):
        v = self.reduce(v)
        nz = next((i for i, x in enumerate(v) if x), None)
        if nz is None:
            return False
        c = v[nz]
        v = [x / c for x in v]
        for piv in list(self.rows):
            row = self.rows[piv]
            d = row[nz]
            if d:
                self.rows[piv] = [x - d * y for x, y in zip(row, v)]
        self.rows[nz] = v
        return True

    def contains(self, v):
        return not any(self.reduce(v))

    def basis(self):
        return [self.rows[p] for p in sorted(self.rows)]

    def __len__(self):
        return len(self.rows)


def span(vecs, r):
    E = Echelon(r)
    for v in vecs:
        E.add(v)
    return E


def rank_of(rows):
    if not rows:
        return 0
    return len(span(rows, len(rows[0])))


def nullspace(rows, ncols):
    """Column vectors x with rows . x = 0."""
    E = span(rows, ncols)
    pivs = set(E.rows)
    out = []
    for f in range(ncols):
        if f in pivs:
            continue
        x = [Fr(0)] * ncols
        x[f] = Fr(1)
        for piv, row in E.rows.items():
            x[piv] = -row[f]
        out.append(x)
    return out


def mul(a, b):
    return [x * y for x, y in zip(a, b)]


def preimage(basis, conds, r):
    """{v in span(basis) : c * v in span(target) for every (c, target)}."""
    if not basis:
        return []
    rows_all = []
    for c, target in conds:
        funcs = nullspace(target, r) if target else [
            [Fr(int(i == j)) for i in range(r)] for j in range(r)]
        for phi in funcs:
            rows_all.append([sum(phi[t] * c[t] * bv[t] for t in range(r)) for bv in basis])
    if not rows_all:
        return list(basis)
    ker = nullspace(rows_all, len(basis))
    return span([[sum(x[i] * basis[i][t] for i in range(len(basis))) for t in range(r)]
                 for x in ker], r).basis()


def hilbert(X, avecs, r, dmax=200):
    """dims of X*P_0, X*P_1, ... until two consecutive values agree."""
    E = span(X, r)
    dims = [len(E)]
    frontier = E.basis()
    for _ in range(dmax):
        new = []
        for v in frontier:
            for a in avecs:
                w = mul(a, v)
                if E.add(w):
                    new.append(w)
        dims.append(len(E))
        if dims[-1] == dims[-2]:
            return dims, E
        frontier = new
    raise RuntimeError("no standstill")


# The incremental step above is correct: X*P_{d+1} = X*P_d + sum_i a_i (X*P_d)
# and X*P_d = X*P_{d-1} + span(new vectors of step d), while a_i X*P_{d-1}
# is already contained in X*P_d; so multiplying only the new vectors suffices.


# ------------------------------------------------------------- algorithms

def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))]
            for i in range(len(A))]


def transpose(A):
    return [list(r) for r in zip(*A)]


def inverse(A):
    n = len(A)
    M = [list(A[i]) + [Fr(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c] != 0), None)
        if piv is None:
            return None
        M[c], M[piv] = M[piv], M[c]
        s = M[c][c]
        M[c] = [x / s for x in M[c]]
        for i in range(n):
            if i != c and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return [row[n:] for row in M]


def load(path):
    raw = open(path, "rb").read()
    d = json.loads(raw)
    n, k, m, r = d["n"], d["k"], d["m"], d["rank"]
    assert k == 2 and d["ring"] in ("Z", "Q"), "only <n,2,m> over Z or Q"
    P = []
    for pr in d["products"]:
        P.append(tuple([[Fr(x) for x in row] for row in pr[key]] for key in ("u", "v", "w")))
    assert len(P) == r
    return n, m, r, P, hashlib.sha256(raw).hexdigest()


def brent_ok(n, m, P):
    for i in range(n):
        for j in range(2):
            for j2 in range(2):
                for l in range(m):
                    for i3 in range(n):
                        for l3 in range(m):
                            s = sum(u[i][j] * v[j2][l] * w[i3][l3] for u, v, w in P)
                            if s != (1 if (j == j2 and i == i3 and l == l3) else 0):
                                return False
    return True


def change(P, S, T):
    """alpha'(A) = alpha(S A T), beta'(B) = beta(T^-1 B), C' = S^-1 C."""
    Si, Ti = inverse(S), inverse(T)
    St, Tt, Tit = transpose(S), transpose(T), transpose(Ti)
    return [(matmul(matmul(St, u), Tt), matmul(Tit, v), matmul(Si, w)) for u, v, w in P]


def scale(P):
    out = []
    for u, v, w in P:
        s = u[0][0]
        out.append(([[x / s for x in row] for row in u], v, [[x * s for x in row] for row in w]))
    return out


RANGE = 3  # entries of S, T in [-RANGE, RANGE]; option --range=N


def rand_inv(n, rng):
    while True:
        A = [[Fr(rng.randint(-RANGE, RANGE)) for _ in range(n)] for _ in range(n)]
        if inverse(A) is not None:
            return A


def hist(ranks):
    h = {}
    for x in ranks:
        h[x] = h.get(x, 0) + 1
    return "/".join(f"{k}:{h[k]}" for k in sorted(h))


# ------------------------------------------------------------- analysis

def analyse(path, seed):
    n, m, r, P0, sha = load(path)
    assert brent_ok(n, m, P0), "input fails the Brent equations over Q"
    ra = [rank_of(u) for u, _, _ in P0]
    rb = [rank_of(v) for _, v, _ in P0]
    rw = [rank_of(w) for _, _, w in P0]
    rng = random.Random(seed)
    tries = 0
    while True:
        tries += 1
        S, T = rand_inv(n, rng), rand_inv(2, rng)
        P1 = change(P0, S, T)
        if all(u[0][0] != 0 for u, _, _ in P1):
            break
    P = scale(P1)
    assert brent_ok(n, m, P), "normal form fails the Brent equations"
    assert [rank_of(u) for u, _, _ in P] == ra
    a = [[u[i][0] for u, _, _ in P] for i in range(n)]
    q = [[v[1][k] for _, v, _ in P] for k in range(m)]
    assert all(x == 1 for x in a[0])
    avecs = a[1:]
    # (FE), fibres
    pts = [tuple(a[i][t] for i in range(1, n)) for t in range(r)]
    fe = True
    for t in range(r):
        for t2 in range(t + 1, r):
            if pts[t] == pts[t2] and not (P[t][0] == P[t2][0] or (ra[t] == 1 and ra[t2] == 1)):
                fe = False
    nfib = len(set(pts))
    # K', J
    Wrows = [[w[i][l] for _, _, w in P] for i in range(n) for l in range(m)]
    Kp = nullspace(Wrows, r)
    J = span(q, r).basis()
    hJ, _ = hilbert(J, avecs, r)
    hK, ME = hilbert(Kp, avecs, r)
    dimKp, dimKpp, dimM = hK[0], hK[1], hK[-1]
    e = sum(ra) - 2 * n * m
    delta = dimKpp - n * m
    eta = dimM - dimKpp
    # structural checks: J*P_1 = K' as spaces? K^Omega inside K''? K' cap K^Omega
    KpE = span(Kp, r)
    JP1 = span(J + [mul(ai, j) for ai in avecs for j in J], r)
    JP1_eq_Kp = len(JP1) == dimKp and all(KpE.contains(v) for v in JP1.basis())
    Om = [t for t in range(r) if ra[t] == 2]
    KOm = [[Fr(int(t == z)) for t in range(r)] for z in Om]
    KppE = span(Kp + [mul(ai, v) for ai in avecs for v in Kp], r)
    KOm_in_Kpp = all(KppE.contains(v) for v in KOm)
    Kp_cap_KOm = dimKp + len(KOm) - len(span(Kp + KOm, r))
    DN = preimage(J, [(ai, J) for ai in avecs], r)
    V0 = preimage(DN, [(ai, DN) for ai in avecs], r) if DN else []
    return dict(
        file=path.split("/")[-1], sha256=sha, seed=seed, range=RANGE, tries=tries,
        n=n, m=m, r=r, nm=n * m,
        profile_alpha=hist(ra), profile_beta=hist(rb), profile_w=hist(rw),
        sum_rk_alpha=sum(ra), Y=ra.count(1), Omega=r - ra.count(1),
        FE=fe, fibres=nfib,
        dimJ=hJ[0], dimKp=dimKp, hilbert_J=hJ, hilbert_Kp=hK,
        dimKpp=dimKpp, dimM=dimM, M_is_whole_space=(dimM == r),
        JP1_eq_Kp=JP1_eq_Kp, KOmega_in_Kpp=KOm_in_Kpp, dim_Kp_cap_KOmega=Kp_cap_KOm,
        e=e, delta=delta, eta=eta, dimDN=len(DN), dimV0=len(V0),
        lemmaA_dimV0_le_2e=(len(V0) <= 2 * e),
        ineqB_e_le_2delta_2eta=(e <= 2 * delta + 2 * eta),
    )


def main():
    global RANGE
    args = sys.argv[1:]
    if args[0].startswith("--range="):
        RANGE = int(args.pop(0).split("=")[1])
    seeds = [int(s) for s in args[0].split(",")]
    for f in args[1:]:
        for s in seeds:
            print(json.dumps(analyse(f, s)), flush=True)


if __name__ == "__main__":
    main()
