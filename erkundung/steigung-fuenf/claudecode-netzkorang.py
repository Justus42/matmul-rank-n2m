"""Net corank and product relations at HK4, HK5, the thirty F_2 six-cores and the kernel m = 24, l = 25
(task auftrag-claudecode-netzkorang.md).

Call:  python3 claudecode-netzkorang.py [check|s1|s2|q|s3|all]
  check  cross-checks of the GF(2^k) code below against claudecode-kern-24-f4_gf4.py
  s1     net corank: dim N_x = m - rank D(x), D(x) = [C_t x]_t in K^{m x l}, for all x in P^2(F_4) and
         P^2(F_16) (kernel m = 24 additionally P^2(F_32)); the generic corank nu is decided over F_16 for
         m <= 6 and over F_32 for m = 24 (a nonzero form of degree < q does not vanish on all of P^2(F_q));
         jump locus {dim N_x > nu} against the planes nu_t = 0; for l = m: det D(x) over F_2[x0, x1, x2]
  s2     product relations over F_2: D_M with columns vec(A_u M B_u), M in {I, E12, E21}; L = basis of
         ker D_I; dim ker D_I, rank [D_+ L | D_- L]; comparison of T_rel = span [D_+ L | D_- L] with the
         measured cut T_6 (intersection of all pair sums W_yi + W_yk over P^1(F_4)), over F_4
  q      addition: HK4 and HK5 from their integer data over Q (block equations over Z, generic rank of
         D(x) over Q from the grid {0..m}^3)
  s3     gate of step 3 only: prints nu at HK5 and at the kernel m = 24 (step 3 runs only if nu = 0 at
         HK5 and nu >= 1 at the kernel m = 24)
No randomness.

Data and constructions come unchanged from the existing scripts: six-cores via load_w0_cores
(claudecode-kern-24_lib.py), HK4/HK5 via FR.hk (claudecode-kern-24-f4_rahmen.py), kernel m = 24 via
K24.build (claudecode-kern-24.py), F_4 linear algebra and the cut via claudecode-kern-24-f4_gf4.py and
cut_f4 / gens_f4 of claudecode-paartest-sechserkerne.py / claudecode-paartest-f4.py.
New here: a numpy GF(2^k) rank code (k = 2, 4, 5), a small F_2 polynomial determinant, the relation
matrices of s2 and an exact rank over Q (fractions).

Conventions: A_t in K^{3x2}, B_t in K^{2xm}, C_t in K^{mx3}, B_u C_t A_u = delta_tu I_2.  Matrices 3 x m
are vectorised row-major (bit / index i*m + k), as in claudecode-kern-24_lib.py.  N_x = left kernel of
D(x) = {b in K^m : b^T C_t x = 0 for all t} = {b : x b^T in X}.
"""

import importlib.util
import itertools
import sys
from fractions import Fraction
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


PS = load("paartest_sechser", HERE / "claudecode-paartest-sechserkerne.py")
FR, G, L, P, K24 = PS.FR, PS.G, PS.L, PS.P, PS.K24
CORES = PS.CORES


# ------------------------------------------------------------------ GF(2^k) with numpy (new)

class GFq:
    MODS = {2: 0b111, 4: 0b10011, 5: 0b100101}  # x^2+x+1, x^4+x+1, x^5+x^2+1 (primitive)

    def __init__(self, k):
        self.k, self.q = k, 1 << k
        q, mod = self.q, self.MODS[k]
        exp = [0] * (2 * q)
        log = [0] * q
        v = 1
        for i in range(q - 1):
            exp[i] = exp[i + q - 1] = v
            log[v] = i
            v <<= 1
            if v & q:
                v ^= mod
        assert len(set(exp[:q - 1])) == q - 1
        self.MUL = np.zeros((q, q), dtype=np.uint8)
        for a in range(1, q):
            for b in range(1, q):
                self.MUL[a, b] = exp[log[a] + log[b]]
        self.INV = np.zeros(q, dtype=np.uint8)
        for a in range(1, q):
            self.INV[a] = exp[(q - 1 - log[a]) % (q - 1)]

    def rank(self, M):
        M = np.array(M, dtype=np.uint8, copy=True)
        rows, cols = M.shape
        r = 0
        for c in range(cols):
            if r == rows:
                break
            nz = np.nonzero(M[r:, c])[0]
            if nz.size == 0:
                continue
            p = r + nz[0]
            if p != r:
                M[[r, p]] = M[[p, r]]
            M[r] = self.MUL[self.INV[M[r, c]]][M[r]]
            below = np.nonzero(M[r + 1:, c])[0] + r + 1
            if below.size:
                M[below] ^= self.MUL[M[below, c][:, None], M[r][None, :]]
            r += 1
        return r

    def points(self):
        """Normalized points of P^2(F_q): (1, a, b), (0, 1, a), (0, 0, 1)."""
        q = self.q
        pts = [(1, a, b) for a in range(q) for b in range(q)]
        pts += [(0, 1, a) for a in range(q)]
        pts.append((0, 0, 1))
        return pts


