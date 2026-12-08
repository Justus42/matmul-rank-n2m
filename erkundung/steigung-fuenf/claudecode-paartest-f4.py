"""Pair test (Fable, fable-biorthogonalitaet.md, sections 4 and 5, R1 and R2) at HK5, the
six-core (core index 0 in w0_m6_f2.txt) and the kernel m = 24, l = 25.

Call:  python3 claudecode-paartest-f4.py [hk5|r1|k24|p3|r2|check|all] [seed]
  hk5  positive control: HK5 over F_2 at the three F_2-points (pair capacities c_ik, (P1)),
       plus the pair decomposition of the known HK5 frame (Lemma C at the control)
  r1   six-core: identity with the core built into the kernel m = 24, then for the ten pairs
       of points of P^1(F_4) the rank r_ik of the 12 x 18 matrix vec(A_t w_y y B_t) over F_4,
       s_ik(6) = 12 - r_ik, Frobenius symmetry, sum
  k24  kernel m = 24: c_ik(24), s_ik(24) = 4 s_ik(6)?, (P1) over the ten pairs
  p3   (P3) feasibility against f >= (8, 12, 8, 4, 4) (only meaningful if sum s_ik(6) >= 20)
  check cross-checks of (P1): HK5 over all ten pairs of P^1(F_4), six-core, location of the
       intersection at the kernel, the same intersection computed in F_64, all pairs of P^1(F_64)
  r2   F_64: generic dim(W_y + W_y') at the six-core at random pairs, (P1) at random point sets
       (six-core and kernel m = 24)
Default seed 20261208 (only r2 uses randomness).

Notation (Fable 0, claudecode-kern-24-f4.md 1): y in K^{1x2}, w_y = (y_1, y_0) (characteristic 2),
W_y = span_t A_t w_y y B_t in K^{3 x m}; s_ik = 2l - dim(W_yi + W_yk), c_ik = d - dim(W_yi + W_yk).
Matrices 3 x m are vectorised row-major.  Linear algebra over F_4 from claudecode-kern-24-f4_gf4.py,
over F_64 below (modulus x^6 + x + 1).
"""

import importlib.util
import itertools
import random
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FR = load("rahmen", HERE / "claudecode-kern-24-f4_rahmen.py")
G = FR.G
L = FR.L

YPTS = [(0, 1), (1, 0), (1, 1), (1, 2), (1, 3)]  # P^1(F_4), 2 = w, 3 = w^2
F2PTS = [(0, 1), (1, 0), (1, 1)]


def s(y):
    return "".join(map(str, y))


def pairs(ys):
    return list(itertools.combinations(ys, 2))


# ------------------------------------------------------------------ W_y directly in K^{3 x m} over F_4

def gens_f4(A, B, y):
    """Rows vec(A_t w_y y B_t), one per block t."""
    y = np.array(y, dtype=np.uint8)
    w = np.array([y[1], y[0]], dtype=np.uint8)
    rows = []
    for a, b in zip(A, B):
        a = np.array(a, dtype=np.uint8)
        b = np.array(b, dtype=np.uint8)
        aw = G.matmul(a, w.reshape(2, 1)).reshape(-1)
        yb = G.matmul(y.reshape(1, 2), b).reshape(-1)
        rows.append(G.MUL[aw[:, None], yb[None, :]].reshape(-1))
    return np.array(rows, dtype=np.uint8)


def cap_all(spaces, n):
    """Intersection of subspaces (row bases) of K^n over F_4: ann(sum of annihilators)."""
    anns = [G.ann(S, n) for S in spaces]
    tot = G.span_sum(n, *anns)
    return n - tot.shape[0], tot.shape[0]


def pair_table(A, B, m, ys, label):
    l = len(A)
    n = 3 * m
    W = {y: G.basis(gens_f4(A, B, y)) for y in ys}
    print(f"[{label}] dim W_y:", {s(y): int(W[y].shape[0]) for y in ys})
    out = {}
    for yi, yk in pairs(ys):
        M = np.vstack([gens_f4(A, B, yi), gens_f4(A, B, yk)])
        r = G.rank(M)
        out[(yi, yk)] = r
        print(f"[{label}] pair {s(yi)},{s(yk)}: matrix {M.shape[0]}x{M.shape[1]}, rank r = {r}, "
              f"s = 2l - r = {2 * l - r}")
    return W, out


