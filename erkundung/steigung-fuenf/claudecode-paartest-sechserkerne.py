"""Cut test (P1) at the six-cores of w0_m6_f2.txt (task auftrag-claudecode-paartest-sechserkerne.md).

Call:  python3 claudecode-paartest-sechserkerne.py [s1|s2|s3|s4|extra|all]
  s1     six-core index 0 alone: dim of the intersection of all pair sums W_yi + W_yk over all pairs of
         P^1(F_4), P^1(F_16), P^1(F_64); comparison with the share 2 per column group at the kernel m = 24
  s2     all thirty six-cores: dim W_0 (over F_2), cut over F_4, cut over F_16 (and over F_64)
  s3     controls: HK4 and HK5, cut over the ten pairs of P^1(F_4) (and over P^1(F_16))
  s4     for every six-core with cut 0 over F_4 (if any): kernel m = 24, l = 25 built from it as in
         claudecode-kern-24.py, cut over F_4
  extra  kernel m = 24 from six-core index 0: cut over all pairs of P^1(F_16)
No randomness.

All F_4 linear algebra and W_y over F_4 come unchanged from claudecode-paartest-f4.py (gens_f4, cap_all,
pair_table) and claudecode-kern-24-f4_gf4.py; F_64 comes unchanged from claudecode-paartest-f4.py
(gens64, inter64, f4_to_64).  New here is only a small table-based GF(2^k) code, used for F_16, which is
not a subfield of F_64.  It is cross-checked against the F_4 code (k = 2 and F_4 inside F_16) and the
F_64 code (k = 6) of claudecode-paartest-f4.py.

Notation as in claudecode-paartest-f4.py: y in K^{1x2}, w_y = (y_1, y_0), W_y = span_t A_t w_y y B_t in
K^{3 x m} (row-major), cut = dim of the intersection over the chosen pairs of W_yi + W_yk.
"""

import importlib.util
import itertools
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


P = load("paartest", HERE / "claudecode-paartest-f4.py")
FR, G, L = P.FR, P.G, P.L
K24 = load("k24main", HERE / "claudecode-kern-24.py")
CORES = L.load_w0_cores(K24.W0_FILE)


# ------------------------------------------------------------------ GF(2^k), table based (new)

class GF:
    MODS = {2: 0b111, 4: 0b10011, 6: 0b1000011}  # x^2+x+1, x^4+x+1, x^6+x+1 (all primitive)

    def __init__(self, k):
        self.k, self.q = k, 1 << k
        mod = self.MODS[k]
        self.exp = [0] * (2 * self.q)
        self.log = [0] * self.q
        v = 1
        for i in range(self.q - 1):
            self.exp[i] = self.exp[i + self.q - 1] = v
            self.log[v] = i
            v <<= 1
            if v & self.q:
                v ^= mod
        assert len(set(self.exp[:self.q - 1])) == self.q - 1

    def mul(self, a, b):
        return 0 if a == 0 or b == 0 else self.exp[self.log[a] + self.log[b]]

    def inv(self, a):
        return self.exp[self.q - 1 - self.log[a]]

    def omega(self):
        """Element of order 3 (F_4 inside this field); needs 3 | q - 1."""
        e = (self.q - 1) // 3
        w = self.exp[e]
        assert self.mul(w, w) ^ w == 1
        return w

    def f4(self, v):
        w = self.omega()
        return [0, 1, w, self.mul(w, w)][v]

    def points(self):
        return [(0, 1)] + [(1, a) for a in range(self.q)]

    def rref(self, rows):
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
            iv = self.inv(M[r][c])
            M[r] = [self.mul(iv, x) for x in M[r]]
            for i in range(len(M)):
                if i != r and M[i][c]:
                    f = M[i][c]
                    M[i] = [x ^ self.mul(f, z) for x, z in zip(M[i], M[r])]
            piv.append(c)
            r += 1
            if r == len(M):
                break
        return M[:r], piv

    def rank(self, rows):
        return len(self.rref(rows)[1])

    def null(self, rows, n):
        """Basis of {z : rows . z = 0} (standard dot product)."""
        if not rows:
            return [[int(i == j) for j in range(n)] for i in range(n)]
        R, piv = self.rref(rows)
        sp = set(piv)
        out = []
        for f in (c for c in range(n) if c not in sp):
            z = [0] * n
            z[f] = 1
            for i, p in enumerate(piv):
                z[p] = R[i][f]
            out.append(z)
        return out

    def gens(self, A, B, y):
        """Rows vec(A_t w_y y B_t); A, B with entries in F_2 (or already in this field)."""
        w = (y[1], y[0])
        rows = []
        for a, b in zip(A, B):
            aw = [self.mul(a[i][0], w[0]) ^ self.mul(a[i][1], w[1]) for i in range(3)]
            yb = [self.mul(y[0], b[0][k]) ^ self.mul(y[1], b[1][k]) for k in range(len(b[0]))]
            rows.append([self.mul(p_, q_) for p_ in aw for q_ in yb])
        return rows

    def inter(self, T, rows, n):
        """Basis of span(T) cap span(rows)."""
        if not T:
            return []
        Tb = self.rref(T)[0]
        k = len(Tb)
        cols = [[r[j] for r in Tb + rows] for j in range(n)]
        out = []
        for z in self.null(cols, k + len(rows)):
            v = [0] * n
            for c, t in zip(z[:k], Tb):
                if c:
                    v = [a ^ self.mul(c, b) for a, b in zip(v, t)]
            out.append(v)
        return self.rref(out)[0] if out else []

    def cut(self, A, B, m, ys, start=None):
        """Intersection of all pair sums W_yi + W_yk over the pairs of ys, incrementally.
        start: optional basis to start from (must contain the true intersection)."""
        n = 3 * m
        T = start if start is not None else [[int(i == j) for j in range(n)] for i in range(n)]
        g = {y: self.gens(A, B, y) for y in ys}
        for a, b in itertools.combinations(ys, 2):
            T = self.inter(T, g[a] + g[b], n)
            if not T:
                break
        return T