GF4, GF16, GF32 = GFq(2), GFq(4), GFq(5)


def net_matrix(Cst, x):
    """D(x) in K^{m x l}: column t = C_t x.  Cst: array (l, m, 3) of 0/1 (F_2 data), x in K^3."""
    l, m, _ = Cst.shape
    D = np.zeros((m, l), dtype=np.uint8)
    for i in range(3):
        if x[i]:
            D ^= (Cst[:, :, i].T * np.uint8(x[i])).astype(np.uint8)
    return D


# ------------------------------------------------------------------ cores

def ints3(M):
    return [[int(v) for v in r] for r in M]


def get_cores(with_four=False):
    """List of (name, A, B, C, m), all entries in F_2 as int lists."""
    out = []
    for mm in (4, 5):
        A, B, C, m, _ = FR.hk(mm)
        out.append((f"HK{mm}", [ints3(a) for a in A], [ints3(b) for b in B], [ints3(c) for c in C], m))
    for i in range(len(CORES)):
        A, B, C = PS.core_abc(i)
        out.append((f"S{i}", [ints3(a) for a in A], [ints3(b) for b in B], [ints3(c) for c in C], 6))
    res, _ = K24.build(CORES[0], verbose=False)
    A, B, C, gs = res[0], res[1], res[2], res[3]
    out.append(("K24", [ints3(a) for a in A], [ints3(b) for b in B], [ints3(c) for c in C], 24))
    if with_four:
        out.append(("K24-4",) + four_copies_core(gs) + (24,))
    return out


def four_copies_core(gs):
    """The four rotated copies of six-core 0 in separate column groups, without the attached pair
    (l = m = 24); same construction as the first part of K24.build, with C_t = c g_i^{-1} placed."""
    A6, B6, C6 = PS.core_abc(0)
    A, B, C = [], [], []
    for i, g in enumerate(gs):
        gi = L.mat_inv(g)
        for a, b, c in zip(A6, B6, C6):
            A.append(L.mat_mul(g, a))
            bb = L.zeros(2, 24)
            cc = L.zeros(24, 3)
            cg = L.mat_mul(c, gi)
            for k in range(6):
                bb[0][6 * i + k], bb[1][6 * i + k] = b[0][k], b[1][k]
                cc[6 * i + k] = cg[k]
            B.append(bb)
            C.append(cc)
    assert L.block_equations_ok(A, B, C)
    return A, B, C


# ------------------------------------------------------------------ F_2 polynomials (sets of exponent tuples)

def pmul(f, g):
    out = set()
    for a in f:
        for b in g:
            out ^= {(a[0] + b[0], a[1] + b[1], a[2] + b[2])}
    return out


def det_poly(Cst):
    """det D(x) over F_2[x0, x1, x2] by Leibniz (only for l = m <= 6)."""
    l, m, _ = Cst.shape
    assert l == m
    E = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    ent = [[{E[i] for i in range(3) if Cst[t, k, i]} for t in range(l)] for k in range(m)]
    tot = set()

    def rec(k, used, acc):
        nonlocal tot
        if k == m:
            tot ^= acc
            return
        for t in range(l):
            if t in used or not ent[k][t]:
                continue
            nxt = pmul(acc, ent[k][t])
            if nxt:
                rec(k + 1, used | {t}, nxt)

    rec(0, frozenset(), {(0, 0, 0)})
    return tot


def nu_form(a):
    """Linear form nu with kernel im A (A 3x2 of rank 2 over F_2): cross product of the columns."""
    c0 = [a[i][0] for i in range(3)]
    c1 = [a[i][1] for i in range(3)]
    n = [(c0[1] * c1[2] + c0[2] * c1[1]) % 2, (c0[2] * c1[0] + c0[0] * c1[2]) % 2,
         (c0[0] * c1[1] + c0[1] * c1[0]) % 2]
    assert any(n)
    return n