# ------------------------------------------------------------------ step 1: HK5

def step_hk5():
    A, B, C, m, frame = FR.hk(5)
    F = FR.Frame(A, B, C, m, "hk5")
    d, l = F.d, F.l
    print(f"=== HK5: m = {m}, l = {l}, d = dim X = {d}")
    W, r = pair_table(A, B, m, F2PTS, "hk5")
    sums = {}
    for (yi, yk), rk in r.items():
        c = d - rk
        sums[(yi, yk)] = c
        print(f"[hk5] c_({s(yi)},{s(yk)}) = d - dim(W+W') = {d} - {rk} = {c}")
    print("[hk5] c over the three pairs:", [sums[p] for p in pairs(F2PTS)], "sum", sum(sums.values()))
    PS = {p: G.span_sum(3 * m, W[p[0]], W[p[1]]) for p in pairs(F2PTS)}
    dcap, dann = cap_all(list(PS.values()), 3 * m)
    print(f"[hk5] (P1) in K^(3m): dim cap of pair sums = {dcap}")
    # same in X-coordinates: dim sum (W_i + W_k)^perp inside X^*
    PX = {p: G.span_sum(d, F.W[p[0]], F.W[p[1]]) for p in pairs(F2PTS)}
    tot = G.span_sum(d, *[G.ann(S, d) for S in PX.values()])
    print(f"[hk5] (P1) in X: dim sum (W_i + W_k)^perp = {tot.shape[0]} (d = {d})")
    # Lemma C at the known frame
    print(f"[hk5] known frame: {len(frame)} rank-one terms")
    ranks = []
    per = {}
    for x, y, Bs, Cs in frame:
        Bm = np.array(Bs, dtype=np.uint8)
        rk = G.rank(Bm)
        ranks.append(rk)
        if rk != 1:
            continue
        col = Bm[:, np.nonzero(Bm.any(axis=0))[0][0]]  # B = u b^T, u = a nonzero column
        brow = Bm[np.nonzero(Bm.any(axis=1))[0][0]]
        yi = tuple(int(v) for v in y)
        hit = [yk for yk in F2PTS if yk != yi and G.rank(np.vstack([col, np.array([yk[1], yk[0]], np.uint8)])) == 1]
        assert len(hit) == 1, (y, col)
        key = tuple(sorted([yi, hit[0]]))
        g = G.MUL[np.array(x, np.uint8)[:, None], brow[None, :]].reshape(-1)
        per.setdefault(key, []).append(g)
    print("[hk5] ranks of B_s:", {k: ranks.count(k) for k in sorted(set(ranks))})
    Y = {}
    for p in pairs(F2PTS):
        g = np.array(per.get(p, []), dtype=np.uint8)
        Y[p] = G.basis(g) if g.shape[0] else G.empty(3 * m)
        print(f"[hk5] pair {s(p[0])},{s(p[1])}: {g.shape[0]} frame columns, dim Y_ik = {Y[p].shape[0]}, "
              f"c_ik = {sums[p]}")
    allY = G.span_sum(3 * m, *Y.values())
    print(f"[hk5] sum of dim Y_ik = {sum(v.shape[0] for v in Y.values())}, dim sum Y_ik = {allY.shape[0]}, "
          f"all Y in X: {all(F.in_X(v) for v in allY)}")
    for j in F2PTS:
        Xj = G.span_sum(3 * m, *[Y[p] for p in pairs(F2PTS) if j not in p])
        print(f"[hk5] W_{s(j)} in X_{s(j)} = sum of Y over pairs without {s(j)}: "
              f"{G.rank(np.vstack([Xj, W[j]])) == Xj.shape[0]}")


# ------------------------------------------------------------------ step 2: R1 at the six-core