F16 = GF(4)
F4X = GF(2)
F64X = GF(6)


def ints(M):
    return [[int(v) for v in r] for r in M]


# ------------------------------------------------------------------ F_4 helpers (calling paartest-f4.py)

def cut_f4(A, B, m, ys=P.YPTS):
    W = {y: G.basis(P.gens_f4(A, B, y)) for y in ys}
    PS = [G.span_sum(3 * m, W[a], W[b]) for a, b in P.pairs(ys)]
    T = G.ann(G.span_sum(3 * m, *[G.ann(S_, 3 * m) for S_ in PS]), 3 * m)
    dcap, _ = P.cap_all(PS, 3 * m)
    assert dcap == T.shape[0]
    return T


def core_abc(i):
    core = CORES[i]
    return [b[0] for b in core], [b[1] for b in core], [b[2] for b in core]


def dim_w0(A, B):
    return G.rank(np.vstack([P.gens_f4(A, B, y) for y in P.F2PTS]))


def cut_f16(A, B, m, T4=None):
    """Cut over all pairs of P^1(F_16); start from the F_4-cut embedded (F_4 points are among them)."""
    start = None if T4 is None else [[F16.f4(int(v)) for v in r] for r in T4]
    return F16.cut(A, B, m, F16.points(), start)


def cut_f64(A, B, m, T4):
    """Cut over all pairs of P^1(F_64) with the F_64 code of claudecode-paartest-f4.py."""
    Tl = [[P.f4_to_64(int(v)) for v in r] for r in T4]
    pts = [(0, 1)] + [(1, a) for a in range(64)]
    for y1, y2 in itertools.combinations(pts, 2):
        if not Tl:
            break
        Tl = P.inter64(Tl, P.gens64(A, B, y1) + P.gens64(A, B, y2), 3 * m)
    return Tl


# ------------------------------------------------------------------ field code cross-checks