def on_plane(n, x):
    v = 0
    for i in range(3):
        if n[i]:
            v ^= int(x[i])
    return v == 0


# ------------------------------------------------------------------ check

def selfcheck():
    print("=== check: GF(2^k) code")
    rng_cores = get_cores()
    name, A, B, C, m = rng_cores[-1]
    Cst = np.array(C, dtype=np.uint8)
    ok = True
    for x in GF4.points():
        D = net_matrix(Cst, x)
        ok &= GF4.rank(D) == G.rank(D)
    print("[chk] K24: rank D(x) over F_4 (new code, k = 2) == claudecode-kern-24-f4_gf4.py at all 21 points:", ok)
    # F_4 inside F_16 and F_32-free sanity: rank of random-free deterministic F_2 matrices equal over all fields
    ok = all(GF4.rank(net_matrix(Cst, x)) == GF16.rank(net_matrix(Cst, x)) == GF32.rank(net_matrix(Cst, x))
             for x in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)])
    print("[chk] K24: ranks at the seven F_2-points equal over F_4, F_16, F_32:", ok)
    # multiplication tables are fields: associativity on a sample, every nonzero element invertible
    for Fq in (GF4, GF16, GF32):
        q = Fq.q
        inv_ok = all(Fq.MUL[a, Fq.INV[a]] == 1 for a in range(1, q))
        assoc = all(Fq.MUL[Fq.MUL[a, b], c] == Fq.MUL[a, Fq.MUL[b, c]]
                    for a in range(q) for b in range(q) for c in range(0, q, 3))
        distr = all(Fq.MUL[a, b ^ c] == Fq.MUL[a, b] ^ Fq.MUL[a, c]
                    for a in range(q) for b in range(q) for c in range(0, q, 3))
        print(f"[chk] GF({q}): inverses {inv_ok}, associativity {assoc}, distributivity {distr}")
    # F_4 encoding identical: w = 2, w^2 = 3
    print("[chk] GF(4) table == claudecode-kern-24-f4_gf4.MUL:", bool(np.array_equal(GF4.MUL, G.MUL)))
    # nullity via F_4 code equals left kernel computed from X: dim {b : x b^T in X} at K24, F_4-points
    F = FR.Frame(A, B, C, m, "k24")
    ok = all(F.E[tuple(x)].shape[0] == m - G.rank(net_matrix(Cst, x)) for x in F.xpts)
    print("[chk] K24: m - rank D(x) == dim E'_x of FR.Frame (b with x b^T in X) at all F_4-points:", ok)


# ------------------------------------------------------------------ step 1

def corank_table(Cst, m, Fq):
    pts = Fq.points()
    vals = [m - Fq.rank(net_matrix(Cst, x)) for x in pts]
    hist = {}
    for v in vals:
        hist[v] = hist.get(v, 0) + 1
    return pts, vals, dict(sorted(hist.items()))