def same_core():
    """The six-core (index 0) and the core built into the kernel m = 24 (claudecode-kern-24.py)."""
    K24 = load("k24main", HERE / "claudecode-kern-24.py")
    cores = L.load_w0_cores(K24.W0_FILE)
    six_file = FR.ROOT / "erkundung/abflachung-bloecke/allgemein/w0_m6_f2.txt"
    print("[r1] kernel file:", K24.W0_FILE.relative_to(FR.ROOT), "| six-core file:", six_file.relative_to(FR.ROOT),
          "| same file:", K24.W0_FILE.resolve() == six_file.resolve())
    A6, B6, C6, m6 = FR.sechserkern(0)
    print("[r1] six-core index 0 == cores[0] of the kernel loader:",
          [b[0] for b in cores[0]] == A6 and [b[1] for b in cores[0]] == B6 and [b[2] for b in cores[0]] == C6)
    res, _ = K24.build(cores[0], verbose=False)
    A, B, C, gs = res[0], res[1], res[2], res[3]
    ok = True
    for i, g in enumerate(gs):
        for j in range(6):
            t = 6 * i + j
            ok &= A[t] == L.mat_mul(g, A6[j])
            for z in range(2):
                ok &= B[t][z][6 * i:6 * i + 6] == list(B6[j][z])
                ok &= not any(B[t][z][k] for k in range(24) if not 6 * i <= k < 6 * i + 6)
    print("[r1] kernel blocks 6i..6i+5 are (g_i A_t, B_t in column group i) of six-core index 0:", ok,
          "| blocks:", len(A), "| g_i:", gs)
    return A6, B6, C6, m6, (A, B, C)


def step_r1():
    print("=== R1: six-core, core index 0")
    A6, B6, C6, m6, k24 = same_core()
    W, r = pair_table(A6, B6, m6, YPTS, "r1")
    sv = {p: 2 * len(A6) - rk for p, rk in r.items()}
    print("[r1] dim W_0 =", G.rank(np.vstack([gens_f4(A6, B6, y) for y in F2PTS])))
    for yi in [(0, 1), (1, 0), (1, 1)]:
        print(f"[r1] Frobenius: s_({s(yi)},12) = {sv[(yi, (1, 2))]}, s_({s(yi)},13) = {sv[(yi, (1, 3))]}, "
              f"equal: {sv[(yi, (1, 2))] == sv[(yi, (1, 3))]}")
    S = sum(sv.values())
    print("[r1] s_ik(6):", {f"{s(a)},{s(b)}": v for (a, b), v in sv.items()})
    print(f"[r1] sum over ten pairs S = {S}; S <= 19: {S <= 19}")
    I6 = {p: G.intersect(W[p[0]], W[p[1]], 3 * m6).shape[0] for p in pairs(YPTS)}
    print("[r1] dim(W_yi cap W_yk):", {f"{s(a)},{s(b)}": v for (a, b), v in I6.items()},
          "I_6 =", sum(I6.values()))
    return sv, k24


# ------------------------------------------------------------------ step 3: kernel m = 24

def step_k24(sv, k24):
    A, B, C = k24
    m = 24
    F = FR.Frame(A, B, C, m, "k24")
    d, l = F.d, F.l
    print(f"=== kernel m = {m}, l = {l}, d = {d}")
    W, r = pair_table(A, B, m, YPTS, "k24")
    c = {}
    for p, rk in r.items():
        c[p] = d - rk
        s24 = 2 * l - rk
        print(f"[k24] pair {s(p[0])},{s(p[1])}: dim(W+W') = {rk}, c = {c[p]}, s(24) = {s24}, "
              f"4 s(6) = {4 * sv[p]}, equal: {s24 == 4 * sv[p]}, c = 4 s(6) - 3: {c[p] == 4 * sv[p] - 3}")
    print(f"[k24] sum c_ik over ten pairs = {sum(c.values())} (d = {d}); d <= sum c: {d <= sum(c.values())}")
    PS = [G.span_sum(3 * m, W[a], W[b]) for a, b in pairs(YPTS)]
    dcap, _ = cap_all(PS, 3 * m)
    print(f"[k24] (P1) in K^(3m): dim cap of the ten pair sums = {dcap}")
    PX = [G.span_sum(d, F.W[a], F.W[b]) for a, b in pairs(YPTS)]
    tot = G.span_sum(d, *[G.ann(S_, d) for S_ in PX])
    print(f"[k24] (P1) in X: dim sum (W_i + W_k)^perp = {tot.shape[0]} (d = {d})")
    return c, F


