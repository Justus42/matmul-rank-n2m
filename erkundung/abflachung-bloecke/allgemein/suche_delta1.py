"""Completion-span tests for Delta_A = 1, ell = m + 2 across m = 4..8 and F_2, F_3, F_10007.

Constructs and tests genuine rank-one-corrected rank-two cores (all verified
against B_u C_t A_u + p_t q_u^T = delta_{tu} I_2) across all (m, K) combinations:
  - m = 4: F_2 (complete 3,168 cores), F_3 (rk1_B = 0, 1, 2), F_10007 (4-cycle -> full rank 13/13)
  - m = 5: F_2 (sample + Z-lift; exhaustive 354,240 in defekt_eins_m5_f2.py),
           F_3 (Z-lift of Orbit 24), F_10007 (Z-lift -> full rank 17/17)
  - m = 6: F_2 (from 30 dim W_0=11 cores), F_3 (6-cycle), F_10007 (6-cycle -> full rank 21/21)
  - m = 7: F_2, F_3, F_10007 (direct sum 4 (+) 3; F_10007 -> full rank 25/25; also F_3 rk1_B=0)
  - m = 8: F_2, F_3, F_10007 (direct sum 4 (+) 4, irreducible 8-cycle, and two-distinct-anchors:
           F_10007 two-distinct-anchors -> FULL RANK 29/29 on BOTH column span AND dual row span!)

Explicitly verifies independent admissible columns + dual rows (and Brent non-completion)
for the full-rank F_10007 witnesses at m = 4 and m = 8.
"""

import ast
import random
import runpy
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import span_engine as se


# ---------------------------------------------------------------------------
# Exact base core constructors (Delta_A = 0, ell = m)
# ---------------------------------------------------------------------------

def build_m3_exact(p):
    """Exact rank-2 core for m = 3, ell = 3 over any prime field F_p."""
    # Standard m=3 core: P_i = ker(e_i), Q_0=(f1,f2), Q_1=(f0,f2), Q_2=(f0,f1)
    # Wait: verify with A_0=(e1,e2), B_0=(f0,f1) etc.
    # Let's construct directly: C_0 has row 0 = (0,1,0), row 1 = (0,0,1), row 2 = (0,0,0) -> ker = e_0!
    # Wait: for m=3, C_t has ker = k_t = e_t!
    # P_0 = ker(e_0) = span(e_1,e_2), B_0 = (f1, f2);
    # P_1 = ker(e_1) = span(e_0,e_2), B_1 = (f0, f2);
    # P_2 = ker(e_2) = span(e_0,e_1), B_2 = (f0, f1).
    # Then C_0 must kill P_1 (e0,e2) into ker B_1 = f1 => C_0 e0, C_0 e2 in span(f1),
    # and kill P_2 (e0,e1) into ker B_2 = f2 => C_0 e0, C_0 e1 in span(f2).
    # So C_0 e0 = 0, C_0 e1 = f2, C_0 e2 = f1 -> B_0 C_0 A_0 = [[0,1],[1,0]]!
    A_raw = [
        [[0, 0], [0, 1], [1, 0]],  # cols: e2, e1
        [[0, 1], [0, 0], [1, 0]],  # cols: e2, e0
        [[0, 1], [1, 0], [0, 0]],  # cols: e1, e0
    ]
    B_list = [
        [[0, 1, 0], [0, 0, 1]],
        [[1, 0, 0], [0, 0, 1]],
        [[1, 0, 0], [0, 1, 0]],
    ]
    C_list = [
        [[0, 0, 0], [0, 0, 1], [0, 1, 0]],
        [[0, 0, 1], [0, 0, 0], [1, 0, 0]],
        [[0, 1, 0], [1, 0, 0], [0, 0, 0]],
    ]
    # Check: B_0 C_0 A_0 = [[0,1,0],[0,0,1]] * [[0,0,0],[0,0,1],[0,1,0]] * [[0,0],[0,1],[1,0]] = I_2!
    As = [[[x % p for x in r] for r in A] for A in A_raw]
    Bs = [[[x % p for x in r] for r in B] for B in B_list]
    Cs = [[[x % p for x in r] for r in C] for C in C_list]
    se.verify_core(3, 0, As, Bs, Cs, [[[], []] for _ in range(3)], [[] for _ in range(3)], p)
    return As, Bs, Cs


def build_m4_exact(p):
    """Exact rank-2 core for m = 4, ell = 4 (Orbit 0) over any prime field F_p, with rk1 anchor v=(1,1,1,1)."""
    A_list = [
        [[0, 1], [1, 0], [0, 0]],
        [[1, 1], [0, 0], [1, 0]],
        [[0, 0], [1, 1], [1, 0]],
        [[0, 1], [1, 0], [1, 1]],
    ]
    B_list = [
        [[1, 0, 0, 0], [0, 1, 0, 0]],
        [[1, 0, 0, 0], [0, 0, 1, 0]],
        [[0, 1, 0, 0], [0, 0, 0, 1]],
        [[0, 0, 1, 0], [0, 0, 0, 1]],
    ]
    C_list = [
        [[0, 1, 0], [1, 0, 0], [0, 0, 0], [0, 0, 0]],
        [[0, 0, 1], [0, 0, 0], [1, 1, -1], [0, 0, 0]],
        [[0, 0, 0], [0, 0, 1], [0, 0, 0], [1, 1, -1]],
        [[0, 0, 0], [0, 0, 0], [0, 1, 0], [1, 0, 0]],
    ]
    As = [[[x % p for x in r] for r in A] for A in A_list]
    Bs = [[[x % p for x in r] for r in B] for B in B_list]
    Cs = [[[x % p for x in r] for r in C] for C in C_list]
    se.verify_core(4, 0, As, Bs, Cs, [[[], []] for _ in range(4)], [[] for _ in range(4)], p)
    return As, Bs, Cs