def step1():
    print("=== S1: net corank dim N_x = m - rank D(x)")
    t0 = time.time()
    summary = []
    for name, A, B, C, m in get_cores(with_four=True):
        l = len(A)
        Cst = np.array(C, dtype=np.uint8)
        nus = [nu_form(a) for a in A]
        big = np.hstack([Cst[t] for t in range(l)])  # m x 3l, columns C_t e_i
        line = f"[s1] {name}: m = {m}, l = {l}, common left kernel of all C_t: {m - G.rank(big)}"
        res = {}
        fields = [("F4", GF4), ("F16", GF16)] + ([("F32", GF32)] if m > 15 else [])
        gen = None
        for lab, Fq in fields:
            pts, vals, hist = corank_table(Cst, m, Fq)
            res[lab] = (min(vals), hist, pts, vals)
            line += f" | {lab}: min {min(vals)}, distribution {hist}"
        print(line)
        # the largest field used decides the generic corank (minors have degree <= min(m, l) < q)
        lab_dec = fields[-1][0]
        gen = res[lab_dec][0]
        for lab, Fq in fields[:2]:
            _, _, pts, vals = res[lab]
            jump = {x for x, v in zip(pts, vals) if v > gen}
            planes = {x for x in pts if any(on_plane(n, x) for n in nus)}
            print(f"[s1] {name} {lab}: generic corank {gen} (decided over {lab_dec}); jump locus "
                  f"(dim N_x > {gen}) {len(jump)} points, union of the planes nu_t = 0 {len(planes)} points, "
                  f"jump within planes: {jump <= planes}, planes within jump: {planes <= jump}")
        if l == m and m <= 6:
            det = det_poly(Cst)
            prod = {(0, 0, 0)}
            for n in nus:
                prod = pmul(prod, {e for e, c in zip([(1, 0, 0), (0, 1, 0), (0, 0, 1)], n) if c})
            print(f"[s1] {name}: det D(x) over F_2[x] has {len(det)} monomials (det == 0: {not det}); "
                  f"prod_t nu_t has {len(prod)} monomials; distinct planes {len({tuple(n) for n in nus})} of {l}")
            summary.append((name, m, l, res["F4"][0], res["F16"][0], None, gen, not det))
        elif l == m:
            summary.append((name, m, l, res["F4"][0], res["F16"][0], res["F32"][0], gen, gen > 0))
        else:
            summary.append((name, m, l, res["F4"][0], res["F16"][0], res["F32"][0], gen, None))
    print("[s1] summary (name, m, l, min F_4, min F_16, min F_32, generic corank, det == 0 for l = m):")
    for s_ in summary:
        print("[s1]  ", s_)
    print(f"[s1] time {time.time() - t0:.1f}s")


# ------------------------------------------------------------------ addition: HK4, HK5 over Q

def rank_q(M):
    """Exact rank over Q (Fractions)."""
    M = [[Fraction(v) for v in r] for r in M]
    r = 0
    if not M:
        return 0
    for c in range(len(M[0])):
        p_ = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p_ is None:
            continue
        M[r], M[p_] = M[p_], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r


def int_mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def step_q():
    """HK4/HK5 from the integer data of claudecode-kern-24-schritt3.load_hk, split over Q.
    Generic rank of D(x) over Q = max over the grid {0..m}^3 (every minor has degree <= m)."""
    print("=== Q: HK4 and HK5 over Q (addition)")
    S3 = load("k24s3_q", HERE / "claudecode-kern-24-schritt3.py")
    for m in (4, 5):
        terms = S3.load_hk(m)
        A, B, C = [], [], []
        tot = 0
        for u, v, w in terms:
            rk = rank_q(u)
            tot += rk
            if rk == 2:
                A.append(u)
                B.append(v)
                C.append([list(r) for r in zip(*w)])  # C_t = w^T, m x 3
        l = len(A)
        blk = all(int_mul(int_mul(B[u], C[t]), A[u]) == [[int(t == u), 0], [0, int(t == u)]]
                  for t in range(l) for u in range(l))
        # same blocks as over F_2?
        A2, B2, C2, m2, _ = FR.hk(m)
        same = [[[a % 2 for a in r] for r in X] for X in A] == [ints3(a) for a in A2] and \
               [[[a % 2 for a in r] for r in X] for X in C] == [ints3(c) for c in C2]
        best, hist = 0, {}
        for x in itertools.product(range(m + 1), repeat=3):
            if not any(x):
                continue
            D = [[sum(C[t][k][i] * x[i] for i in range(3)) for t in range(l)] for k in range(m)]
            r = rank_q(D)
            best = max(best, r)
            hist[m - r] = hist.get(m - r, 0) + 1
        print(f"[q] HK{m}: {len(terms)} terms, l over Q = {l}, Delta_A over Q = {tot - 6 * m}, "
              f"block equations over Z: {blk}, blocks reduce mod 2 to those of FR.hk: {same}")
        print(f"[q] HK{m}: max rank D(x) over the grid {{0..{m}}}^3 = {best}, generic corank over Q = {m - best}, "
              f"det D(x) == 0 over Q: {best < m}; corank distribution on the grid {dict(sorted(hist.items()))}")


# ------------------------------------------------------------------ step 3 (gate only)

def step3_gate():
    """The task runs step 3 only if nu = 0 at HK5 and nu >= 1 at the kernel m = 24."""
    print("=== S3: gate")
    for name, A, B, C, m in get_cores():
        if name not in ("HK5", "K24"):
            continue
        Cst = np.array(C, dtype=np.uint8)
        Fq = GF16 if name == "HK5" else GF32
        _, vals, _ = corank_table(Cst, m, Fq)
        print(f"[s3] {name}: generic corank nu = {min(vals)}")
    print("[s3] condition of the task (nu = 0 at HK5 and nu >= 1 at K24) is checked against these values; "
          "the syzygy computation of step 3 is not part of this script")


