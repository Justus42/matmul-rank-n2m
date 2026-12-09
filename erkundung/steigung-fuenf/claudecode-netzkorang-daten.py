"""Net corank at further cores (task auftrag-claudecode-netzkorang-daten.md).

Call:  python3 claudecode-netzkorang-daten.py [check|s1|s2|s3|s4|all]
  check  field tables GF(2^k), k = 2..7; ranks of the new code against claudecode-netzkorang.py
  s1     direct sums in separate column groups: HK4 + HK5, HK5 + S0, S0 + S1
  s2     sub-cores: delete j core triples (j = 1, 2, 3) from HK5, S0 (all choices) and the kernel
         m = 24 (j = 1 all, j = 2 all, j = 3 a fixed sample plus structured choices); additionally
         HK5 over Q and the generic right kernel of D(x) (which columns can be dropped)
  s3     more attached pairs after Fable 3.2: c rotated copies of six-cores, p new rank-two pairs
         (A_p, B_p) touching the copies; T_1 + ... + T_p + F direct is checked, all C_t are solved anew,
         block equations, M_u independence and dim X are checked exactly; then nu
  s4     polynomial left kernel vector at l = m: smallest degree e of b(x) != 0 with
         b(x)^T C_t x == 0 for all t, over F_2 (HK4, HK5, all thirty six-cores) and over Q (HK4, HK5)

Generic corank nu = m - generic rank of D(x) = [C_t x]_t.  An r-minor is a form of degree r over F_2;
a nonzero form of degree < q does not vanish on all of P^2(F_q).  So nu = min over P^2(F_q) of
m - rank D(x) as soon as q > min(m, l).  Every value below is decided this way (full scan, or a scan
stopped early at a point where a proven lower bound is attained).  No randomness except a fixed-seed
sample of index sets in s2 (random.Random(2026)).

Data and constructions come from the existing scripts: six-cores (CORES, core_abc), HK4/HK5 (FR.hk),
kernel m = 24 (K24.build), integer HK data (claudecode-kern-24-schritt3.load_hk), F_2 tools
(claudecode-kern-24_lib.py), GF(2^k) rank and net matrix (claudecode-netzkorang.py).
"""

import importlib.util
import itertools
import random
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


NK = load("netzkorang", HERE / "claudecode-netzkorang.py")
PS, FR, L, K24 = NK.PS, NK.FR, NK.L, NK.K24
CORES = NK.CORES
net_matrix, ints3 = NK.net_matrix, NK.ints3


class GFk(NK.GFq):
    MODS = dict(NK.GFq.MODS)
    MODS.update({3: 0b1011, 6: 0b1000011, 7: 0b10000011})  # x^3+x+1, x^6+x+1, x^7+x+1 (primitive)


GF = {k: GFk(k) for k in (2, 3, 4, 5, 6, 7)}


def field_for(n):
    """Smallest table field GF(2^k), k >= 4, with q > n."""
    for k in (4, 5, 6, 7):
        if (1 << k) > n:
            return GF[k]
    raise ValueError(n)


def corank_scan(Cst, m, Fq, lower=None):
    """min over P^2(F_q) of m - rank D(x), with the distribution; stops early if `lower` is attained
    (then the distribution is partial).  Returns (min, hist, points scanned, full)."""
    best, hist, n = None, {}, 0
    for x in Fq.points():
        v = m - Fq.rank(net_matrix(Cst, x))
        n += 1
        hist[v] = hist.get(v, 0) + 1
        if best is None or v < best:
            best = v
        if lower is not None and best == lower:
            return best, dict(sorted(hist.items())), n, False
    return best, dict(sorted(hist.items())), n, True


def nu_of(C, m, lower=None):
    Cst = np.array(C, dtype=np.uint8)
    l = Cst.shape[0]
    Fq = field_for(min(m, l))
    nu, hist, n, full = corank_scan(Cst, m, Fq, lower)
    return nu, hist, n, full, Fq.q


# ------------------------------------------------------------------ cores

def hk(mm):
    A, B, C, m, _ = FR.hk(mm)
    return [ints3(a) for a in A], [ints3(b) for b in B], [ints3(c) for c in C], m


def six(i):
    A, B, C = PS.core_abc(i)
    return [ints3(a) for a in A], [ints3(b) for b in B], [ints3(c) for c in C], 6