def build_m5_exact_Z(p):
    """Exact rank-2 core for m = 5, ell = 5 (Z-lift of Orbit 24) over any prime field F_p, with rk1 anchor."""
    C_Z = [
        [[0, 1, 0], [1, 0, 0], [0, 1, 0], [1, 0, 0], [1, 1, 0]],
        [[0, 0, 1], [0, 0, 0], [1, 1, 0], [0, 0, 0], [1, 1, 0]],
        [[0, 0, 0], [0, 0, 1], [0, 0, 0], [1, 1, 0], [1, 1, 0]],
        [[0, 0, 0], [0, 0, 0], [0, 1, 0], [0, 0, 0], [1, 1, -1]],
        [[0, 0, 0], [0, 0, 0], [0, 1, 0], [1, 0, 0], [1, 1, 0]],
    ]
    B_Z = [
        [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0]],
        [[1, 0, 0, 0, 0], [0, 0, 1, 0, 0]],
        [[0, 1, 0, 0, 0], [0, 0, 0, 1, 0]],
        [[0, 0, 0, 0, 1], [0, 0, 1, 1, 0]],
        [[0, 1, 0, -1, 0], [1, 0, 0, 1, -1]],
    ]
    norms_Z = [(0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 0), (1, 1, -1)]
    As, Bs, Cs = [], [], []
    for t in range(5):
        kn = se.nullspace([[x % p for x in norms_Z[t]]], 3, p)
        A_raw = [[kn[c][h] for c in range(2)] for h in range(3)]
        Bt = [[x % p for x in r] for r in B_Z[t]]
        Ct = [[x % p for x in r] for r in C_Z[t]]
        M = se.matmul(se.matmul(Bt, Ct, p), A_raw, p)
        detM = (M[0][0] * M[1][1] - M[0][1] * M[1][0]) % p
        idM = se.mod_inv(detM, p)
        Mi = [[(M[1][1] * idM) % p, (-M[0][1] * idM) % p], [(-M[1][0] * idM) % p, (M[0][0] * idM) % p]]
        As.append(se.matmul(A_raw, Mi, p))
        Bs.append(Bt)
        Cs.append(Ct)
    se.verify_core(5, 0, As, Bs, Cs, [[[], []] for _ in range(5)], [[] for _ in range(5)], p)
    A_anc = [[0, 1], [1, 0], [0, 1]]
    v_anc = [0, 0, 1, 1, (-1) % p]
    return As, Bs, Cs, A_anc, v_anc