# ------------------------------------------------------------------ step 2

M_I = [[1, 0], [0, 1]]
M_P = [[0, 1], [0, 0]]  # E12
M_M = [[0, 0], [1, 0]]  # E21


def relation_data(A, B, m):
    l = len(A)
    vI = [L.vec_mat(L.mat_mul(L.mat_mul(a, M_I), b)) for a, b in zip(A, B)]
    vP = [L.vec_mat(L.mat_mul(L.mat_mul(a, M_P), b)) for a, b in zip(A, B)]
    vM = [L.vec_mat(L.mat_mul(L.mat_mul(a, M_M), b)) for a, b in zip(A, B)]
    # rows of D_I (3m x l): coordinate j -> bit u if coordinate j of vec(A_u B_u) is 1
    rows = []
    for j in range(3 * m):
        r = 0
        for u in range(l):
            if vI[u] >> j & 1:
                r |= 1 << u
        rows.append(r)
    H = L.nullspace(rows, l)  # h in F_2^l with sum_u h_u vec(A_u B_u) = 0
    for h in H:
        acc = 0
        for u in range(l):
            if h >> u & 1:
                acc ^= vI[u]
        assert acc == 0
    DP, DM = [], []
    for h in H:
        p = q = 0
        for u in range(l):
            if h >> u & 1:
                p ^= vP[u]
                q ^= vM[u]
        DP.append(p)
        DM.append(q)
    rkP, rkM = L.rank(DP), L.rank(DM)
    Trel = L.Basis(DP + DM).vectors()
    return H, rkP, rkM, Trel, L.rank(vI)


def bits_to_f4(vecs, n):
    return np.array([[v >> j & 1 for j in range(n)] for v in vecs], dtype=np.uint8).reshape(-1, n)


def step2():
    print("=== S2: product relations over F_2")
    t0 = time.time()
    hist = {}
    for name, A, B, C, m in get_cores():
        l = len(A)
        H, rkP, rkM, Trel, rkI = relation_data(A, B, m)
        n = 3 * m
        T6 = PS.cut_f4(A, B, m)
        Tr = bits_to_f4(Trel, n)
        dT, dR = T6.shape[0], Tr.shape[0]
        if dR:
            dsum = G.rank(np.vstack([T6, Tr])) if dT else dR
        else:
            dsum = dT
        incl = dsum == dT
        equal = incl and dR == dT
        in_X = all(not any(L.dot(v, L.vec_mat(L.mat_T(c))) for c in C) for v in Trel)
        print(f"[s2] {name}: m = {m}, l = {l}, rank D_I = {rkI}, dim ker D_I = {len(H)}, "
              f"rank D_+L = {rkP}, rank D_-L = {rkM}, rank [D_+L | D_-L] = {dR}, "
              f"cut over P^1(F_4) = {dT}, T_rel in cut: {incl}, T_rel == cut: {equal}, T_rel in X: {in_X}, "
              f"ker D_I basis (bit u = block u): {[format(h, '0' + str(l) + 'b')[::-1] for h in H]}")
        if name.startswith("S") or name.startswith("HK"):
            key = (len(H), dR, dT, equal)
            hist.setdefault(key, []).append(name)
        if name in ("S0", "K24") and H:
            print(f"[s2] {name}: basis of T_rel as 3 x m matrices (rows separated by '|'): "
                  f"{['|'.join(format(v >> (i * m) & ((1 << m) - 1), '0' + str(m) + 'b')[::-1] for i in range(3)) for v in Trel]}")
    print("[s2] (dim ker D_I, rank [D_+L|D_-L], cut F_4, T_rel == cut) -> cores:")
    for k, v in sorted(hist.items()):
        print(f"[s2]   {k}: {len(v)} cores: {v}")
    print(f"[s2] time {time.time() - t0:.1f}s")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    t_all = time.time()
    if which in ("check", "all"):
        selfcheck()
    if which in ("s1", "all"):
        step1()
    if which in ("s2", "all"):
        step2()
    if which in ("q", "all"):
        step_q()
    if which in ("s3", "all"):
        step3_gate()
    print("runtime %.1fs" % (time.time() - t_all))