def k24(i=0):
    res, _ = K24.build(CORES[i], verbose=False)
    A, B, C = res[0], res[1], res[2]
    return [ints3(a) for a in A], [ints3(b) for b in B], [ints3(c) for c in C], 24


def direct_sum(*cores):
    """Cores on separate column groups: B, C padded with zeros."""
    M = sum(c[3] for c in cores)
    A, B, C = [], [], []
    off = 0
    for a_, b_, c_, m in cores:
        for a, b, c in zip(a_, b_, c_):
            A.append(a)
            bb = L.zeros(2, M)
            cc = L.zeros(M, 3)
            for k in range(m):
                bb[0][off + k], bb[1][off + k] = b[0][k], b[1][k]
                cc[off + k] = list(c[k])
            B.append(bb)
            C.append(cc)
        off += m
    assert L.block_equations_ok(A, B, C)
    return A, B, C, M


def sub_core(core, drop):
    A, B, C, m = core
    keep = [t for t in range(len(A)) if t not in drop]
    A2, B2, C2 = [A[t] for t in keep], [B[t] for t in keep], [C[t] for t in keep]
    assert L.block_equations_ok(A2, B2, C2)
    return A2, B2, C2, m


# ------------------------------------------------------------------ check

def selfcheck():
    print("=== check")
    for k, F in GF.items():
        q = F.q
        inv = all(F.MUL[a, F.INV[a]] == 1 for a in range(1, q))
        ass = all(F.MUL[F.MUL[a, b], c] == F.MUL[a, F.MUL[b, c]] for a in range(q) for b in range(q)
                  for c in range(0, q, 5))
        dis = all(F.MUL[a, b ^ c] == F.MUL[a, b] ^ F.MUL[a, c] for a in range(q) for b in range(q)
                  for c in range(0, q, 5))
        print(f"[chk] GF({q}): inverses {inv}, associativity {ass}, distributivity {dis}, "
              f"points of P^2 {len(F.points())} (= q^2+q+1: {len(F.points()) == q * q + q + 1})")
    for k in (2, 4, 5):
        print(f"[chk] GF({1 << k}) table identical to claudecode-netzkorang.py: "
              f"{bool(np.array_equal(GF[k].MUL, {2: NK.GF4, 4: NK.GF16, 5: NK.GF32}[k].MUL))}")
    A, B, C, m = k24()
    nu, hist, n, full, q = nu_of(C, m)
    print(f"[chk] K24 recomputed: nu = {nu} over P^2(F_{q}), distribution {hist} (previous report: 5, "
          f"{{5: 1051, 7: 4, 8: 1, 9: 1}})")
    # embedding check: ranks at F_2-points agree over all fields
    Cst = np.array(C, dtype=np.uint8)
    ok = all(len({GF[k].rank(net_matrix(Cst, x)) for k in GF}) == 1
             for x in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)])
    print(f"[chk] K24: ranks at the seven F_2-points equal over GF(4) ... GF(128): {ok}")
    # rank code against a plain F_2 rank on F_2-points
    ok = all(GF[7].rank(net_matrix(Cst, x)) == L.rank([sum((int(net_matrix(Cst, x)[k, t]) << k)
                                                          for k in range(m)) for t in range(len(A))])
             for x in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)])
    print(f"[chk] K24: GF(128) rank == F_2 bit rank at the seven F_2-points: {ok}")


# ------------------------------------------------------------------ step 1

def step1():
    print("=== S1: direct sums in separate column groups")
    t0 = time.time()
    H4, H5, S0, S1 = hk(4), hk(5), six(0), six(1)
    for name, parts in (("HK4+HK5", (H4, H5)), ("HK5+S0", (H5, S0)), ("S0+S1", (S0, S1)),
                        ("HK4+HK5+S0", (H4, H5, S0))):
        A, B, C, m = direct_sum(*parts)
        nu, hist, n, full, q = nu_of(C, m)
        nus = [nu_of(p[2], p[3])[0] for p in parts]
        print(f"[s1] {name}: m = {m}, l = {len(A)}, l - m = {len(A) - m}, block equations True, "
              f"nu = {nu} over P^2(F_{q}) (full scan, {n} points), distribution {hist}; nu of the parts {nus}")
    print(f"[s1] time {time.time() - t0:.1f}s")


# ------------------------------------------------------------------ step 2