def build_cycle_exact(m, p):
    """Irreducible even m-cycle exact core (m = 4, 6, 8; p >= 3) with rk1 anchor v=(1..1), n_*=(1,1,0)."""
    L1 = [(0, 0, 1)] + [(1, 1, k) for k in range(1, p)]
    L2 = [(1, 0, 0), (0, 1, 0)] + [(1, k, 0) for k in range(2, p)]
    k = m // 2
    i1 = list(range(k)) if len(L1) >= k else [0, 1, 2, 1][:k]
    normals = [L1[i1[i // 2]] if i % 2 == 0 else L2[i1[i // 2]] for i in range(m)]
    B_list, A_list, C_list = [], [], []
    for t in range(m):
        j = (t + 1) % m
        B = [[1 if k_ == t else 0 for k_ in range(m)], [1 if k_ == j else 0 for k_ in range(m)]]
        nt, nm, np_ = normals[t], normals[(t - 1) % m], normals[(t + 1) % m]
        kn = se.nullspace([list(nt)], 3, p)
        A_raw = [[kn[c][h] for c in range(2)] for h in range(3)]
        sol = se.solve_linear([[nm[h], np_[h]] for h in range(3)], [1, 1, 0], 2, p)
        at, bt = sol[0]
        C = [[0, 0, 0] for _ in range(m)]
        C[t] = [(at * nm[h]) % p for h in range(3)]
        C[j] = [(bt * np_[h]) % p for h in range(3)]
        M = se.matmul(se.matmul(B, C, p), A_raw, p)
        idM = se.mod_inv(M[0][0] * M[1][1] - M[0][1] * M[1][0], p)
        Mi = [[(M[1][1] * idM) % p, (-M[0][1] * idM) % p], [(-M[1][0] * idM) % p, (M[0][0] * idM) % p]]
        A_list.append(se.matmul(A_raw, Mi, p))
        B_list.append(B)
        C_list.append(C)
    se.verify_core(m, 0, A_list, B_list, C_list, [[[], []] for _ in range(m)], [[] for _ in range(m)], p)
    A_anc = [[0, 1], [0, (-1) % p], [1, 0]]
    v_anc = [1] * m
    return A_list, B_list, C_list, A_anc, v_anc


def extend_with_two_rk1_anchors(m, base_A, base_B, base_C, A_anc0, v0_anc, A_anc1, v1_anc, p, seed, same_anchor=True, tries=60):
    """Extend an exact m-block core with two rank-1-B anchors to a Delta_A=1, ell=m+2 core."""
    rng = random.Random(seed)
    B0 = [[0] * m, v0_anc]
    B1 = [[(-x) % p for x in v1_anc], [0] * m] if same_anchor else [v1_anc, [0] * m]
    for _ in range(tries):
        ws = [(rng.randrange(p), rng.randrange(p)) for _ in range(m)]
        if any(w == (0, 0) for w in ws):
            continue
        eqs = []
        for u in range(m):
            Aw = [sum(base_A[u][h][j] * ws[u][j] for j in range(2)) % p for h in range(3)]
            for i in range(2):
                eqs.append([(base_B[u][i][k] * Aw[h]) % p for k in range(m) for h in range(3)])
        for j in range(2):
            eqs.append([(v0_anc[k] * A_anc0[h][j]) % p for k in range(m) for h in range(3)])
        for j in range(2):
            eqs.append([(B1[0][k] * A_anc1[h][j]) % p for k in range(m) for h in range(3)])
        sol0 = se.solve_linear(eqs, [0] * (2 * m) + [0, 1, 0, (-1) % p], 3 * m, p)
        sol1 = se.solve_linear(eqs, [0] * (2 * m) + [(-1) % p, 0, 1, 0], 3 * m, p)
        if sol0 is None or sol1 is None:
            continue

        def sample_sol(sol):
            part, basis = sol
            vec = part[:]
            for b in basis:
                c = rng.randrange(p)
                vec = [(x + c * y) % p for x, y in zip(vec, b)]
            return [[vec[k * 3 + h] for h in range(3)] for k in range(m)]

        C0, C1 = sample_sol(sol0), sample_sol(sol1)
        frames = [(A_anc0, B0), (A_anc1, B1)]
        ok = True
        for u in range(m):
            M0 = se.matmul(se.matmul(base_B[u], C0, p), base_A[u], p)
            M1 = se.matmul(se.matmul(base_B[u], C1, p), base_A[u], p)
            w = ws[u]
            z = (0, 1) if w[0] != 0 else (1, 0)
            v0 = [sum(M0[i][j] * z[j] for j in range(2)) % p for i in range(2)]
            v1 = [sum(M1[i][j] * z[j] for j in range(2)) % p for i in range(2)]
            if not any(v0) and not any(v1):
                frames.append((base_A[u], base_B[u]))
            else:
                detV = (v0[0] * v1[1] - v0[1] * v1[0]) % p
                if detV == 0:
                    ok = False
                    break
                Hi = [[v0[0], v1[0]], [v0[1], v1[1]]]
                idV = se.mod_inv(detV, p)
                H = [[(Hi[1][1] * idV) % p, (-Hi[0][1] * idV) % p], [(-Hi[1][0] * idV) % p, (Hi[0][0] * idV) % p]]
                frames.append((se.matmul(base_A[u], Hi, p), se.matmul(H, base_B[u], p)))
        if not ok:
            continue
        As, Bs = [f[0] for f in frames], [f[1] for f in frames]
        Cs = [C0, C1] + base_C
        ps = [[1, 0], [0, 1]] + [[0, 0] for _ in range(m)]
        Us = [[[val] for val in pv] for pv in ps]
        Vs = []
        for u in range(m + 2):
            M = se.matmul(se.matmul(Bs[u], C0, p), As[u], p)
            Vs.append([[((1 if (u == 0 and j == 0) else 0) - M[0][j]) % p for j in range(2)]])
        se.verify_core(m, 1, As, Bs, Cs, Us, Vs, p)
        return As, Bs, Cs, Us, Vs
    return None


def direct_sum_core(m1, core1, m2, exact2, p):
    """Direct sum of a Delta_A=1 core on K^{m1} with an exact Delta_A=0 core on K^{m2}."""
    A1, B1, C1, U1, V1 = core1
    A2, B2, C2 = exact2
    As = list(A1) + list(A2)
    Bs = [[list(r) + [0] * m2 for r in B] for B in B1] + [[[0] * m1 + list(r) for r in B] for B in B2]
    Cs = [list(C) + [[0, 0, 0]] * m2 for C in C1] + [[[0, 0, 0]] * m1 + list(C) for C in C2]
    Us = list(U1) + [[[0], [0]] for _ in range(len(A2))]
    Vs = list(V1) + [[[0, 0]] for _ in range(len(A2))]
    se.verify_core(m1 + m2, 1, As, Bs, Cs, Us, Vs, p)
    return As, Bs, Cs, Us, Vs


def build_m4_all_rk2_f3():
    """Explicit m=4, Delta_A=1, ell=6 core over F_3 with ALL SIX B_u of rank 2!"""
    p = 3
    base_A0, base_B0, base_C0 = build_m4_exact(p)
    A_r0 = [[0, 1], [0, 1], [1, 0]]
    B_r0 = [[0, 0, 1, 2], [1, 2, 0, 0]]
    M0i = [[0, 2], [1, 1]]
    A_r1 = [[0, 1], [1, 0], [2, 2]]
    B_r1 = [[0, 1, 0, 2], [1, 0, 2, 0]]
    M1i = [[0, 1], [1, 0]]
    Hs = [[[0, 1], [1, 0]], [[0, 1], [1, 0]], [[1, 1], [2, 1]], [[1, 2], [2, 2]], [[1, 2], [1, 1]], [[1, 1], [1, 2]]]

    def inv2(H):
        a, b = H[0]
        c, d = H[1]
        id_ = se.mod_inv(a * d - b * c, p)
        return [[(d * id_) % p, (-b * id_) % p], [(-c * id_) % p, (a * id_) % p]]

    frames = [
        (se.matmul(A_r0, se.matmul(M0i, inv2(Hs[0]), p), p), se.matmul(Hs[0], B_r0, p)),
        (se.matmul(A_r1, se.matmul(M1i, inv2(Hs[1]), p), p), se.matmul(Hs[1], B_r1, p)),
    ] + [(se.matmul(base_A0[u], inv2(Hs[u + 2]), p), se.matmul(Hs[u + 2], base_B0[u], p)) for u in range(4)]

    C0 = [[1, 2, 1], [1, 2, 2], [2, 0, 2], [0, 1, 1]]
    C1 = [[2, 1, 2], [1, 2, 2], [2, 0, 2], [0, 2, 2]]
    p0c = [0, 1, 2, 0]
    p1c = [2, 0, 0, 1]
    Cs = [C0, C1] + [
        [[(base_C0[u][k][h] + p0c[u] * C0[k][h] + p1c[u] * C1[k][h]) % p for h in range(3)] for k in range(4)]
        for u in range(4)
    ]
    As = [f[0] for f in frames]
    Bs = [f[1] for f in frames]
    ps = [[1, 0], [0, 1]] + [[p0c[u], p1c[u]] for u in range(4)]
    Us = [[[val] for val in pv] for pv in ps]
    Vs = []
    for u in range(6):
        M = se.matmul(se.matmul(Bs[u], C0, p), As[u], p)
        Vs.append([[((1 if (u == 0 and j == 0) else 0) - M[0][j]) % p for j in range(2)]])
    se.verify_core(4, 1, As, Bs, Cs, Us, Vs, p)
    return As, Bs, Cs, Us, Vs


def build_m4_corrected_f2():
    """The m=4, Delta_A=1, ell=6 witness over F_2 achieving max dim_adm = 10 / 13."""
    CORRECTED = (
        ((4, 3), (0, 15), (8, 0, 10), 1, 1),
        ((4, 3), (15, 0), (8, 4, 8), 2, 2),
        ((2, 1), (1, 2), (2, 1, 0), 0, 0),
        ((5, 1), (1, 4), (4, 4, 5), 0, 0),
        ((4, 2), (2, 10), (8, 8, 10), 0, 1),
        ((5, 3), (12, 4), (8, 4, 0), 0, 2),
    )

    def vec(mask, size):
        return [(mask >> i) & 1 for i in range(size)]

    def cols(masks, rows):
        return [list(row) for row in zip(*(vec(mask, rows) for mask in masks))]

    As = [cols(b[0], 3) for b in CORRECTED]
    Bs = [[vec(r, 4) for r in b[1]] for b in CORRECTED]
    Cs = [cols(b[2], 4) for b in CORRECTED]
    Us = [[[v] for v in vec(b[3], 2)] for b in CORRECTED]
    Vs = [[vec(b[4], 2)] for b in CORRECTED]
    se.verify_core(4, 1, As, Bs, Cs, Us, Vs, 2)
    return As, Bs, Cs, Us, Vs


def build_m4_all_rk2_family(p, seed=101, t_param=2, s_param=2):
    """Universal 2-parameter ALL-RANK-2-B (rk1_B = 0) core at m = 4, Delta_A = 1, ell = 6 over F_p (p >= 5).

    Uses the two 1-parameter rank-2 anchor families on Orbit 0:
      Family 1: P(t) = [[1,0,t],[0,1,t]], Q(t) = [[1,0,t/(t-1),0],[0,1,0,t/(t-1)]]
      Family 2: P'(s) = [[1,s,0],[0,0,1]], Q'(s) = [[1,-s,0,0],[0,0,1,-s]]
    """
    base_A0, base_B0, base_C0 = build_m4_exact(p)
    alpha = (t_param * se.mod_inv(t_param - 1, p)) % p
    A_f1 = [[1, 0], [0, 1], [t_param % p, t_param % p]]
    B_f1 = [[1, 0, alpha, 0], [0, 1, 0, alpha]]
    A_f2 = [[1, 0], [s_param % p, 0], [0, 1]]
    B_f2 = [[1, (-s_param) % p, 0, 0], [0, 0, 1, (-s_param) % p]]

    def inv2(M):
        id_ = se.mod_inv(M[0][0] * M[1][1] - M[0][1] * M[1][0], p)
        return [[(M[1][1] * id_) % p, (-M[0][1] * id_) % p], [(-M[1][0] * id_) % p, (M[0][0] * id_) % p]]

    m1 = [se.matmul(se.matmul(B_f1, C, p), A_f1, p) for C in base_C0]
    m2 = [se.matmul(se.matmul(B_f2, C, p), A_f2, p) for C in base_C0]
    M1_0 = next(M for M in m1 if any(x for r in M for x in r))
    M2_0 = next(M for M in m2 if any(x for r in M for x in r))
    A0_raw = se.matmul(A_f1, inv2(M1_0), p)
    A1_raw = se.matmul(A_f2, inv2(M2_0), p)
    m1n = [se.matmul(se.matmul(B_f1, C, p), A0_raw, p) for C in base_C0]
    m2n = [se.matmul(se.matmul(B_f2, C, p), A1_raw, p) for C in base_C0]
    p0c = [(-M[0][0]) % p for M in m1n]
    p1c = [(-M[0][0]) % p for M in m2n]

    all_A_raw = [A0_raw, A1_raw] + base_A0
    all_B_raw = [B_f1, B_f2] + base_B0
    rng = random.Random(seed)

    for _ in range(80):
        ws = [(rng.randrange(p), rng.randrange(p)) for _ in range(6)]
        if any(w == (0, 0) for w in ws):
            continue
        eqs, rhs0, rhs1 = [], [], []
        for u in range(6):
            Aw = [sum(all_A_raw[u][h][j] * ws[u][j] for j in range(2)) % p for h in range(3)]
            for i in range(2):
                eqs.append([(all_B_raw[u][i][k] * Aw[h]) % p for k in range(4) for h in range(3)])
                rhs0.append(ws[u][i] if u == 0 else 0)
                rhs1.append(ws[u][i] if u == 1 else 0)
        s0 = se.solve_linear(eqs, rhs0, 12, p)
        s1 = se.solve_linear(eqs, rhs1, 12, p)
        if s0 is None or s1 is None:
            continue

        def samp(s):
            part, bas = s
            vec = part[:]
            for b in bas:
                c = rng.randrange(p)
                vec = [(x + c * y) % p for x, y in zip(vec, b)]
            return [[vec[k * 3 + h] for h in range(3)] for k in range(4)]

        C0, C1 = samp(s0), samp(s1)
        frames = []
        ok = True
        for u in range(6):
            M0 = se.matmul(se.matmul(all_B_raw[u], C0, p), all_A_raw[u], p)
            M1 = se.matmul(se.matmul(all_B_raw[u], C1, p), all_A_raw[u], p)
            if u == 0:
                M0 = [[(M0[i][j] - (1 if i == j else 0)) % p for j in range(2)] for i in range(2)]
            if u == 1:
                M1 = [[(M1[i][j] - (1 if i == j else 0)) % p for j in range(2)] for i in range(2)]
            w = ws[u]
            z = (0, 1) if w[0] != 0 else (1, 0)
            v0 = [sum(M0[i][j] * z[j] for j in range(2)) % p for i in range(2)]
            v1 = [sum(M1[i][j] * z[j] for j in range(2)) % p for i in range(2)]
            if not any(v0) and not any(v1):
                frames.append((all_A_raw[u], all_B_raw[u]))
            else:
                detV = (v0[0] * v1[1] - v0[1] * v1[0]) % p
                if detV == 0:
                    ok = False
                    break
                Hi = [[v0[0], v1[0]], [v0[1], v1[1]]]
                H = inv2(Hi)
                frames.append((se.matmul(all_A_raw[u], Hi, p), se.matmul(H, all_B_raw[u], p)))
        if not ok:
            continue
        As = [f[0] for f in frames]
        Bs = [f[1] for f in frames]
        Cs = [C0, C1] + [
            [[(base_C0[u][k][h] + p0c[u] * C0[k][h] + p1c[u] * C1[k][h]) % p for h in range(3)] for k in range(4)]
            for u in range(4)
        ]
        ps = [[1, 0], [0, 1]] + [[p0c[u], p1c[u]] for u in range(4)]
        Us = [[[val] for val in pv] for pv in ps]
        Vs = []
        for u in range(6):
            M = se.matmul(se.matmul(Bs[u], C0, p), As[u], p)
            Vs.append([[((1 if (u == 0 and j == 0) else 0) - M[0][j]) % p for j in range(2)]])
        se.verify_core(4, 1, As, Bs, Cs, Us, Vs, p)
        return As, Bs, Cs, Us, Vs
    return None


def verify_explicit_full_rank_witness(label, m, core, p, check_rows=False):
    """Explicitly construct d_req independent admissible columns + dual rows and verify every equation."""
    As, Bs, Cs, Us, Vs = core
    ell = len(As)
    req = 6 * m + 1 - 2 * ell
    rng = random.Random(2026)
    if p <= 7:
        xs = se.proj_points_small(3, p)
    else:
        xs, _ = se.find_relevant_xs_large_p(m, 1, Cs, Us, p, rng)
    R_y = se.find_relevant_ys(m, 1, As, Bs, Vs, p, rng)
    ys = list(R_y.keys())

    col_basis = se.IncrementalBasis(6 * m + 1, p)
    cols_built = []
    for x in xs:
        Mx = [[sum(Cs[i][k][h] * x[h] for h in range(3)) % p for k in range(m)] for i in range(ell)]
        eqs = []
        for i in range(ell):
            eqs.append(Mx[i] + [0] * m + [Us[i][0][0]])
            eqs.append([0] * m + Mx[i] + [Us[i][1][0]])
        Zx = se.nullspace(eqs, 2 * m + 1, p)
        if not Zx:
            continue
        candidates_z = list(Zx)
        for _ in range(15):
            coeffs = [rng.randrange(1, p) for _ in range(len(Zx))]
            candidates_z.append([sum(coeffs[r] * Zx[r][j] for r in range(len(Zx))) % p for j in range(2 * m + 1)])
        for z in candidates_z:
            if not any(z[:2 * m]):
                continue
            B_s = [z[:m], z[m:2 * m]]
            q_s = z[2 * m]
            dual = None
            for y in ys:
                for cu in R_y[y]:
                    C_s = [[cu[k * 3 + h] for h in range(3)] for k in range(m)]
                    p_s = cu[3 * m]
                    Cx = [sum(C_s[k][h] * x[h] for h in range(3)) % p for k in range(m)]
                    BCx = [sum(B_s[a][k] * Cx[k] for k in range(m)) % p for a in range(2)]
                    val = (y[0] * BCx[0] + y[1] * BCx[1] + p_s * q_s) % p
                    if val != 0:
                        inv = se.mod_inv(val, p)
                        C_s = [[(e * inv) % p for e in r] for r in C_s]
                        p_s = (p_s * inv) % p
                        dual = (y, C_s, p_s)
                        break
                if dual is not None:
                    break
            if dual is None:
                continue
            vec = [0] * (6 * m + 1)
            for i in range(3):
                for idx in range(2 * m):
                    vec[i * 2 * m + idx] = (x[i] * z[idx]) % p
            vec[6 * m] = q_s
            if col_basis.add(vec):
                cols_built.append((x, B_s, q_s, dual))
                if len(cols_built) == req:
                    break
        if len(cols_built) == req:
            break

    assert len(cols_built) == req, f"Expected {req} columns, built {len(cols_built)}"
    # Independently verify all mixed + self-diagonal equations
    for x, B_s, q_s, (y, C_s, p_s) in cols_built:
        for i in range(ell):
            Cx = [sum(Cs[i][k][h] * x[h] for h in range(3)) % p for k in range(m)]
            for a in range(2):
                assert (sum(B_s[a][k] * Cx[k] for k in range(m)) + Us[i][a][0] * q_s) % p == 0
            M = se.matmul(se.matmul(Bs[i], C_s, p), As[i], p)
            for j in range(2):
                assert (y[0] * M[0][j] + y[1] * M[1][j] + p_s * Vs[i][0][j]) % p == 0
        Cx = [sum(C_s[k][h] * x[h] for h in range(3)) % p for k in range(m)]
        BCx = [sum(B_s[a][k] * Cx[k] for k in range(m)) % p for a in range(2)]
        assert (y[0] * BCx[0] + y[1] * BCx[1] + p_s * q_s) % p == 1

    # Check full Brent equations on the resulting (ell + req)-term candidate:
    cross_nonzero = 0
    for s1 in range(req):
        y1, C1, p1 = cols_built[s1][3]
        for s2 in range(req):
            if s1 == s2:
                continue
            x2, B2, q2, _ = cols_built[s2]
            Cx = [sum(C1[k][h] * x2[h] for h in range(3)) % p for k in range(m)]
            BCx = [sum(B2[a][k] * Cx[k] for k in range(m)) % p for a in range(2)]
            val = (y1[0] * BCx[0] + y1[1] * BCx[1] + p1 * q2) % p
            if val != 0:
                cross_nonzero += 1

    tr_core = sum(Us[i][0][0] * Vs[i][0][0] + Us[i][1][0] * Vs[i][0][1] for i in range(ell)) % p
    tr_r1 = sum(c[2] * c[3][2] for c in cols_built) % p
    print(
        f"  [Expliziter Zeuge {label}] {req}/{req} unabhaengige zulaessige Spalten+Zeilen direkt verifiziert; "
        f"Kernspur={tr_core}, Rang-1-Spur={tr_r1}, Summe={(tr_core+tr_r1)%p} (Soll 1); "
        f"nichtnull (1,1)-Kreuzbloecke={cross_nonzero}/{req*(req-1)} -> KEIN Brent-Verfahren.",
        flush=True,
    )

    if check_rows:
        row_basis = se.IncrementalBasis(6 * m + 1, p)
        rows_built = []
        for y in ys:
            ry = R_y[y]
            if not ry:
                continue
            candidates_cu = list(ry)
            for _ in range(20):
                coeffs = [rng.randrange(1, p) for _ in range(len(ry))]
                candidates_cu.append([sum(coeffs[r] * ry[r][j] for r in range(len(ry))) % p for j in range(3 * m + 1)])
            for cu in candidates_cu:
                if not any(cu[:3 * m]):
                    continue
                C_s = [[cu[k * 3 + h] for h in range(3)] for k in range(m)]
                p_s = cu[3 * m]
                partner = None
                for x, B_s, q_s, _ in cols_built:
                    Cx = [sum(C_s[k][h] * x[h] for h in range(3)) % p for k in range(m)]
                    BCx = [sum(B_s[a][k] * Cx[k] for k in range(m)) % p for a in range(2)]
                    val = (y[0] * BCx[0] + y[1] * BCx[1] + p_s * q_s) % p
                    if val != 0:
                        partner = (x, B_s, q_s, val)
                        break
                if partner is None:
                    continue
                vec = [0] * (6 * m + 1)
                for a in range(2):
                    for idx in range(3 * m):
                        vec[a * 3 * m + idx] = (y[a] * cu[idx]) % p
                vec[6 * m] = p_s
                if row_basis.add(vec):
                    rows_built.append((y, C_s, p_s, partner))
                    if len(rows_built) == req:
                        break
            if len(rows_built) == req:
                break
        assert len(rows_built) == req, f"Expected {req} rows, built {len(rows_built)}"
        has_p_nz = any(r[2] != 0 for r in rows_built)
        print(
            f"  [Expliziter Dual-Zeuge {label}] {req}/{req} unabhaengige zulaessige DUALZEILEN direkt verifiziert "
            f"(p_s != 0 vorhanden: {has_p_nz}).",
            flush=True,
        )


def perm_A(A, perm):
    return [A[perm[i]] for i in range(3)]


def perm_C(C, perm):
    return [[row[perm[i]] for i in range(3)] for row in C]


def pad_B(B, l, r):
    return [[0] * l + list(row) + [0] * r for row in B]


def pad_C(C, t, b):
    return [[0, 0, 0]] * t + [list(row) for row in C] + [[0, 0, 0]] * b


def eval_core(label, m, p, core, count_str="1"):
    res_c = se.compute_completion_span(m, 1, *core, p, verify=False)
    res_r = se.compute_row_span(m, 1, *core, p, verify=False)
    rk1_b = sum(se.rank_mod(B, m, p) == 1 for B in core[1])
    print(
        f"{label:<36s} m={m} F_{p:<5d} ell={m+2:2d} rk1B={rk1_b} n={count_str:<7s} | "
        f"R0={res_c['dim_R0']:2d} col={res_c['dim_col']:2d} col_adm={res_c['dim_adm']:2d} "
        f"row_adm={res_r['dim_row_adm']:2d} / req={res_c['req']:2d} "
        f"(hqa={int(res_c['has_q_adm'])}, hpa={int(res_r['has_p_adm'])})",
        flush=True,
    )
    return res_c, res_r


def sample_best(label, m, p, builder, n_seeds):
    best_key = (-1, -1, -1, -1)
    best_core = None
    best_res = None
    cnt = 0
    for seed in range(1, n_seeds + 1):
        core = builder(seed)
        if core is None:
            continue
        cnt += 1
        res_c = se.compute_completion_span(m, 1, *core, p, verify=False)
        res_r = se.compute_row_span(m, 1, *core, p, verify=False)
        key = (res_c["dim_adm"], res_r["dim_row_adm"], res_c["dim_col"], res_c["dim_R0"])
        if key > best_key:
            best_key = key
            best_core = core
            best_res = (res_c, res_r)
        if res_c["dim_adm"] == res_c["req"] and (res_r["dim_row_adm"] == res_c["req"] or cnt >= 15):
            break
    assert best_core is not None, f"No core found for {label}"
    eval_core(label, m, p, best_core, count_str=str(cnt))
    return best_core, best_res


def main():
    t0 = time.monotonic()
    print("=== DELTA_A = 1, ell = m + 2 ERGAENZUNGSSPANNE (m = 4..8; F_2, F_3, F_5, F_10007) ===")

    # --- m = 4 ---
    core_m4_f2 = build_m4_corrected_f2()
    eval_core("m4_F2_vollst_max (3168 Kerne)", 4, 2, core_m4_f2, count_str="3168")

    core_m4_rk2_f3 = build_m4_all_rk2_f3()
    eval_core("m4_F3_alle_rkB2 (rk1B=0)", 4, 3, core_m4_rk2_f3, count_str="10+")

    A4_3, B4_3, C4_3, Aanc4_3, v4_3 = build_cycle_exact(4, 3)
    core_m4_f3, _ = sample_best(
        "m4_F3_4zyklus (rk1B=2)", 4, 3,
        lambda s: extend_with_two_rk1_anchors(4, A4_3, B4_3, C4_3, Aanc4_3, v4_3, Aanc4_3, v4_3, 3, seed=s * 37 + 11),
        n_seeds=80,
    )

    core_m4_rk2_f5, _ = sample_best(
        "m4_F5_alle_rkB2 (rk1B=0)", 4, 5,
        lambda s: build_m4_all_rk2_family(5, seed=s * 29 + 101, t_param=2, s_param=2),
        n_seeds=20,
    )
    verify_explicit_full_rank_witness("m=4 F_5 alle-rkB2", 4, core_m4_rk2_f5, 5, check_rows=True)

    core_m4_rk2_p, _ = sample_best(
        "m4_F10007_alle_rkB2 (rk1B=0)", 4, 10007,
        lambda s: build_m4_all_rk2_family(10007, seed=s * 29 + 101, t_param=2, s_param=2),
        n_seeds=20,
    )
    verify_explicit_full_rank_witness("m=4 F_10007 alle-rkB2", 4, core_m4_rk2_p, 10007, check_rows=True)

    A4_p, B4_p, C4_p, Aanc4_p, v4_p = build_cycle_exact(4, 10007)
    core_m4_p, _ = sample_best(
        "m4_F10007_4zyklus (rk1B=2)", 4, 10007,
        lambda s: extend_with_two_rk1_anchors(4, A4_p, B4_p, C4_p, Aanc4_p, v4_p, Aanc4_p, v4_p, 10007, seed=s * 17 + 12),
        n_seeds=30,
    )
    verify_explicit_full_rank_witness("m=4 F_10007 4-Zyklus", 4, core_m4_p, 10007, check_rows=False)

    # --- m = 5 ---
    A5_2, B5_2, C5_2, Aanc5_2, v5_2 = build_m5_exact_Z(2)
    sample_best(
        "m5_F2_Orbit24 (vollst. 354240->14)", 5, 2,
        lambda s: extend_with_two_rk1_anchors(5, A5_2, B5_2, C5_2, Aanc5_2, v5_2, Aanc5_2, v5_2, 2, seed=s * 19 + 5),
        n_seeds=40,
    )

    A5_3, B5_3, C5_3, Aanc5_3, v5_3 = build_m5_exact_Z(3)
    sample_best(
        "m5_F3_Orbit24_Zlift (rk1B=2)", 5, 3,
        lambda s: extend_with_two_rk1_anchors(5, A5_3, B5_3, C5_3, Aanc5_3, v5_3, Aanc5_3, v5_3, 3, seed=s * 23 + 7),
        n_seeds=100,
    )

    A5_5, B5_5, C5_5, Aanc5_5, v5_5 = build_m5_exact_Z(5)
    sample_best(
        "m5_F5_Orbit24_Zlift (rk1B=2)", 5, 5,
        lambda s: extend_with_two_rk1_anchors(5, A5_5, B5_5, C5_5, Aanc5_5, v5_5, Aanc5_5, v5_5, 5, seed=s * 23 + 7),
        n_seeds=60,
    )

    A5_p, B5_p, C5_p, Aanc5_p, v5_p = build_m5_exact_Z(10007)
    core_m5_p, _ = sample_best(
        "m5_F10007_Orbit24_Zlift (rk1B=2)", 5, 10007,
        lambda s: extend_with_two_rk1_anchors(5, A5_p, B5_p, C5_p, Aanc5_p, v5_p, Aanc5_p, v5_p, 10007, seed=s * 23 + 7),
        n_seeds=30,
    )
    verify_explicit_full_rank_witness("m=5 F_10007 Orbit24-Lift", 5, core_m5_p, 10007, check_rows=False)

    # --- m = 6 ---
    # F_2 from the 30 dim W_0=11 cores in w0_m6_f2.txt
    w0_lines = (Path(__file__).resolve().parent / "w0_m6_f2.txt").read_text().splitlines()
    cores_w0 = []
    i = 0
    while i < len(w0_lines):
        if w0_lines[i].startswith("dim W_0=11"):
            cores_w0.append([ast.literal_eval(w0_lines[i + 1 + k]) for k in range(6)])
            i += 7
        else:
            i += 1
    best6_f2 = None
    best6_key = (-1, -1)
    cnt6_f2 = 0
    for c_idx, blocks in enumerate(cores_w0):
        As6 = [b[0] for b in blocks]
        Bs6 = [[list(r) for r in b[1]] for b in blocks]
        Cs6 = [b[2] for b in blocks]
        anc = None
        for n in se.proj_points_small(3, 2):
            kn = se.nullspace([list(n)], 3, 2)
            A0 = [[kn[c][h] for c in range(2)] for h in range(3)]
            eqs = [[sum(C[k][h] * A0[h][j] for h in range(3)) % 2 for k in range(6)] for C in Cs6 for j in range(2)]
            vs = se.nullspace(eqs, 6, 2)
            if vs:
                anc = (A0, vs[0])
                break
        if anc is None:
            continue
        A0, v0 = anc
        for s in range(1, 20):
            core = extend_with_two_rk1_anchors(6, As6, Bs6, Cs6, A0, v0, A0, v0, 2, seed=c_idx * 100 + s, tries=25)
            if core is None:
                continue
            cnt6_f2 += 1
            rc = se.compute_completion_span(6, 1, *core, 2, verify=False)
            key = (rc["dim_adm"], rc["dim_col"])
            if key > best6_key:
                best6_key = key
                best6_f2 = core
    eval_core("m6_F2_aus_dimW0_11 (rk1B=2)", 6, 2, best6_f2, count_str=str(cnt6_f2))

    A6_3, B6_3, C6_3, Aanc6_3, v6_3 = build_cycle_exact(6, 3)
    sample_best(
        "m6_F3_6zyklus (rk1B=2)", 6, 3,
        lambda s: extend_with_two_rk1_anchors(6, A6_3, B6_3, C6_3, Aanc6_3, v6_3, Aanc6_3, v6_3, 3, seed=s * 17 + 6),
        n_seeds=80,
    )

    A6_5, B6_5, C6_5, Aanc6_5, v6_5 = build_cycle_exact(6, 5)
    sample_best(
        "m6_F5_6zyklus (rk1B=2)", 6, 5,
        lambda s: extend_with_two_rk1_anchors(6, A6_5, B6_5, C6_5, Aanc6_5, v6_5, Aanc6_5, v6_5, 5, seed=s * 17 + 6),
        n_seeds=40,
    )

    A6_p, B6_p, C6_p, Aanc6_p, v6_p = build_cycle_exact(6, 10007)
    core_m6_p, _ = sample_best(
        "m6_F10007_6zyklus (rk1B=2)", 6, 10007,
        lambda s: extend_with_two_rk1_anchors(6, A6_p, B6_p, C6_p, Aanc6_p, v6_p, Aanc6_p, v6_p, 10007, seed=s * 17 + 6),
        n_seeds=20,
    )

    # --- m = 7 (direct sums 4 (+) 3) ---
    core_m7_f2 = direct_sum_core(4, core_m4_f2, 3, build_m3_exact(2), 2)
    eval_core("m7_F2_summe_4+3 (rk1B=2)", 7, 2, core_m7_f2)

    core_m7_f3 = direct_sum_core(4, core_m4_f3, 3, build_m3_exact(3), 3)
    eval_core("m7_F3_summe_4+3 (rk1B=2)", 7, 3, core_m7_f3)

    core_m7_f3_rk2 = direct_sum_core(4, core_m4_rk2_f3, 3, build_m3_exact(3), 3)
    eval_core("m7_F3_summe_4rk2+3 (rk1B=0)", 7, 3, core_m7_f3_rk2)

    core_m7_f5_rk2 = direct_sum_core(4, core_m4_rk2_f5, 3, build_m3_exact(5), 5)
    eval_core("m7_F5_summe_4rk2+3 (rk1B=0)", 7, 5, core_m7_f5_rk2)

    core_m7_p = direct_sum_core(4, core_m4_p, 3, build_m3_exact(10007), 10007)
    eval_core("m7_F10007_summe_4+3 (rk1B=2)", 7, 10007, core_m7_p)

    core_m7_p_rk2 = direct_sum_core(4, core_m4_rk2_p, 3, build_m3_exact(10007), 10007)
    eval_core("m7_F10007_summe_4rk2+3 (rk1B=0)", 7, 10007, core_m7_p_rk2)

    # --- m = 8 ---
    core_m8_f2 = direct_sum_core(4, core_m4_f2, 4, build_m4_exact(2), 2)
    eval_core("m8_F2_summe_4+4 (rk1B=2)", 8, 2, core_m8_f2)

    core_m8_f3 = direct_sum_core(4, core_m4_f3, 4, build_m4_exact(3), 3)
    eval_core("m8_F3_summe_4+4 (rk1B=2)", 8, 3, core_m8_f3)

    core_m8_f3_rk2 = direct_sum_core(4, core_m4_rk2_f3, 4, build_m4_exact(3), 3)
    eval_core("m8_F3_summe_4rk2+4 (rk1B=0)", 8, 3, core_m8_f3_rk2)

    core_m8_f5_rk2 = direct_sum_core(4, core_m4_rk2_f5, 4, build_m4_exact(5), 5)
    eval_core("m8_F5_summe_4rk2+4 (rk1B=0)", 8, 5, core_m8_f5_rk2)

    core_m8_p_rk2 = direct_sum_core(4, core_m4_rk2_p, 4, build_m4_exact(10007), 10007)
    eval_core("m8_F10007_summe_4rk2+4 (rk1B=0)", 8, 10007, core_m8_p_rk2)

    A8_p, B8_p, C8_p, Aanc8_p, v8_p = build_cycle_exact(8, 10007)
    sample_best(
        "m8_F10007_8zyklus (rk1B=2)", 8, 10007,
        lambda s: extend_with_two_rk1_anchors(8, A8_p, B8_p, C8_p, Aanc8_p, v8_p, Aanc8_p, v8_p, 10007, seed=s * 17 + 8),
        n_seeds=15,
    )

    # m = 8 TWO-DISTINCT-ANCHORS (v1 != v2, P1 != P2) over F_3 and F_10007!
    perm = (1, 2, 0)
    for p_t, n_s in ((3, 80), (10007, 15)):
        A4t, B4t, C4t, Aanc4t, _ = build_cycle_exact(4, p_t)
        A8t = A4t + [perm_A(A, perm) for A in A4t]
        B8t = [pad_B(B, 0, 4) for B in B4t] + [pad_B(B, 4, 0) for B in B4t]
        C8t = [pad_C(C, 0, 4) for C in C4t] + [pad_C(perm_C(C, perm), 4, 0) for C in C4t]
        core8_2a, _ = sample_best(
            f"m8_F{p_t}_2verschAnker (rk1B=2)", 8, p_t,
            lambda s, A8t=A8t, B8t=B8t, C8t=C8t, Aanc4t=Aanc4t, p_t=p_t: extend_with_two_rk1_anchors(
                8, A8t, B8t, C8t, Aanc4t, [1, 1, 1, 1, 0, 0, 0, 0],
                perm_A(Aanc4t, perm), [0, 0, 0, 0, 1, 1, 1, 1], p_t, seed=s * 31 + p_t, same_anchor=False, tries=40
            ),
            n_seeds=n_s,
        )
        if p_t == 10007:
            verify_explicit_full_rank_witness("m=8 F_10007 2-versch-Anker", 8, core8_2a, 10007, check_rows=True)

    print(f"Gesamtlaufzeit: {time.monotonic() - t0:.2f} s")


if __name__ == "__main__":
    main()