def selfcheck():
    print("=== self-check of the new GF(2^k) code")
    A, B, C = core_abc(0)
    m = 6
    # k = 2 against the F_4 code: ranks of pair matrices and the cut over the ten F_4-pairs
    ok = True
    for y1, y2 in P.pairs(P.YPTS):
        r_old = G.rank(np.vstack([P.gens_f4(A, B, y1), P.gens_f4(A, B, y2)]))
        r_new = F4X.rank(F4X.gens(A, B, y1) + F4X.gens(A, B, y2))
        ok &= r_old == r_new
    print("[chk] GF(4) code (k = 2, same encoding 2 = w) vs claudecode-kern-24-f4_gf4.py: pair ranks equal:", ok)
    print("[chk] GF(4) code: cut over the ten F_4-pairs =", len(F4X.cut(A, B, m, P.YPTS)),
          "| old code:", cut_f4(A, B, m).shape[0])
    # F_4 inside F_16
    ys = [(F16.f4(a), F16.f4(b)) for a, b in P.YPTS]
    print("[chk] F_16 code at the five F_4-points embedded (w = a^5): cut =", len(F16.cut(A, B, m, ys)))
    # k = 6 against the F_64 code of claudecode-paartest-f4.py
    ok = all(F64X.rank(F64X.gens(A, B, (0, 1)) + F64X.gens(A, B, (1, a))) ==
             P.rank64(P.gens64(A, B, (0, 1)) + P.gens64(A, B, (1, a))) for a in range(64))
    print("[chk] GF(64) code (k = 6) vs F_64 code of claudecode-paartest-f4.py, ranks at pairs ((0,1),(1,a)):", ok)
    T4 = cut_f4(A, B, m)
    t1 = len(cut_f64(A, B, m, T4))
    t2 = len(F64X.cut(A, B, m, F64X.points(), [[P.f4_to_64(int(v)) for v in r] for r in T4]))
    print(f"[chk] six-core 0, cut over all pairs of P^1(F_64): old code {t1}, new code {t2}")
    # new code from scratch (no start space) over F_16
    print("[chk] six-core 0, cut over all pairs of P^1(F_16) without start space:",
          len(F16.cut(A, B, m, F16.points())))


# ------------------------------------------------------------------ step 1

def step1():
    print("=== S1: six-core index 0")
    A, B, C = core_abc(0)
    A_, B_, C_, m6 = FR.sechserkern(0)
    print("[s1] core 0 here == FR.sechserkern(0):", (A, B, C) == (A_, B_, C_))
    T4 = cut_f4(A, B, 6)
    T16 = cut_f16(A, B, 6, T4)
    T64 = cut_f64(A, B, 6, T4)
    print(f"[s1] cut over the 10 pairs of P^1(F_4): {T4.shape[0]}")
    print(f"[s1] cut over the {17 * 16 // 2} pairs of P^1(F_16): {len(T16)}")
    print(f"[s1] cut over the {65 * 64 // 2} pairs of P^1(F_64): {len(T64)}")
    print("[s1] F_4-cut basis (3x6 row-major, 2 = w):", ints(T4))
    print("[s1] F_4-cut is Frobenius-stable:", G.rank(np.vstack([T4, G.FROB[T4]])) == T4.shape[0])
    # compare with the kernel m = 24: cut inside column group i vs g_i * (six-core cut) placed in group i
    res, _ = K24.build(CORES[0], verbose=False)
    A24, B24, C24, gs = res[0], res[1], res[2], res[3]
    T24 = cut_f4(A24, B24, 24)
    print(f"[s1] kernel m = 24 (core 0): cut over F_4 = {T24.shape[0]}")
    for gi, g in enumerate(gs):
        mask = np.zeros(72, bool)
        for i in range(3):
            mask[i * 24 + 6 * gi:i * 24 + 6 * gi + 6] = True
        grp = np.eye(72, dtype=np.uint8)[mask]
        Ti = G.intersect(T24, grp, 72)
        g8 = np.array(g, dtype=np.uint8)
        img = []
        for v in T4:
            N = G.matmul(g8, v.reshape(3, 6))  # g_i N, 3 x 6
            big = np.zeros((3, 24), np.uint8)
            big[:, 6 * gi:6 * gi + 6] = N
            img.append(big.reshape(-1))
        img = np.array(img, dtype=np.uint8)
        same = G.rank(np.vstack([Ti, img])) == Ti.shape[0] == img.shape[0] == G.rank(img)
        print(f"[s1]   column group {gi}: dim(cut cap group) = {Ti.shape[0]}, "
              f"equal to g_{gi} * (six-core cut) placed in group {gi}: {same}")
    return T4