def step2():
    print("=== S2: sub-cores (j core triples deleted)")
    t0 = time.time()
    rows = []
    for name, core in (("HK5", hk(5)), ("S0", six(0))):
        A, B, C, m = core
        l = len(A)
        nu0 = nu_of(C, m)[0]
        for j in (1, 2, 3):
            stat = {}
            for drop in itertools.combinations(range(l), j):
                A2, B2, C2, _ = sub_core(core, drop)
                nu, hist, n, full, q = nu_of(C2, m)
                stat.setdefault(nu, []).append(drop)
            print(f"[s2] {name} (nu = {nu0}, m = {m}, l = {l}): j = {j}, l' = {l - j}, l' - m = {l - j - m}, "
                  f"m - l' = {m - l + j}: nu over P^2(F_16) (full scans) -> number of choices "
                  f"{ {k: len(v) for k, v in sorted(stat.items())} }")
            for k, v in sorted(stat.items()):
                print(f"[s2]    nu = {k}: dropped triples (0-based) {v}")
            for k, v in stat.items():
                rows.append((name, m, l - j, l - j - m, k, len(v)))
    # K24
    A, B, C, m = core = k24()
    l = len(A)
    rng = random.Random(2026)
    structured = {2: [(0, 24), (6, 24), (0, 6), (0, 1), (24, 23)],
                  3: [(0, 6, 24), (0, 6, 12), (0, 1, 2), (0, 1, 24), (0, 12, 24)]}
    for j in (1, 2, 3):
        if j == 1:
            drops = [(t,) for t in range(l)]
            label = "all"
        elif j == 2:
            drops = list(itertools.combinations(range(l), 2))
            label = "all"
        else:
            sample = set(tuple(sorted(rng.sample(range(l), 3))) for _ in range(200))
            drops = sorted(sample | set(tuple(sorted(d)) for d in structured[3]))
            label = f"{len(drops)} choices (fixed-seed sample of 200 draws plus 5 structured)"
        stat, nfull = {}, 0
        for drop in drops:
            A2, B2, C2, _ = sub_core(core, drop)
            # lower bound: dropping columns cannot raise the rank, so nu' >= nu(K24) = 5 at every point
            nu, hist, n, full, q = nu_of(C2, m, lower=5)
            nfull += full
            stat.setdefault(nu, []).append(drop)
        print(f"[s2] K24 (nu = 5, m = 24, l = 25): j = {j}, l' = {l - j}, l' - m = {l - j - m}: {label}; "
              f"nu over P^2(F_32) (scan stopped at the bound 5 where attained; full scans: {nfull}) -> "
              f"{ {k: len(v) for k, v in sorted(stat.items())} }")
        for k, v in sorted(stat.items()):
            if k != 5 or len(v) <= 10:
                print(f"[s2]    nu = {k}: dropped blocks (1-based as in kern-24 report) "
                      f"{[tuple(t + 1 for t in d) for d in v]}")
        for k, v in stat.items():
            rows.append(("K24", m, l - j, l - j - m, k, len(v)))
    # K24 without block 25 against K24-4 (four copies with their original C_t, claudecode-netzkorang.py)
    res, _ = K24.build(CORES[0], verbose=False)
    A4, B4, C4 = NK.four_copies_core(res[3])
    A24, B24, C24, _ = sub_core(core, (24,))
    sameA = [ints3(a) for a in A4] == A24
    sameB = [ints3(b) for b in B4] == B24
    sameC = [ints3(c) for c in C4] == C24
    nu4 = nu_of([ints3(c) for c in C4], 24)[0]
    nh, alt = vary_C(([ints3(a) for a in A4], [ints3(b) for b in B4], [ints3(c) for c in C4], 24), 4, 11)
    print(f"[s2] K24 without block 25 vs K24-4: A equal {sameA}, B equal {sameB}, C equal {sameC}; "
          f"nu(K24 without block 25) = {nu_of(C24, 24)[0]}, nu(K24-4) = {nu4}; homogeneous C-solutions of "
          f"K24-4: dim {nh}; nu for four other solutions C_t + N_t (random.Random(11)): {alt}")
    # generic right kernel of D(x): support explains which drops raise nu
    print("[s2] generic right kernel of D(x) (columns t with sum_t a_t C_t x = 0), over F_2(x0, x1, x2):")
    for name, core in (("HK5", hk(5)), ("S0", six(0)), ("K24", k24())):
        A, B, C, m = core
        l = len(A)
        nu = nu_of(C, m)[0]
        dim_r = l - (m - nu)
        # column t is generically in the span of the others iff dropping it keeps the generic rank
        free = []
        for t in range(l):
            nu_t = nu_of(sub_core(core, (t,))[2], m, lower=nu)[0]
            if nu_t == nu:
                free.append(t + 1)
        print(f"[s2]   {name}: generic rank {m - nu}, dim right kernel {dim_r}; columns in the support of "
              f"the right kernel (dropping keeps the rank; 1-based): {free}")
    # HK5 sub-cores over Q
    S3 = load("k24s3_q", HERE / "claudecode-kern-24-schritt3.py")
    Aq, Bq, Cq = hk_q(S3, 5)
    stat = {}
    for j in (1, 2, 3):
        st = {}
        for drop in itertools.combinations(range(5), j):
            keep = [t for t in range(5) if t not in drop]
            nu = 5 - max_rank_q([Cq[t] for t in keep], 5)
            st[nu] = st.get(nu, 0) + 1
        stat[j] = st
    print(f"[s2] HK5 over Q (grid {{0..5}}^3 decides, minors have degree <= 5): j -> {{nu: number of choices}} "
          f"{stat}")
    print("[s2] table rows (core, m, l', l' - m, nu, number of choices):")
    for r in rows:
        print("[s2]  ", r)
    print(f"[s2] time {time.time() - t0:.1f}s")