# ------------------------------------------------------------------ step 4: (P3)

def step_p3(c, F):
    """Integers 0 <= y_ik <= c_ik with sum y = d and K_j <= sum_{k != j} y_jk <= d - w(y_j)."""
    d = F.d
    Kmin = {(0, 1): 8, (1, 0): 12, (1, 1): 8, (1, 2): 4, (1, 3): 4}
    wy = {y: int(F.W[y].shape[0]) for y in YPTS}
    P = pairs(YPTS)
    print("=== (P3): f >= (8, 12, 8, 4, 4), f_j <= d - w(y_j) =", {s(y): d - wy[y] for y in YPTS})
    for j in YPTS:
        cap = sum(c[p] for p in P if j in p)
        print(f"[p3] point {s(j)}: sum of c over pairs at it = {cap}, lower bound f >= {Kmin[j]}")
    # exhaustive search over y_ik (small)
    found = 0
    example = None

    def rec(i, acc):
        nonlocal found, example
        if i == len(P):
            if sum(acc) != d:
                return
            f = {j: sum(v for p, v in zip(P, acc) if j in p) for j in YPTS}
            if all(Kmin[j] <= f[j] <= d - wy[j] for j in YPTS):
                found += 1
                if example is None:
                    example = list(acc)
            return
        rest = sum(c[p] for p in P[i:])
        if sum(acc) + rest < d:
            return
        for v in range(min(c[P[i]], d - sum(acc)) + 1):
            rec(i + 1, acc + [v])

    rec(0, [])
    print(f"[p3] integer solutions: {found}; example: {example}")


# ------------------------------------------------------------------ F_64 for R2

MOD = 0b1000011  # x^6 + x + 1, primitive
EXP = [0] * 126
LOG = [0] * 64
v = 1
for i in range(63):
    EXP[i] = EXP[i + 63] = v
    LOG[v] = i
    v <<= 1
    if v & 64:
        v ^= MOD
assert len(set(EXP[:63])) == 63


def mul64(a, b):
    if a == 0 or b == 0:
        return 0
    return EXP[LOG[a] + LOG[b]]


def inv64(a):
    return EXP[63 - LOG[a]]