# ------------------------------------------------------------------ step 2

def step2():
    print("=== S2: all thirty six-cores")
    print(f"[s2] number of cores read: {len(CORES)}")
    rows = []
    t = time.time()
    for i in range(len(CORES)):
        A, B, C = core_abc(i)
        blk = L.block_equations_ok(A, B, C)
        w0 = dim_w0(A, B)
        T4 = cut_f4(A, B, 6)
        T16 = cut_f16(A, B, 6, T4)
        T64 = cut_f64(A, B, 6, T4)
        f2 = cut_f4(A, B, 6, P.F2PTS).shape[0]
        rows.append((i, w0, T4.shape[0], len(T16), len(T64)))
        print(f"[s2] core {i:2d}: block eqs {blk}, dim W_0 = {w0}, cut F_2-pairs = {f2}, "
              f"cut F_4 = {T4.shape[0]}, cut F_16 = {len(T16)}, cut F_64 = {len(T64)}")
    hist = {}
    for r in rows:
        hist[r[2:]] = hist.get(r[2:], 0) + 1
    print("[s2] (cut F_4, cut F_16, cut F_64) -> number of cores:", dict(sorted(hist.items())))
    print(f"[s2] cores with cut 0 over F_4: {[r[0] for r in rows if r[2] == 0]}")
    print(f"[s2] cores with cut 0 over F_16: {[r[0] for r in rows if r[3] == 0]}")
    print(f"[s2] time {time.time() - t:.1f}s")
    return rows


# ------------------------------------------------------------------ step 3

def step3():
    print("=== S3: controls HK4, HK5")
    for mm in (4, 5):
        A, B, C, m, frame = FR.hk(mm)
        W, r = P.pair_table(A, B, m, P.YPTS, f"hk{mm}")
        T4 = cut_f4(A, B, m)
        print(f"[s3] HK{mm}: m = {m}, l = {len(A)}, rank-one frame terms {len(frame)}, "
              f"cut over the ten pairs of P^1(F_4) = {T4.shape[0]}")
        A_ = [[[int(v) for v in r] for r in a] for a in A]
        B_ = [[[int(v) for v in r] for r in b] for b in B]
        print(f"[s3] HK{mm}: cut over all pairs of P^1(F_16) (new code, from scratch) = "
              f"{len(F16.cut(A_, B_, m, F16.points()))}")


# ------------------------------------------------------------------ step 4

def step4(rows):
    print("=== S4: kernel m = 24 from six-cores with cut 0 over F_4")
    zero = [r[0] for r in rows if r[2] == 0]
    if not zero:
        print("[s4] no six-core has cut 0 over F_4; step 4 not run")
        return
    for i in zero:
        res, _ = K24.build(CORES[i], verbose=False)
        A24, B24 = res[0], res[1]
        print(f"[s4] core {i}: kernel built, blocks {len(A24)}, block eqs {L.block_equations_ok(res[0], res[1], res[2])}")
        print(f"[s4] core {i}: kernel cut over F_4 = {cut_f4(A24, B24, 24).shape[0]}")


# ------------------------------------------------------------------ extra

def extra():
    print("=== extra: kernel m = 24 (core 0), cut over all pairs of P^1(F_16)")
    res, _ = K24.build(CORES[0], verbose=False)
    A24, B24 = res[0], res[1]
    t = time.time()
    T4 = cut_f4(A24, B24, 24)
    T16 = cut_f16(A24, B24, 24, T4)
    print(f"[ext] kernel cut over F_4 = {T4.shape[0]}, over all 136 pairs of P^1(F_16) = {len(T16)} "
          f"({time.time() - t:.1f}s)")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    t0 = time.time()
    if which in ("all", "check"):
        selfcheck()
    if which in ("s1", "all"):
        step1()
    rows = None
    if which in ("s2", "s4", "all"):
        rows = step2()
    if which in ("s3", "all"):
        step3()
    if which in ("s4", "all"):
        step4(rows)
    if which in ("extra", "all"):
        extra()
    print("runtime %.1fs" % (time.time() - t0))