# ------------------------------------------------------------------ Q helpers

def hk_q(S3, m):
    terms = S3.load_hk(m)
    A, B, C = [], [], []
    for u, v, w in terms:
        if NK.rank_q(u) == 2:
            A.append(u)
            B.append(v)
            C.append([list(r) for r in zip(*w)])
    assert all(NK.int_mul(NK.int_mul(B[u], C[t]), A[u]) == [[int(t == u), 0], [0, int(t == u)]]
               for t in range(len(A)) for u in range(len(A)))
    return A, B, C


def max_rank_q(C, m):
    l = len(C)
    best = 0
    for x in itertools.product(range(m + 1), repeat=3):
        if not any(x):
            continue
        D = [[sum(C[t][k][i] * x[i] for i in range(3)) for t in range(l)] for k in range(m)]
        best = max(best, NK.rank_q(D))
    return best


# ------------------------------------------------------------------ step 3

def phi_core(A6, B6):
    phis = L.nullspace(L.trace_space(A6, B6, L.E2), 18)
    assert len(phis) == 1
    Phi = L.mat_T(L.unvec(phis[0], 3, 6))  # 6 x 3
    k0 = next(k for k in range(6) if any(Phi[k]))
    return Phi, k0, Phi[k0]


def build_multi(core_ids, rows, V, verbose=True):
    """c = len(core_ids) rotated copies of six-cores on column groups 6i..6i+5; copy i rotated by g_i
    with rho_i g_i^{-1} = e_{rows[i]+1}^T (K24.complete_gl3).  Pair p: A_p = [e1 e2],
    B_p^{(i)} = V[p][i] e_{k0_i}^T (V[p][i] in F_2^2, may be 0).  Returns core or None and info."""
    c = len(core_ids)
    m = 6 * c
    A, B, C = [], [], []
    Phis, k0s, gs = [], [], []
    for i, ci in enumerate(core_ids):
        A6, B6, C6 = PS.core_abc(ci)
        Phi, k0, rho = phi_core(A6, B6)
        g = K24.complete_gl3(rho, rows[i])
        gi = L.mat_inv(g)
        Phis.append(L.mat_mul(Phi, gi))
        k0s.append(k0)
        gs.append(g)
        for a, b, cc in zip(A6, B6, C6):
            A.append(L.mat_mul(g, a))
            bb = L.zeros(2, m)
            cm = L.zeros(m, 3)
            cg = L.mat_mul(cc, gi)
            for k in range(6):
                bb[0][6 * i + k], bb[1][6 * i + k] = b[0][k], b[1][k]
                cm[6 * i + k] = cg[k]
            B.append(bb)
            C.append(cm)
    assert L.block_equations_ok(A, B, C)
    Anew = [[1, 0], [0, 1], [0, 0]]
    newA, newB = [], []
    for p in range(len(V)):
        Bp = L.zeros(2, m)
        for i in range(c):
            for z in range(2):
                Bp[z][6 * i + k0s[i]] = V[p][i][z]
        newA.append(Anew)
        newB.append(Bp)
    # injectivity of (Z_p)_p -> (sum_p tr(B_p^(i) Phi_i A Z_p))_i, i.e. T_1 + ... + T_p + F direct
    Mrows = []
    for i in range(c):
        r = 0
        for p in range(len(V)):
            Bi = [row[6 * i:6 * i + 6] for row in newB[p]]
            Gi = L.mat_mul(L.mat_mul(Bi, Phis[i]), Anew)
            r |= L.vec_mat(Gi) << (4 * p)
        Mrows.append(r)
    inj = L.rank(Mrows) == 4 * len(V)
    Fold = L.trace_space(A, B, L.E2)
    Tnew = L.trace_space(newA, newB, L.E2)
    direct = L.rank(Fold + Tnew) == L.rank(Fold) + 4 * len(V)
    A2, B2 = A + newA, B + newB
    Cs, nullity = L.solve_C(A2, B2, m)
    info = dict(m=m, l=len(A2), inj=inj, direct=direct, dimF_copies=L.rank(Fold), solvable=Cs is not None)
    if Cs is None:
        return None, info
    ok = L.block_equations_ok(A2, B2, Cs)
    W0 = L.Basis(L.trace_space(A2, B2, L.SL2))
    Mu = L.trace_space(A2, B2, [L.E2[0]])
    F = L.Basis(W0.vectors() + Mu)
    Svecs = [L.vec_mat(L.mat_T(cc)) for cc in Cs]
    X = L.nullspace(Svecs, 3 * m)
    info.update(block_eq=ok, dimW0=W0.dim(), indep=F.dim() - W0.dim(), dimF=F.dim(), dimX=len(X),
                unique_C=nullity == 0, touches=[sum(1 for i in range(c) if any(V[p][i])) for p in range(len(V))])
    exact = ok and info["indep"] == len(A2) and len(X) == 3 * m - len(A2)
    info["exact"] = exact
    return ((A2, B2, Cs, m) if exact else None), info