def rref64(rows):
    M = [list(r) for r in rows]
    if not M:
        return [], []
    n = len(M[0])
    piv, r = [], 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        iv = inv64(M[r][c])
        M[r] = [mul64(iv, x) for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [x ^ mul64(f, yv) for x, yv in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    return M[:r], piv


def rank64(rows):
    return len(rref64(rows)[1])


def null64(rows, n):
    if not rows:
        return [[int(i == j) for j in range(n)] for i in range(n)]
    R, piv = rref64(rows)
    free = [c for c in range(n) if c not in set(piv)]
    out = []
    for f in free:
        z = [0] * n
        z[f] = 1
        for i, p in enumerate(piv):
            z[p] = R[i][f]
        out.append(z)
    return out


def gens64(A, B, y):
    w = (y[1], y[0])
    rows = []
    for a, b in zip(A, B):
        aw = [mul64(a[i][0], w[0]) ^ mul64(a[i][1], w[1]) for i in range(3)]
        yb = [mul64(y[0], b[0][k]) ^ mul64(y[1], b[1][k]) for k in range(len(b[0]))]
        rows.append([mul64(p, q) for p in aw for q in yb])
    return rows


def p1_64(A, B, m, ys):
    """dim of the intersection of all pair sums W_yi + W_yk in K^(3m), over F_64."""
    n = 3 * m
    G_ = {y: gens64(A, B, y) for y in ys}
    anns = []
    for a, b in itertools.combinations(ys, 2):
        anns += null64(G_[a] + G_[b], n)
    return n - rank64(anns)


def step_r2(seed, k24):
    print("=== R2 over F_64 (modulus x^6 + x + 1), seed", seed)
    rng = random.Random(seed)
    A6, B6, C6, m6 = FR.sechserkern(0)
    A6 = [[list(r) for r in a] for a in A6]
    B6 = [[list(r) for r in b] for b in B6]
    w0 = rank64(sum((gens64(A6, B6, y) for y in [(0, 1), (1, 0), (1, 1)]), []))
    print(f"[r2] six-core: dim W_0 over F_64 = {w0}")
    seen = {}
    for _ in range(40):
        a, b = rng.sample(range(64), 2)
        y1, y2 = (1, a), (1, b)
        r = rank64(gens64(A6, B6, y1) + gens64(A6, B6, y2))
        seen[r] = seen.get(r, 0) + 1
    print(f"[r2] six-core, 40 random pairs (1,a),(1,b), a != b in F_64: rank of the 12x18 matrix -> count {seen}")
    wy = {}
    for _ in range(20):
        a = rng.randrange(64)
        r = rank64(gens64(A6, B6, (1, a)))
        wy[r] = wy.get(r, 0) + 1
    print(f"[r2] six-core, 20 random points (1,a): dim W_y -> count {wy}")
    # rank of the pair matrix at every pair of points of P^1(F_64) whose first point is (0,1)? keep it small:
    allr = {}
    pts = [(0, 1)] + [(1, a) for a in range(64)]
    t = time.time()
    for y1, y2 in itertools.combinations(pts, 2):
        r = rank64(gens64(A6, B6, y1) + gens64(A6, B6, y2))
        allr[r] = allr.get(r, 0) + 1
    print(f"[r2] six-core, all {sum(allr.values())} pairs of P^1(F_64): rank -> count {dict(sorted(allr.items()))}"
          f" ({time.time() - t:.1f}s)")
    for p in (3, 4, 5, 6, 8):
        res = []
        for _ in range(5):
            ys = [(1, a) for a in rng.sample(range(64), p)]
            res.append(p1_64(A6, B6, m6, ys))
        print(f"[r2] six-core (P1), {p} random points of F_64, 5 trials: dim cap of pair sums = {res}")
    A, B, C = k24
    for p in (3, 4, 5, 6):
        res = []
        for _ in range(3):
            ys = [(1, a) for a in rng.sample(range(64), p)]
            res.append(p1_64(A, B, 24, ys))
        print(f"[r2] kernel m = 24 (P1), {p} random points of F_64, 3 trials: dim cap of pair sums = {res}")
    rk = {}
    for _ in range(6):
        a, b = rng.sample(range(64), 2)
        r = rank64(gens64(A, B, (1, a)) + gens64(A, B, (1, b)))
        rk[r] = rk.get(r, 0) + 1
    print(f"[r2] kernel m = 24, 6 random pairs: dim(W_y + W_y') -> count {rk} (2l = 50)")


# ------------------------------------------------------------------ cross-checks of (P1)

def f4_to_64(v):
    om = EXP[21]  # element of order 3 in F_64
    assert mul64(om, om) ^ om == 1
    return [0, 1, om, mul64(om, om)][v]


def inter64(T, rows, n):
    """Basis of span(T) cap span(rows) over F_64 (T, rows: lists of vectors)."""
    if not T:
        return []
    Tb = rref64(T)[0]
    k = len(Tb)
    cols = [[r[j] for r in Tb + rows] for j in range(n)]
    N = null64(cols, k + len(rows))
    out = []
    for z in N:
        v = [0] * n
        for c, t in zip(z[:k], Tb):
            if c:
                v = [a ^ mul64(c, b) for a, b in zip(v, t)]
        out.append(v)
    return rref64(out)[0] if out else []


def step_check(k24):
    print("=== cross-checks of (P1)")
    # HK5 over F_4, all ten pairs (it has a frame with Delta_B = 0 on the F_2-points)
    A, B, C, m, frame = FR.hk(5)
    W, r = pair_table(A, B, m, YPTS, "hk5-F4")
    print("[chk] HK5 s over ten pairs:", [2 * len(A) - v for v in r.values()], "sum", sum(2 * len(A) - v for v in r.values()))
    dcap, _ = cap_all([G.span_sum(3 * m, W[a], W[b]) for a, b in pairs(YPTS)], 3 * m)
    print(f"[chk] HK5 (P1) over the ten pairs of P^1(F_4): dim cap = {dcap}")
    # six-core over F_4
    A6, B6, C6, m6 = FR.sechserkern(0)
    W6 = {y: G.basis(gens_f4(A6, B6, y)) for y in YPTS}
    dcap6, _ = cap_all([G.span_sum(18, W6[a], W6[b]) for a, b in pairs(YPTS)], 18)
    dcap6f2, _ = cap_all([G.span_sum(18, W6[a], W6[b]) for a, b in pairs(F2PTS)], 18)
    print(f"[chk] six-core (P1) over the ten pairs of P^1(F_4): dim cap = {dcap6}; over the three F_2-pairs: {dcap6f2}")
    # kernel m = 24: locate the intersection in the four column groups
    A, B, C = k24
    m = 24
    W = {y: G.basis(gens_f4(A, B, y)) for y in YPTS}
    PS = [G.span_sum(72, W[a], W[b]) for a, b in pairs(YPTS)]
    T = G.ann(G.span_sum(72, *[G.ann(S_, 72) for S_ in PS]), 72)
    print(f"[chk] kernel (P1) over F_4: dim cap = {T.shape[0]}")
    for g in range(4):
        mask = np.zeros(72, bool)
        for i in range(3):
            mask[i * m + 6 * g:i * m + 6 * g + 6] = True
        grp = np.eye(72, dtype=np.uint8)[mask]
        print(f"[chk]   cap inside column group {g}: dim {G.intersect(T, grp, 72).shape[0]}")
    print("[chk]   cap is Frobenius-stable:", G.rank(np.vstack([T, G.FROB[T]])) == T.shape[0])
    for subset in (F2PTS, [(0, 1), (1, 0), (1, 2), (1, 3)], [(1, 1), (1, 2), (1, 3)]):
        d_, _ = cap_all([G.span_sum(72, W[a], W[b]) for a, b in pairs(subset)], 72)
        print(f"[chk]   kernel (P1) over the pairs of {[s(y) for y in subset]}: dim cap = {d_}")
    # same over F_64 with the F_4-points embedded (independent field code)
    A_ = [[list(r) for r in a] for a in A]
    B_ = [[list(r) for r in b] for b in B]
    ys64 = [(f4_to_64(a), f4_to_64(b)) for a, b in YPTS]
    print(f"[chk] kernel (P1) at the five F_4-points, computed in F_64: dim cap = {p1_64(A_, B_, 24, ys64)}")
    # all pairs of P^1(F_64), incremental intersection, starting from the F_4-pairs
    t = time.time()
    pts = [(0, 1)] + [(1, a) for a in range(64)]
    Tl = [[f4_to_64(int(v)) for v in row] for row in T]
    used = 0
    for y1, y2 in itertools.combinations(pts, 2):
        Tl = inter64(Tl, gens64(A_, B_, y1) + gens64(A_, B_, y2), 72)
        used += 1
        if not Tl:
            break
    print(f"[chk] kernel (P1) over all pairs of P^1(F_64): dim cap = {len(Tl)} after {used} pairs ({time.time() - t:.1f}s)")
    t = time.time()
    T6 = [[f4_to_64(int(v)) for v in row] for row in G.ann(G.span_sum(18, *[G.ann(G.span_sum(18, W6[a], W6[b]), 18) for a, b in pairs(YPTS)]), 18)]
    A6_ = [[list(r) for r in a] for a in A6]
    B6_ = [[list(r) for r in b] for b in B6]
    used = 0
    for y1, y2 in itertools.combinations(pts, 2):
        T6 = inter64(T6, gens64(A6_, B6_, y1) + gens64(A6_, B6_, y2), 18)
        used += 1
        if not T6:
            break
    print(f"[chk] six-core (P1) over all pairs of P^1(F_64): dim cap = {len(T6)} after {used} pairs ({time.time() - t:.1f}s)")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261208
    t0 = time.time()
    if which in ("hk5", "all"):
        step_hk5()
    if which in ("r1", "k24", "p3", "r2", "check", "all"):
        sv, k24 = step_r1()
        if which in ("k24", "p3", "all"):
            c, F = step_k24(sv, k24)
            if which == "p3" or (which == "all" and sum(sv.values()) >= 20):
                step_p3(c, F)
            elif which == "all":
                print("=== (P3) skipped: sum s_ik(6) <= 19")
        if which in ("r2", "all"):
            step_r2(seed, k24)
        if which in ("check", "all"):
            step_check(k24)
    print("runtime %.1fs" % (time.time() - t0))