E1, E2v, E12, Z0 = (1, 0), (0, 1), (1, 1), (0, 0)


def search_pair(rows, V_fixed, c, core_ids=None):
    """First V_new in (F_2^2 minus 0)^c (lexicographic) such that the pairs V_fixed + [V_new] give an
    injective map (checked without solving C)."""
    core_ids = core_ids or [0] * c
    for vnew in itertools.product([E1, E2v, E12], repeat=c):
        V = V_fixed + [list(vnew)]
        if injective_only(core_ids, rows, V):
            return list(vnew)
    return None


_PHI = {}


def injective_only(core_ids, rows, V):
    Anew = [[1, 0], [0, 1], [0, 0]]
    Mrows = []
    for i in range(len(rows)):
        key = (core_ids[i], rows[i])
        if key not in _PHI:
            A6, B6, _ = PS.core_abc(core_ids[i])
            Phi, k0, rho = phi_core(A6, B6)
            _PHI[key] = (L.mat_mul(Phi, L.mat_inv(K24.complete_gl3(rho, rows[i]))), k0)
        Phi_i, k0 = _PHI[key]
        r = 0
        for p in range(len(V)):
            Bi = [[0] * 6, [0] * 6]
            Bi[0][k0], Bi[1][k0] = V[p][i]
            r |= L.vec_mat(L.mat_mul(L.mat_mul(Bi, Phi_i), Anew)) << (4 * p)
        Mrows.append(r)
    return L.rank(Mrows) == 4 * len(V)


def homog_C(A, B, m):
    """Basis of {N in K^{m x 3} : B_u N A_u = 0 for all u} (bit k*3+i), as in L.solve_C."""
    rows = []
    for u in range(len(A)):
        for z, zp in itertools.product(range(2), repeat=2):
            r = 0
            for k in range(m):
                if B[u][z][k]:
                    for i in range(3):
                        if A[u][i][zp]:
                            r ^= 1 << (k * 3 + i)
            rows.append(r)
    return L.nullspace(rows, 3 * m)


def vary_C(core, trials, seed):
    """Other solutions C'_t = C_t + N_t (N_t homogeneous, fixed-seed random); nu of each."""
    A, B, C, m = core
    H = homog_C(A, B, m)
    rng = random.Random(seed)
    out = []
    for _ in range(trials):
        C2 = []
        for c in C:
            v = 0
            for h in H:
                if rng.random() < 0.5:
                    v ^= h
            N = L.unvec(v, m, 3)
            C2.append([[c[k][i] ^ N[k][i] for i in range(3)] for k in range(m)])
        assert L.block_equations_ok(A, B, C2)
        out.append(nu_of(C2, m)[0])
    return len(H), out


def step3():
    print("=== S3: more attached pairs (Fable 3.1/3.2 construction)")
    t0 = time.time()
    base_rows = [0, 0, 1, 1]
    base_v = [E1, E2v, E1, E2v]
    configs = []
    # (a) reproduction of K24
    configs.append(("K(4,1) = K24", [0] * 4, base_rows, [base_v]))
    # (b) one pair touching all c copies, c = 5..8
    for c in (5, 6, 7, 8):
        rows = (base_rows * 2)[:c]
        v = (base_v * 2)[:c]
        configs.append((f"K({c},1) pair on all {c} copies", [0] * c, rows, [v]))
    # (c) one pair on four of c copies (direct sum K24 + further copies)
    configs.append(("K24 + S0 (pair on 4 of 5 copies)", [0] * 5, base_rows + [0], [base_v + [Z0]]))
    # (d) different six-cores in the copies
    configs.append(("K(4,1) copies S0,S1,S2,S3", [0, 1, 2, 3], base_rows, [base_v]))
    # (e) two pairs over the same four copies: impossible (codim F = 4 < 8), checked
    configs.append(("two pairs over the same 4 copies", [0] * 4, base_rows, [base_v, [E2v, E1, E2v, E1]]))
    # (f) two pairs over eight copies
    r8 = base_rows * 2
    configs.append(("K(8,2) disjoint = K24 + K24", [0] * 8, r8, [base_v + [Z0] * 4, [Z0] * 4 + base_v]))
    configs.append(("K(8,2) pair 1 on 8, pair 2 on 4", [0] * 8, r8, [base_v * 2, [Z0] * 4 + base_v]))
    v2 = search_pair(r8, [base_v * 2], 8)
    configs.append(("K(8,2) both pairs on all 8", [0] * 8, r8, [base_v * 2, v2]))
    # (g) three pairs over twelve copies, all touching all twelve copies
    r12 = base_rows * 3
    V = [base_v * 3]
    V.append(search_pair(r12, V, 12))
    V.append(search_pair(r12, V, 12))
    configs.append(("K(12,3) all pairs on all 12", [0] * 12, r12, V))
    # (h) two pairs over nine copies (one copy more than needed)
    r9 = base_rows * 2 + [0]
    V9 = [base_v * 2 + [E1]]
    V9.append(search_pair(r9, V9, 9))
    configs.append(("K(9,2) both pairs on all 9", [0] * 9, r9, V9))
    # (i) the same constructions from six-core 3 (K24.build from core 3 has a different nu, see below)
    configs.append(("K(4,1) copies S3", [3] * 4, base_rows, [base_v]))
    configs.append(("K(8,1) copies S3, pair on all 8", [3] * 8, r8, [base_v * 2]))
    V3 = [base_v * 2]
    V3.append(search_pair(r8, V3, 8, [3] * 8))
    configs.append(("K(8,2) copies S3, both pairs on all 8", [3] * 8, r8, V3))
    V3 = [base_v * 3]
    V3.append(search_pair(r12, V3, 12, [3] * 12))
    V3.append(search_pair(r12, V3, 12, [3] * 12))
    configs.append(("K(12,3) copies S3, all pairs on all 12", [3] * 12, r12, V3))
    results = []
    for name, ids, rows, Vs in configs:
        t1 = time.time()
        core, info = build_multi(ids, rows, Vs)
        line = (f"[s3] {name}: copies {ids}, rows {rows}, V = {[[''.join(map(str, v)) for v in vp] for vp in Vs]}; "
                f"m = {info['m']}, l = {info['l']}, map injective (T + F direct): {info['inj']} / {info['direct']}, "
                f"C solvable: {info['solvable']}")
        if core is None:
            print(line + f"; exact: {info.get('exact', False)}")
            continue
        A, B, C, m = core
        nu, hist, n, full, q = nu_of(C, m)
        c = len(ids)
        p = len(Vs)
        line += (f"; block equations {info['block_eq']}, C unique {info['unique_C']}, dim W0 = {info['dimW0']}, "
                 f"M_u indep mod W0 {info['indep']} of {info['l']}, dim F = {info['dimF']} (3m = {3 * m}), "
                 f"dim X = {info['dimX']} (3m - l = {3 * m - info['l']}), pair p touches {info['touches']} copies; "
                 f"nu = {nu} over P^2(F_{q}) (full scan {n} points), distribution {hist}; "
                 f"c + (l - m) = {c + info['l'] - m}; time {time.time() - t1:.1f}s")
        if not info['unique_C']:
            nh, alt = vary_C(core, 4, 7)
            line += (f"; C not unique: homogeneous solutions of dim {nh}; nu for four other solutions "
                     f"C_t + N_t (random.Random(7)): {alt}")
        print(line)
        results.append((name, m, info['l'], info['l'] - m, c, nu))
    # K24 from every six-core (K24.build): nu
    st = {}
    for i in range(len(CORES)):
        A, B, C, m = k24(i)
        nu = nu_of(C, m)[0]
        st.setdefault(nu, []).append(i)
    print(f"[s3] K24 built by K24.build from each of the thirty six-cores: nu -> cores {st}")
    for nu, ids in sorted(st.items()):
        kr = {}
        for i in ids:
            A6, B6, _ = PS.core_abc(i)
            Phi, k0, rho = phi_core(A6, B6)
            kr.setdefault((k0, tuple(rho)), []).append(i)
        print(f"[s3]   nu = {nu}: (k0, rho) of the core -> cores {kr}")
    print("[s3] table rows (name, m, l, l - m, copies c, nu):")
    for r in results:
        print("[s3]  ", r)
    print(f"[s3] time {time.time() - t0:.1f}s")


# ------------------------------------------------------------------ step 4

def monos(e):
    return [(a, b, e - a - b) for a in range(e, -1, -1) for b in range(e - a, -1, -1)]


def poly_str(coeffs, field="F2"):
    """coeffs: dict exponent -> coefficient."""
    terms = []
    for ex in sorted(coeffs, reverse=True):
        cf = coeffs[ex]
        if cf == 0:
            continue
        mon = "*".join(f"x{i}" + (f"^{ex[i]}" if ex[i] > 1 else "") for i in range(3) if ex[i]) or "1"
        if field == "F2":
            terms.append(mon)
        else:
            s = str(cf)
            terms.append(mon if cf == 1 else (f"-{mon}" if cf == -1 else f"{s}*{mon}"))
    return " + ".join(terms).replace("+ -", "- ") if terms else "0"


def poly_kernel_f2(C, m, emax):
    l = len(C)
    out = []
    for e in range(0, emax + 1):
        mu = monos(e)
        gam = {g: i for i, g in enumerate(monos(e + 1))}
        nunk = m * len(mu)
        rows = []
        for t in range(l):
            eqs = [0] * len(gam)
            for k in range(m):
                for ai, a in enumerate(mu):
                    for i in range(3):
                        if C[t][k][i]:
                            g = (a[0] + (i == 0), a[1] + (i == 1), a[2] + (i == 2))
                            eqs[gam[g]] ^= 1 << (k * len(mu) + ai)
            rows += eqs
        ns = L.nullspace(rows, nunk)
        out.append((e, len(ns), ns, mu))
        if ns:
            break
    return out


def nullspace_q(rows, n):
    """Exact nullspace over Q; rows: list of lists of Fractions."""
    M = [list(r) for r in rows]
    piv = []
    r = 0
    for c in range(n):
        p_ = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p_ is None:
            continue
        M[r], M[p_] = M[p_], M[r]
        inv = 1 / M[r][c]
        M[r] = [v * inv for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fc in free:
        v = [Fraction(0)] * n
        v[fc] = Fraction(1)
        for i, pc in enumerate(piv):
            v[pc] = -M[i][fc]
        basis.append(v)
    return basis


def poly_kernel_q(C, m, emax):
    l = len(C)
    out = []
    for e in range(0, emax + 1):
        mu = monos(e)
        gam = {g: i for i, g in enumerate(monos(e + 1))}
        nunk = m * len(mu)
        rows = []
        for t in range(l):
            eqs = [[Fraction(0)] * nunk for _ in gam]
            for k in range(m):
                for ai, a in enumerate(mu):
                    for i in range(3):
                        if C[t][k][i]:
                            g = (a[0] + (i == 0), a[1] + (i == 1), a[2] + (i == 2))
                            eqs[gam[g]][k * len(mu) + ai] += C[t][k][i]
            rows += eqs
        ns = nullspace_q(rows, nunk)
        out.append((e, len(ns), ns, mu))
        if ns:
            break
    return out


def check_poly_f2(C, m, bvec, mu):
    """Recheck b(x)^T C_t x == 0 by polynomial multiplication over F_2."""
    for t in range(len(C)):
        acc = set()
        for k in range(m):
            for ai, a in enumerate(mu):
                if bvec >> (k * len(mu) + ai) & 1:
                    for i in range(3):
                        if C[t][k][i]:
                            acc ^= {(a[0] + (i == 0), a[1] + (i == 1), a[2] + (i == 2))}
        if acc:
            return False
    return True


def check_poly_q(C, m, bvec, mu):
    for t in range(len(C)):
        acc = {}
        for k in range(m):
            for ai, a in enumerate(mu):
                cf = bvec[k * len(mu) + ai]
                if cf:
                    for i in range(3):
                        if C[t][k][i]:
                            g = (a[0] + (i == 0), a[1] + (i == 1), a[2] + (i == 2))
                            acc[g] = acc.get(g, 0) + cf * C[t][k][i]
        if any(v != 0 for v in acc.values()):
            return False
    return True


def step4():
    print("=== S4: polynomial left kernel vector b(x) at l = m")
    t0 = time.time()
    cores = [("HK4", hk(4)), ("HK5", hk(5))] + [(f"S{i}", six(i)) for i in range(len(CORES))]
    hist = {}
    for name, (A, B, C, m) in cores:
        res = poly_kernel_f2(C, m, m - 1)
        e, dim, ns, mu = res[-1]
        assert dim > 0
        for b in ns:
            assert check_poly_f2(C, m, b, mu)
        dims = [(ee, d) for ee, d, _, _ in res]
        hist.setdefault((e, dim), []).append(name)
        if name in ("HK4", "HK5", "S0"):
            print(f"[s4] {name} over F_2: (degree e, dim of solutions of degree e) {dims}; smallest e = {e}")
            for bi, b in enumerate(ns):
                comps = [poly_str({mu[ai]: (b >> (k * len(mu) + ai)) & 1 for ai in range(len(mu))})
                         for k in range(m)]
                print(f"[s4]   {name} b^({bi + 1})(x) = ({'; '.join(comps)})  [recheck b^T C_t x == 0: True]")
            # value at a generic point: b(x) != 0 on P^2(F_16)
            if dim >= 1:
                b = ns[0]
                nz = 0
                F = GF[4]
                for x in F.points():
                    vals = []
                    for k in range(m):
                        s = 0
                        for ai, a in enumerate(mu):
                            if b >> (k * len(mu) + ai) & 1:
                                v = 1
                                for i in range(3):
                                    for _ in range(a[i]):
                                        v = int(F.MUL[v, x[i]])
                                s ^= v
                        vals.append(s)
                    nz += any(vals)
                print(f"[s4]   {name}: b^(1)(x) != 0 at {nz} of {len(F.points())} points of P^2(F_16)")
    print("[s4] over F_2: (smallest e, dim at e) -> cores:")
    for k, v in sorted(hist.items()):
        print(f"[s4]   {k}: {len(v)} cores: {v}")
    S3 = load("k24s3_q4", HERE / "claudecode-kern-24-schritt3.py")
    for mm in (4, 5):
        Aq, Bq, Cq = hk_q(S3, mm)
        res = poly_kernel_q(Cq, mm, mm - 1)
        e, dim, ns, mu = res[-1]
        for b in ns:
            assert check_poly_q(Cq, mm, b, mu)
        # integer normalisation
        print(f"[s4] HK{mm} over Q: (degree e, dim of solutions of degree e) {[(ee, d) for ee, d, _, _ in res]}; "
              f"smallest e = {e}")
        for bi, b in enumerate(ns):
            den = 1
            for v in b:
                den = den * v.denominator // np.gcd(den, v.denominator)
            bi_ = [int(v * den) for v in b]
            comps = [poly_str({mu[ai]: bi_[k * len(mu) + ai] for ai in range(len(mu))}, "Q") for k in range(mm)]
            red = [v % 2 for v in bi_]
            print(f"[s4]   HK{mm} b^({bi + 1})(x) over Q = ({'; '.join(comps)})  [recheck b^T C_t x == 0: True]; "
                  f"reduction mod 2 nonzero: {any(red)}")
    print(f"[s4] time {time.time() - t0:.1f}s")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    t_all = time.time()
    if which in ("check", "all"):
        selfcheck()
    if which in ("s1", "all"):
        step1()
    if which in ("s2", "all"):
        step2()
    if which in ("s3", "all"):
        step3()
    if which in ("s4", "all"):
        step4()
    print("runtime %.1fs" % (time.time() - t_all))
