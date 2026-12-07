#!/usr/bin/env python3
"""
Compact Active-Block Constructions with t_lam >= 1 and Small Slack S_9
for <3, 2, m> Matrix Multiplication Algorithms.

Pure Python 3 (stdlib only, run with `python3 -I -B`). Imports the verified
core analysis engine `antigravity-empirie-core.py` (full exact Brent check,
SC, FE, good direction lambda, raw vs scaled t_lam, Koszul identities, and
all control checks).

Parts:
  Part 1: Direct joint B+C pruning & universal 3-step d_Y=0 flip on the
          baseline active constructions (`Active(3,2,15)`, `Active deg2-H`,
          and `Active multi-H K=2`).
  Part 2: Compact algebraic H-relations (`Chain4`, `Swap3`, `Cyc3`) with
          joint B+C solving and universal 3-step d_Y=0 flip.
  Part 3: Apolar conic compression (`ApolarSwap` / `FactSwap`), exact Block-C
          apolarity (|C|=12), rank-1 Block-C optimization, universal 3-step
          d_Y=0 flip, and alternative 4-step C+SB d_Y=0 flip.
  Part 4: Multi-field & exact Q(z) verification of the champion algorithm
          (S_9 = 26, d_Y = 0, t_lam = 1, quotient 4/30 = 13.33%), plus full
          summary distributions and ranked Top-10 distinct t_lam >= 1 table.
"""

from collections import Counter
import importlib
import os
import random
import sys
import time

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

core = importlib.import_module("antigravity-empirie-core")
suche = importlib.import_module("antigravity-empirie-suche-rangschranke")


# =============================================================================
# 1. Field-Agnostic Exact Flips & Universal 3-Step d_Y = 0 Schoolbook Flip
# =============================================================================

def apply_flip_exact(alphas, betas, gammas, kind, t1, t2, c, wo, F, ratio=1):
    """Apply an exact rank-preserving flip on summands (t1, t2) where
    factor_kind[t1] = ratio * factor_kind[t2]."""
    al = [[row[:] for row in a] for a in alphas]
    be = [[row[:] for row in b] for b in betas]
    ga = [[row[:] for row in g] for g in gammas]
    factors = {"alpha": al, "beta": be, "gamma": ga}
    others = [k for k in ("alpha", "beta", "gamma") if k != kind]
    if wo == 1:
        others = [others[1], others[0]]
    M1, M2 = factors[others[0]], factors[others[1]]
    cf = F.elem(c)
    c_div_r = F.mul(cf, F.inv(F.elem(ratio)))
    for i in range(len(M1[t1])):
        for j in range(len(M1[t1][i])):
            M1[t1][i][j] = F.add(M1[t1][i][j], F.mul(c_div_r, M1[t2][i][j]))
    for i in range(len(M2[t2])):
        for j in range(len(M2[t2][i])):
            M2[t2][i][j] = F.sub(M2[t2][i][j], F.mul(cf, M2[t1][i][j]))
    return al, be, ga


def apply_universal_dY0_sb_flips(m, alphas, betas, gammas, m_sb, F):
    """Apply the universal 3-step integer flip sequence to each of the m_sb
    trailing schoolbook columns (6 * m_sb summands ordered by i in 0..2,
    j in 0..m_sb-1, l in 0..1).

    For each extra column j, the 3 exact flips are:
      1. gamma-flip (i=1, l=0) <-> (i=1, l=1), c = -1, wo = 1
      2. beta-flip  (i=1, l=1) <-> (i=2, l=1), c = -2, wo = 1
      3. beta-flip  (i=1, l=1) <-> (i=2, l=1), c = -1, wo = 0
    This converts two of the six rank-1 schoolbook summands to rank 2 while
    preserving row-0/row-1 separation, killing d_Y -> 0 (saving 3 per column
    in S_9) and preserving r, g, q, and t_lam >= 1.
    """
    r = len(alphas)
    sb_start = r - 6 * m_sb
    al, be, ga = alphas, betas, gammas
    for j in range(m_sb):
        idx_10 = sb_start + 1 * (2 * m_sb) + j * 2 + 0
        idx_11 = sb_start + 1 * (2 * m_sb) + j * 2 + 1
        idx_21 = sb_start + 2 * (2 * m_sb) + j * 2 + 1
        al, be, ga = apply_flip_exact(al, be, ga, "gamma", idx_10, idx_11, -1, 1, F)
        al, be, ga = apply_flip_exact(al, be, ga, "beta", idx_11, idx_21, -2, 1, F)
        al, be, ga = apply_flip_exact(al, be, ga, "beta", idx_11, idx_21, -1, 0, F)
    return m, al, be, ga


# =============================================================================
# 2. Direct Pruning of Baseline Active Blocks (Part 1)
# =============================================================================

def prune_active_joint_C(alg, sb, nc, m_base, solv_ij, F):
    """Greedily drop summands from Block C (indices sb..sb+nc-1) by solving
    the remaining m_base outputs jointly on B + C_sub while leaving B's
    original solved outputs and schoolbook coupling untouched."""
    m_tot, alphas, betas, gammas = alg
    p = F.p
    solv_set = set(solv_ij)
    rem_ij = [(i, j) for i in range(3) for j in range(m_base) if (i, j) not in solv_set]
    B_al = alphas[:sb]
    B_be = [[betas[t][l][:m_base] for l in range(2)] for t in range(sb)]
    C_al = alphas[sb:sb + nc]
    C_be = [[betas[t][l][:m_base] for l in range(2)] for t in range(sb, sb + nc)]

    M_B_full = [[(B_al[t][i1][l1] * B_be[t][l2][j1]) % p for t in range(sb)]
                for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m_base)]
    RHS_rem = [[1 if (l1 == l2 and (i1, j1) == pair) else 0 for pair in rem_ij]
               for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m_base)]

    kept_C = list(range(nc))
    for idx in range(nc):
        trial = [k for k in kept_C if k != idx]
        M_tr = [M_B_full[row] + [(C_al[k][i1][l1] * C_be[k][l2][j1]) % p for k in trial]
                for row, (i1, l1, l2, j1) in enumerate(
                    (i1, l1, l2, j1) for i1 in range(3) for l1 in range(2)
                    for l2 in range(2) for j1 in range(m_base)
                )]
        if core.solve_linear(M_tr, RHS_rem, F) is not None:
            kept_C = trial

    M_fin = [M_B_full[row] + [(C_al[k][i1][l1] * C_be[k][l2][j1]) % p for k in kept_C]
             for row, (i1, l1, l2, j1) in enumerate(
                 (i1, l1, l2, j1) for i1 in range(3) for l1 in range(2)
                 for l2 in range(2) for j1 in range(m_base)
             )]
    X_pr = core.solve_linear(M_fin, RHS_rem, F)
    assert X_pr is not None

    al_p = [alphas[t] for t in range(sb)] + [alphas[sb + k] for k in kept_C] + alphas[sb + nc:]
    be_p = [betas[t] for t in range(sb)] + [betas[sb + k] for k in kept_C] + betas[sb + nc:]
    ga_p = []
    for t in range(sb):
        ng = [row[:] for row in gammas[t]]
        for idx_p, (ii, jj) in enumerate(rem_ij):
            ng[ii][jj] = (ng[ii][jj] + X_pr[t][idx_p]) % p
        ga_p.append(ng)
    for pos, _k in enumerate(kept_C):
        ng = [[0] * m_tot for _ in range(3)]
        for idx_p, (ii, jj) in enumerate(rem_ij):
            ng[ii][jj] = X_pr[sb + pos][idx_p]
        ga_p.append(ng)
    ga_p.extend(gammas[sb + nc:])
    return (m_tot, al_p, be_p, ga_p), len(kept_C)


# =============================================================================
# 3. Algebraic H-Relation Builders: Chain4, Swap3, Cyc3 (Part 2)
# =============================================================================

def assemble_joint_alg(B_al, B_be, C_items, solv_ij, m_base, F, solve_C_alone=False):
    """Assemble a full <3, 2, m_base + m_sb> algorithm from collinear Block B
    and Block C, solving `solv_ij` on B and remaining base outputs either on
    C alone or jointly on B + C, and coupling nullspace(M_B) to schoolbook cols."""
    sb = len(B_al)
    nc = len(C_items)
    solv_set = set(solv_ij)
    rem_ij = [(i, j) for i in range(3) for j in range(m_base) if (i, j) not in solv_set]

    M_B = [[F.mul(B_al[t][i][l1], B_be[t][l2][j]) for t in range(sb)]
           for i in range(2) for l1 in range(2) for l2 in range(2) for j in range(m_base)]
    RHS_B = [[F.one if (l1 == l2 and (i, j) == pair) else F.zero for pair in solv_ij]
             for i in range(2) for l1 in range(2) for l2 in range(2) for j in range(m_base)]
    X_B = core.solve_linear(M_B, RHS_B, F) if solv_ij else [[F.zero] * 0 for _ in range(sb)]
    ns_MB = core.nullspace(M_B, sb, F)
    assert X_B is not None
    m_sb = len(ns_MB)

    if solve_C_alone:
        M_C = [[F.mul(C_items[t][0][i1][l1], C_items[t][1][l2][j1]) for t in range(nc)]
               for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m_base)]
        RHS_rem = [[F.one if (l1 == l2 and (i1, j1) == pair) else F.zero for pair in rem_ij]
                   for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m_base)]
        X_C = core.solve_linear(M_C, RHS_rem, F)
        assert X_C is not None
        X_joint = [[F.zero] * len(rem_ij) for _ in range(sb)] + X_C
    else:
        M_j = [[F.mul(B_al[t][i1][l1], B_be[t][l2][j1]) for t in range(sb)]
               + [F.mul(C_items[t][0][i1][l1], C_items[t][1][l2][j1]) for t in range(nc)]
               for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m_base)]
        RHS_rem = [[F.one if (l1 == l2 and (i1, j1) == pair) else F.zero for pair in rem_ij]
                   for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m_base)]
        X_joint = core.solve_linear(M_j, RHS_rem, F)
        assert X_joint is not None

    m_tot = m_base + m_sb
    alphas, betas, gammas = [], [], []
    for t in range(sb):
        alphas.append(B_al[t])
        betas.append([[B_be[t][l][j] if j < m_base else F.zero for j in range(m_tot)] for l in range(2)])
        ng = [[F.zero] * m_tot for _ in range(3)]
        for idx_p, (ii, jj) in enumerate(solv_ij):
            ng[ii][jj] = F.add(ng[ii][jj], X_B[t][idx_p])
        for idx_p, (ii, jj) in enumerate(rem_ij):
            ng[ii][jj] = F.add(ng[ii][jj], X_joint[t][idx_p])
        for k2 in range(m_sb):
            ng[0][m_base + k2] = ns_MB[k2][t]
            ng[1][m_base + k2] = ns_MB[k2][t]
        gammas.append(ng)
    for t in range(nc):
        alphas.append(C_items[t][0])
        betas.append([[C_items[t][1][l][j] if j < m_base else F.zero for j in range(m_tot)] for l in range(2)])
        ng = [[F.zero] * m_tot for _ in range(3)]
        for idx_p, (ii, jj) in enumerate(rem_ij):
            ng[ii][jj] = X_joint[sb + t][idx_p]
        gammas.append(ng)
    for i in range(3):
        for j in range(m_sb):
            for l in range(2):
                alphas.append([[F.one if (ii == i and ll == l) else F.zero for ll in range(2)] for ii in range(3)])
                betas.append([[F.one if (ll == l and jj == m_base + j) else F.zero for jj in range(m_tot)] for ll in range(2)])
                gammas.append([[F.one if (ii == i and jj == m_base + j) else F.zero for jj in range(m_tot)] for ii in range(3)])
    return (m_tot, alphas, betas, gammas), m_sb


def greedy_joint_compress_C(B_al, B_be, C_pool, solv_ij, m_base, F, seed, n_trials=25, solve_C_alone=False):
    """Deterministically find a minimal subset of C_pool solving remaining base outputs."""
    rng = random.Random(seed)
    p = F.p
    sb = len(B_al)
    solv_set = set(solv_ij)
    rem_ij = [(i, j) for i in range(3) for j in range(m_base) if (i, j) not in solv_set]
    n_rem = len(rem_ij)
    M_B_full = [[(B_al[t][i1][l1] * B_be[t][l2][j1]) % p for t in range(sb)]
                for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m_base)]
    RHS_rem = [[1 if (l1 == l2 and (i1, j1) == pair) else 0 for pair in rem_ij]
               for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m_base)]

    def solve_c(c_items):
        nc = len(c_items)
        if solve_C_alone:
            M = [[(c_items[t][0][i1][l1] * c_items[t][1][l2][j1]) % p for t in range(nc)]
                 for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m_base)]
        else:
            M = [M_B_full[row] + [(c_items[t][0][i1][l1] * c_items[t][1][l2][j1]) % p for t in range(nc)]
                 for row, (i1, l1, l2, j1) in enumerate(
                     (i1, l1, l2, j1) for i1 in range(3) for l1 in range(2)
                     for l2 in range(2) for j1 in range(m_base)
                 )]
        return core.solve_linear(M, RHS_rem, F)

    offset = 0 if solve_C_alone else sb
    best_C = None
    for _ in range(n_trials):
        sub = rng.sample(C_pool, min(55, len(C_pool)))
        X = solve_c(sub)
        if X is None:
            continue
        cur = [sub[t] for t in range(len(sub)) if any(X[offset + t][k] != 0 for k in range(n_rem))]
        improved = True
        while improved:
            improved = False
            order = list(range(len(cur)))
            rng.shuffle(order)
            for pos in order:
                cand = cur[:pos] + cur[pos + 1:]
                X2 = solve_c(cand)
                if X2 is not None:
                    cur = [cand[t] for t in range(len(cand)) if any(X2[offset + t][k] != 0 for k in range(n_rem))]
                    improved = True
                    break
        if best_C is None or len(cur) < len(best_C):
            best_C = cur
    assert best_C is not None
    return best_C


def build_chain4_rk6(F, seed=303):
    """m_base = 4 chain H-relation: xi_0 = e_0+z e_1, xi_1 = e_1+z e_2, xi_2 = e_2+z e_3,
    with rk(M_B) = 6 (sb = 10, m_sb = 4, m = 8) and minimal C."""
    p = F.p
    r_loc = random.Random(seed)
    B_al, B_be, seen = [], [], set()
    while len(B_al) < 10:
        a0, b0, a1 = F.rand_nz(r_loc), F.rand_nz(r_loc), F.rand_nz(r_loc)
        b1 = (b0 - a1) % p
        if (a0 * b1 - a1 * b0) % p == 0:
            continue
        inv0 = F.inv(a0)
        key = ((b0 * inv0) % p, (a1 * inv0) % p, (b1 * inv0) % p)
        if key in seen:
            continue
        seen.add(key)
        B_al.append([[a0, b0], [a1, b1], [0, 0]])
        B_be.append([[(a1 - a0 - b0) % p, (-b0) % p, (-b1) % p, 0], [a0, a1, 0, (-b1) % p]])

    r_c = random.Random(seed + 1000)
    C_pool = []
    for _ in range(45):
        u, w = F.rand_nz(r_c), F.rand_nz(r_c)
        a0, b0, a1, a2, b2 = [F.rand(r_c) for _ in range(5)]
        b1 = (a2 - (a1 - b0) * w * F.inv(u)) % p
        al = [[a0, b0], [a1, b1], [a2, b2]]
        if all(al[i][l] == 0 for i in range(3) for l in range(2)):
            continue
        be = [[(a1 * u - a0 * w - b0 * u) % p, (-b0 * w) % p, (-b1 * w) % p, (-b2 * w) % p],
              [(a0 * u) % p, (a1 * u) % p, (a2 * u) % p, (a2 * w + b2 * u - b1 * w) % p]]
        C_pool.append((al, be))

    M_C = [[(C_pool[t][0][i1][l1] * C_pool[t][1][l2][j1]) % p for t in range(len(C_pool))]
           for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(4)]
    RHS_C = [[1 if (l1 == l2 and i1 == i2 and j1 == j2) else 0 for i2 in range(3) for j2 in range(4)]
             for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(4)]
    X_C = core.solve_linear(M_C, RHS_C, F)
    assert X_C is not None
    C_items = [C_pool[t] for t in range(len(C_pool)) if any(X_C[t][k] != 0 for k in range(12))]
    return assemble_joint_alg(B_al, B_be, C_items, [], 4, F, solve_C_alone=True)


def build_swap3_B_and_pool(F, sb=15, seed=701):
    """Un-apolarized Swap3 m_base = 3 H-relation:
      xi_0 = e_0 + z e_1, xi_1 = e_1 + z e_0, xi_2 = (1 + z) e_2.
    Two branches: Branch +1 (u=1, w=1) and Branch -1 (u=1, w=-1)."""
    p = F.p
    r_loc = random.Random(seed)
    B_al, B_be, seen = [], [], set()
    while len(B_al) < sb:
        br = 1 if (len(B_al) % 2 == 0) else -1
        a0, b0, a1 = F.rand_nz(r_loc), F.rand_nz(r_loc), F.rand_nz(r_loc)
        if br == 1:
            b1 = (a0 + b0 - a1) % p
            be = [[(-b1) % p, (-b0) % p, 0], [a0, a1, 0]]
        else:
            b1 = (a0 + a1 - b0) % p
            be = [[b1, b0, 0], [a0, a1, 0]]
        if (a0 * b1 - a1 * b0) % p == 0:
            continue
        inv0 = F.inv(a0)
        key = (br, (b0 * inv0) % p, (a1 * inv0) % p, (b1 * inv0) % p)
        if key in seen:
            continue
        seen.add(key)
        B_al.append([[a0, b0], [a1, b1], [0, 0]])
        B_be.append(be)

    # Sparse Swap3 Block-C pool across Branch +1, Branch -1, and Branch arb
    C_pool, seen_c = [], set()
    def add_c(al, be):
        if all(al[i][l] == 0 for i in range(3) for l in range(2)):
            return
        vec = tuple((al[i][l1] * be[l2][j]) % p
                    for i in range(3) for l1 in range(2) for l2 in range(2) for j in range(3))
        if all(x == 0 for x in vec):
            return
        invf = pow(next(x for x in vec if x != 0), p - 2, p)
        nvec = tuple((x * invf) % p for x in vec)
        if nvec not in seen_c:
            seen_c.add(nvec)
            C_pool.append((al, be))

    for a0 in (0, 1, p - 1):
        for b0 in (0, 1, p - 1):
            for a1 in (0, 1, p - 1):
                for a2, b2 in ((1, 0), (0, 1), (1, 1)):
                    if sum(x != 0 for x in (a0, b0, a1)) > 2:
                        continue
                    b1 = (a0 + b0 - a1) % p
                    add_c([[a0, b0], [a1, b1], [a2, b2]], [[(-b1) % p, (-b0) % p, (-b2) % p], [a0, a1, a2]])
    for a0 in (0, 1, p - 1):
        for b0 in (0, 1, p - 1):
            for a1 in (0, 1, p - 1):
                if sum(x != 0 for x in (a0, b0, a1)) > 2:
                    continue
                b1 = (a0 + a1 - b0) % p
                add_c([[a0, b0], [a1, b1], [1, 1]], [[b1, b0, 1], [a0, a1, 1]])
    return B_al, B_be, C_pool, [(0, 0), (0, 1), (1, 0), (1, 1)]


def find_cube_roots(p):
    assert (p - 1) % 3 == 0
    for a in range(2, p):
        g = pow(a, (p - 1) // 3, p)
        if g != 1:
            return [1, g, (g * g) % p]
    raise RuntimeError("No cube roots of unity")


def build_cyc3_B_and_pool(F, sb=11, seed=801):
    """Cyclic m_base = 3 H-relation over F_10009 (p = 1 mod 3):
      xi_0 = e_0 + z e_1, xi_1 = e_1 + z e_2, xi_2 = e_2 + z e_0.
    Uses all 3 cube roots of unity w = omega in {1, g, g^2}."""
    p = F.p
    omegas = find_cube_roots(p)
    r_loc = random.Random(seed)
    B_al, B_be, seen = [], [], set()
    while len(B_al) < sb:
        om = omegas[len(B_al) % 3]
        a0, b0 = F.rand_nz(r_loc), F.rand_nz(r_loc)
        a1 = (b0 + a0 * om) % p
        b1 = (-a0 * om * om) % p
        if (a0 * b1 - a1 * b0) % p == 0:
            continue
        inv0 = F.inv(a0)
        key = ((b0 * inv0) % p, (a1 * inv0) % p, (b1 * inv0) % p)
        if key in seen:
            continue
        seen.add(key)
        B_al.append([[a0, b0], [a1, b1], [0, 0]])
        B_be.append([[0, (-b0 * om) % p, (-b1 * om) % p], [a0, a1, 0]])

    C_pool, seen_c = [], set()
    def add_c(al, be):
        if all(al[i][l] == 0 for i in range(3) for l in range(2)):
            return
        vec = tuple((al[i][l1] * be[l2][j]) % p
                    for i in range(3) for l1 in range(2) for l2 in range(2) for j in range(3))
        if all(x == 0 for x in vec):
            return
        invf = pow(next(x for x in vec if x != 0), p - 2, p)
        nvec = tuple((x * invf) % p for x in vec)
        if nvec not in seen_c:
            seen_c.add(nvec)
            C_pool.append((al, be))

    for om in omegas:
        om2 = (om * om) % p
        for a0 in (0, 1, p - 1):
            for b0 in (0, 1, p - 1):
                for a2 in (0, 1, p - 1):
                    for b2 in (0, 1, p - 1):
                        if a2 == 0 and b2 == 0:
                            continue
                        if sum(x != 0 for x in (a0, b0, a2, b2)) > 2:
                            continue
                        # Cyclic relation: A_0(z) = q_z(e_0 + z e_1), etc., with u=1, w=om:
                        # a1 = b0 + a0*om - b2*om^2? Actually exact Cyc3 condition:
                        # p0 = -b2*om, p1 = -b0*om, p2 = -b1*om; q0 = a0, q1 = a1, q2 = a2
                        # with q0 - p1 = a0 + b0*om? Check: q_z(e_0 + z e_1) = (q0) + z(q1 - p0) - z^2 p1
                        # For A_0(z)*(1 + z*om) = (a0) + z(b0 + a0*om) + z^2(b0*om):
                        #   q0 = a0, q1 - p0 = b0 + a0*om, -p1 = b0*om
                        #   q1 = a1, q2 - p1 = b1 + a1*om, -p2 = b1*om
                        #   q2 = a2, q0 - p2 = b2 + a2*om, -p0 = b2*om
                        # => p0 = -b2*om, p1 = -b0*om, p2 = -b1*om
                        # => a1 = b0 + a0*om - b2*om, a2 = b1 + a1*om - b0*om => b1 = a2 - a1*om + b0*om
                        # and consistency: a0 + b1*om = b2 + a2*om => a0 + (a2 - a1*om + b0*om)*om = b2 + a2*om
                        # => a0 - a1*om^2 + b0*om^2 = b2 => a0 - (b0 + a0*om - b2*om)*om^2 + b0*om^2 = b2
                        # => a0 - a0 + b2 = b2 IDENTICALLY!
                        a1 = (b0 + a0 * om - b2 * om) % p
                        b1 = (a2 - a1 * om + b0 * om) % p
                        al = [[a0, b0], [a1, b1], [a2, b2]]
                        be = [[(-b2 * om) % p, (-b0 * om) % p, (-b1 * om) % p], [a0, a1, a2]]
                        add_c(al, be)
    return B_al, B_be, C_pool, [(0, 1), (1, 1)]


# =============================================================================
# 4. Exact Integer ApolarSwap / FactSwap Constructions (Part 3)
# =============================================================================

def make_factswap_B_int(counts=(3, 3, 3, 2), vals_list=(2, 3, -2, 4, -3)):
    """Exact integer collinear Block B lying on the factored apolar line pairs:
      Branch +1: Q_+2 = (a1 + a0)(a1 - a0 - 2 b0) = 0  [Lines +A and +B]
      Branch -1: Q_-2 = (a1 - a0)(a1 + a0 - 2 b0) = 0  [Lines -A and -B]
    For counts = (3, 3, 3, 2): |B| = 11, rk(M_B) = 10, solves 4 outputs, m_sb = 1!
    For counts = (3, 3, 3, 3): |B| = 12, rk(M_B) = 10, solves 4 outputs, m_sb = 2!
    For counts = (3, 2, 3, 2): |B| = 10, rk(M_B) = 10, solves 4 outputs, m_sb = 0!
    """
    n_pA, n_pB, n_mA, n_mB = counts
    B_al, B_be = [], []
    for v in vals_list[:n_pA]:
        a0, b0, a1, b1 = 1, v, -1, 2 + v
        B_al.append([[a0, b0], [a1, b1], [0, 0]])
        B_be.append([[-b1, -b0, 0], [a0, a1, 0]])
    for v in vals_list[:n_pB]:
        a0, b0, a1, b1 = 1, v, 1 + 2 * v, -v
        B_al.append([[a0, b0], [a1, b1], [0, 0]])
        B_be.append([[-b1, -b0, 0], [a0, a1, 0]])
    for v in vals_list[:n_mA]:
        a0, b0, a1, b1 = 1, v, 1, 2 - v
        B_al.append([[a0, b0], [a1, b1], [0, 0]])
        B_be.append([[b1, b0, 0], [a0, a1, 0]])
    for v in vals_list[:n_mB]:
        a0, b0, a1, b1 = 1, v, 2 * v - 1, v
        B_al.append([[a0, b0], [a1, b1], [0, 0]])
        B_be.append([[b1, b0, 0], [a0, a1, 0]])
    return B_al, B_be


def make_C_from_pts(pts_plus, pts_minus):
    """Build exact integer Swap3 Block-C summands from Branch +1 tuples
    (a0, b0, a1, a2, b2) and Branch -1 tuples (a0, b0, a1, a2)."""
    C_int = []
    for a0, b0, a1, a2, b2 in pts_plus:
        b1 = a0 + b0 - a1
        C_int.append(([[a0, b0], [a1, b1], [a2, b2]], [[-b1, -b0, -b2], [a0, a1, a2]]))
    for a0, b0, a1, a2 in pts_minus:
        b1 = a0 + a1 - b0
        C_int.append(([[a0, b0], [a1, b1], [a2, a2]], [[b1, b0, a2], [a0, a1, a2]]))
    return C_int


# Exact integer Block-C configurations for ApolarSwap / FactSwap (all satisfy a2*b2 = 0 on Br +1):
# 1. Champion C12 with 6 rank-1 summands (4 in Br +1, 2 in Br -1): d_Om = 4 (raw), d_Om = 6, d_Y = 0 (flipped) -> S_9 = 26!
PTS_C12_RK1_6_PLUS = [
    (0, 0, 0, 1, 0), (0, 0, 0, 0, 1), (0, 1, 0, 0, 1), (1, 0, 1, 1, 0),
    (0, 1, 0, 1, 0), (0, 1, 2, 1, 0), (0, 1, 2, 0, 1), (1, 0, -1, 0, 1),
]
PTS_C12_RK1_6_MINUS = [(0, 0, 0, 1), (1, 1, 1, 1), (1, 0, 1, 1), (1, 2, 3, 1)]

# 2. C12 with 5 rank-1 summands (d_Om = 5 raw, S_9 = 30; flipped d_Om = 7, d_Y = 0, S_9 = 27)
PTS_C12_RK1_5_PLUS = [
    (0, 0, 0, 1, 0), (0, 0, 0, 0, 1), (0, 1, 0, 0, 1), (1, 0, 1, 1, 0),
    (0, 1, 0, 1, 0), (0, 1, 2, 1, 0), (0, 1, 2, 0, 1), (1, 0, -1, 0, 1),
]
PTS_C12_RK1_5_MINUS = [(0, 0, 0, 1), (1, 0, 1, 1), (0, 1, 0, 1), (1, 2, 3, 1)]

# 3. C13 aligned (4 rank-1 summands -> d_Om = 6 raw, S_9 = 34; flipped -> S_9 = 31)
PTS_C13_ALIGNED_PLUS = [
    (0, 0, 0, 1, 0), (0, 0, 0, 0, 1), (1, 0, -1, 0, 1), (1, 0, 1, 1, 0),
    (0, 1, 2, 1, 0), (0, 1, 2, 0, 1), (1, 1, -1, 1, 0), (1, 1, -1, 0, 1), (1, 1, 3, 1, 0),
]
PTS_C13_ALIGNED_MINUS = [(0, 0, 0, 1), (1, 0, 1, 1), (0, 1, 2, 1), (1, 1, 1, 1)]

# 4. C13 high-rank1 (7 rank-1 summands -> d_Om = 4 raw, S_9 = 32; flipped -> S_9 = 29)
PTS_C13_RK1_HIGH_PLUS = [
    (0, 0, 0, 1, 0), (0, 0, 0, 0, 1), (0, 1, 0, 0, 1), (1, 0, 1, 1, 0),
    (0, 1, 0, 1, 0), (0, 1, 2, 1, 0), (0, 1, 2, 0, 1), (1, 0, -1, 0, 1),
    (1, -1, 1, 1, -1),
]
PTS_C13_RK1_HIGH_MINUS = [(0, 0, 0, 1), (1, 1, 1, 1), (1, 0, 1, 1), (1, 2, 3, 1)]

# 5. C14 aligned (d_Om = 6 raw, S_9 = 37; flipped -> S_9 = 34)
PTS_C14_PLUS = PTS_C13_ALIGNED_PLUS + [(1, -1, -1, 0, 1)]
PTS_C14_MINUS = PTS_C13_ALIGNED_MINUS


def build_apolar_int(counts, pts_plus, pts_minus, F):
    B_al_i, B_be_i = make_factswap_B_int(counts)
    C_int = make_C_from_pts(pts_plus, pts_minus)
    B_al = [[[F.elem(x) for x in row] for row in a] for a in B_al_i]
    B_be = [[[F.elem(x) for x in row] for row in b] for b in B_be_i]
    C_f = [([[F.elem(x) for x in row] for row in a], [[F.elem(x) for x in row] for row in b])
           for a, b in C_int]
    return assemble_joint_alg(B_al, B_be, C_f, [(0, 0), (0, 1), (1, 0), (1, 1)], 3, F)


def apply_alt_4step_CSB_flip(m, al, be, ga, F):
    """Alternative 4-step flip mixing Block C (summands 11, 12) and schoolbook
    summands (23, 24, 28) on ApolarSwap C12 rk1=6, reaching S_9 = 26, d_Y = 0
    via a distinct flip orbit."""
    # Note: gamma[11] = -gamma[12] (ratio = -1)
    al, be, ga = apply_flip_exact(al, be, ga, "gamma", 23, 24, -2, 1, F, ratio=1)
    al, be, ga = apply_flip_exact(al, be, ga, "gamma", 11, 12, 1, 0, F, ratio=-1)
    al, be, ga = apply_flip_exact(al, be, ga, "beta", 24, 28, -1, 0, F, ratio=1)
    al, be, ga = apply_flip_exact(al, be, ga, "beta", 24, 28, -2, 1, F, ratio=1)
    return m, al, be, ga


# =============================================================================
# 5. Main Driver & Reporting
# =============================================================================

def koszul_ok(res):
    return bool(res["ok_K1"] and res["ok_K2"] and res["k2"] == 0)


def controls_ok(res):
    return bool(
        res["ok_DIM1"] and res["ok_DIM2"] and res["ok_Q19"] and res["ok_R43"]
        and res["ok_N0"] and res["ok_L4"] and res["ok_p_le_t"]
        and res["ok_7a"] and res["ok_7b"]
    )


def format_compact_row(label, res, repro_tag):
    m, r = res["m"], res["r"]
    denom = 4 * res["d_Y"] + res["d"] + 3 * res["g"]
    quot = (4.0 * res["t_lam"] / denom) if denom > 0 else 0.0
    ok_9 = int(res["ok_9"])
    ok_9p = int(res["ok_9p"])
    ok_K = int(koszul_ok(res))
    ok_C = int(controls_ok(res))
    return (
        f"{label:34s} | {res['field']:8s} | m={m:2d} r={r:3d} r/m={r/m:5.2f} | "
        f"g={res['g']:2d} d={res['d']:2d} (dO={res['d_Om']:2d},dY={res['d_Y']:2d}) | "
        f"q={res['q']:2d} H={res['dim_Hlam']:2d} tL={res['t_lam']:2d} | "
        f"S9={res['slack_9']:3d} Q={quot:6.2%} | OK[{ok_9},{ok_9p},{ok_K},{ok_C}] | {repro_tag}"
    )


def main():
    t0 = time.time()
    F10007 = core.PrimeField(10007)
    F10009 = core.PrimeField(10009)
    F1e97 = core.PrimeField(1000000007)
    Fqz = core.RatQField()
    rng = random.Random(202607)

    all_records = []   # (label, alg_key, res, repro_tag)

    def record(label, alg_key, alg, F_cur, repro_tag, check_second_dir=True):
        res = core.analyze_algorithm(
            *alg, F_cur, rng if not isinstance(F_cur, core.RatQField) else None,
            compute_kappa_p=False, check_second_dir=check_second_dir
        )
        all_records.append((label, alg_key, res, repro_tag))
        print(format_compact_row(label, res, repro_tag), flush=True)
        return res

    # -------------------------------------------------------------------------
    print("=" * 155)
    print("PART 1: Direct Joint B+C Pruning & Universal 3-Step d_Y=0 Flip on Baseline Active Blocks")
    print("=" * 155)
    alg_act = core.build_active_tlam_alg(F10007, seed=2026, s_block=37, r_comp=60)
    record("Active(3,2,15) baseline", "active15_base", alg_act, F10007, "core.build_active_tlam_alg(seed=2026)")

    alg_act_dY0 = apply_universal_dY0_sb_flips(*alg_act, m_sb=9, F=F10007)
    record("Active(3,2,15) + dY0-flip", "active15_dY0", alg_act_dY0, F10007, "seed=2026 + 9x 3-step dY0-flip")

    solv_act = [(i, j) for i in range(2) for j in (0, 1, 3, 4)]
    alg_act_pr, nc_act = prune_active_joint_C(alg_act, 37, 60, 6, solv_act, F10007)
    record(f"Active(3,2,15) C-pruned(|C|={nc_act})", "active15_pruned", alg_act_pr, F10007, "seed=2026 + greedy joint C-prune")

    alg_act_pr_dY0 = apply_universal_dY0_sb_flips(*alg_act_pr, m_sb=9, F=F10007)
    record(f"Active(3,2,15) prune+dY0", "active15_pruned_dY0", alg_act_pr_dY0, F10007, "seed=2026 + C-prune + dY0-flip")

    # Active deg2-H baseline & dY0-flip (m_sb = 20 for sb=58 -> 20*6=120 SB summands)
    alg_deg2 = suche.build_active_deg2_H(F10007, s_block=58, r_comp=95, seed=58)
    m_sb_deg2 = alg_deg2[0] - 9
    record("Active deg2-H sb=58 baseline", "deg2_base", alg_deg2, F10007, "suche.build_active_deg2_H(sb=58,seed=58)")
    alg_deg2_dY0 = apply_universal_dY0_sb_flips(*alg_deg2, m_sb=m_sb_deg2, F=F10007)
    record("Active deg2-H sb=58 + dY0-flip", "deg2_dY0", alg_deg2_dY0, F10007, "sb=58,seed=58 + dY0-flip")

    # -------------------------------------------------------------------------
    print("\n" + "=" * 155)
    print("PART 2: Compact Algebraic H-Relations (Chain4, Swap3, Cyc3) + Joint B+C + d_Y=0 Flip")
    print("=" * 155)
    alg_ch4, msb_ch4 = build_chain4_rk6(F10009, seed=303)
    record("Chain4 rk6 (m_base=4)", "chain4_rk6", alg_ch4, F10009, "build_chain4_rk6(seed=303)")
    alg_ch4_dY0 = apply_universal_dY0_sb_flips(*alg_ch4, m_sb=msb_ch4, F=F10009)
    record("Chain4 rk6 + dY0-flip", "chain4_rk6_dY0", alg_ch4_dY0, F10009, "chain4_rk6(seed=303) + dY0-flip")

    # Swap3 (un-apolarized, sb=15, msb=3, m=6)
    sB_al, sB_be, sC_pool, s_solv = build_swap3_B_and_pool(F10007, sb=15, seed=701)
    sC_alone = greedy_joint_compress_C(sB_al, sB_be, sC_pool, s_solv, 3, F10007, seed=702, n_trials=20, solve_C_alone=True)
    alg_sw3_a, msb_sw3 = assemble_joint_alg(sB_al, sB_be, sC_alone, s_solv, 3, F10007, solve_C_alone=True)
    record(f"Swap3 C-alone (|C|={len(sC_alone)})", "swap3_alone", alg_sw3_a, F10007, "Swap3(sb=15,seed=701/702)")

    sC_joint = greedy_joint_compress_C(sB_al, sB_be, sC_pool, s_solv, 3, F10007, seed=703, n_trials=30, solve_C_alone=False)
    alg_sw3_j, msb_sw3j = assemble_joint_alg(sB_al, sB_be, sC_joint, s_solv, 3, F10007, solve_C_alone=False)
    record(f"Swap3 joint B+C (|C|={len(sC_joint)})", "swap3_joint", alg_sw3_j, F10007, "Swap3(sb=15,seed=701/703)")

    alg_sw3_jd = apply_universal_dY0_sb_flips(*alg_sw3_j, m_sb=msb_sw3j, F=F10007)
    record(f"Swap3 joint + dY0-flip", "swap3_joint_dY0", alg_sw3_jd, F10007, "Swap3(sb=15,seed=701/703)+dY0")

    # Cyc3 over F_10009 (sb=11, msb=3, m=6)
    cB_al, cB_be, cC_pool, c_solv = build_cyc3_B_and_pool(F10009, sb=11, seed=801)
    cC_joint = greedy_joint_compress_C(cB_al, cB_be, cC_pool, c_solv, 3, F10009, seed=802, n_trials=30, solve_C_alone=False)
    alg_cyc3_j, msb_cyc3 = assemble_joint_alg(cB_al, cB_be, cC_joint, c_solv, 3, F10009, solve_C_alone=False)
    record(f"Cyc3 joint B+C (|C|={len(cC_joint)})", "cyc3_joint", alg_cyc3_j, F10009, "Cyc3(sb=11,seed=801/802)")

    alg_cyc3_jd = apply_universal_dY0_sb_flips(*alg_cyc3_j, m_sb=msb_cyc3, F=F10009)
    record(f"Cyc3 joint + dY0-flip", "cyc3_joint_dY0", alg_cyc3_jd, F10009, "Cyc3(sb=11,seed=801/802)+dY0")

    # -------------------------------------------------------------------------
    print("\n" + "=" * 155)
    print("PART 3: Apolar Conic Compression (ApolarSwap / FactSwap), Rank-1 Block C, and d_Y=0 Flips")
    print("=" * 155)
    # Boundary case m_sb = 0 (m = 3, r = 22): t_lam drops to 0 when coupling column is removed
    alg_m3, _ = build_apolar_int((3, 2, 3, 2), PTS_C12_RK1_6_PLUS, PTS_C12_RK1_6_MINUS, F10007)
    record("ApolarSwap (3,2,3,2)+C12 [msb=0]", "apolar_m3_msb0", alg_m3, F10007, "exact-int B(3,2,3,2)+C12_rk1_6")

    # C14 aligned
    alg_c14, msb = build_apolar_int((3, 3, 3, 2), PTS_C14_PLUS, PTS_C14_MINUS, F10007)
    record("FactSwap + C14 aligned", "fact_c14", alg_c14, F10007, "exact-int B(3,3,3,2)+C14")
    record("FactSwap + C14 + dY0-flip", "fact_c14_dY0", apply_universal_dY0_sb_flips(*alg_c14, msb, F10007), F10007, "exact-int B(3,3,3,2)+C14+dY0")

    # C13 aligned
    alg_c13a, msb = build_apolar_int((3, 3, 3, 2), PTS_C13_ALIGNED_PLUS, PTS_C13_ALIGNED_MINUS, F10007)
    record("FactSwap + C13 aligned", "fact_c13a", alg_c13a, F10007, "exact-int B(3,3,3,2)+C13_aligned")
    record("FactSwap + C13 aligned + dY0", "fact_c13a_dY0", apply_universal_dY0_sb_flips(*alg_c13a, msb, F10007), F10007, "exact-int B(3,3,3,2)+C13_al+dY0")

    # C13 high-rk1
    alg_c13r, msb = build_apolar_int((3, 3, 3, 2), PTS_C13_RK1_HIGH_PLUS, PTS_C13_RK1_HIGH_MINUS, F10007)
    record("FactSwap + C13 (rk1=7)", "fact_c13r", alg_c13r, F10007, "exact-int B(3,3,3,2)+C13_rk1")
    record("FactSwap + C13 (rk1=7) + dY0", "fact_c13r_dY0", apply_universal_dY0_sb_flips(*alg_c13r, msb, F10007), F10007, "exact-int B(3,3,3,2)+C13_rk1+dY0")

    # ApolarSwap (3,3,3,3) [m=5, q=2]
    alg_m5, msb5 = build_apolar_int((3, 3, 3, 3), PTS_C12_RK1_6_PLUS, PTS_C12_RK1_6_MINUS, F10007)
    record("ApolarSwap (3,3,3,3)+C12 [q=2]", "apolar_m5", alg_m5, F10007, "exact-int B(3,3,3,3)+C12_rk1_6")
    record("ApolarSwap (3,3,3,3)+C12 + dY0", "apolar_m5_dY0", apply_universal_dY0_sb_flips(*alg_m5, msb5, F10007), F10007, "exact-int B(3,3,3,3)+C12+dY0")

    # ApolarSwap C12 (rk1=5)
    alg_c12_5, msb = build_apolar_int((3, 3, 3, 2), PTS_C12_RK1_5_PLUS, PTS_C12_RK1_5_MINUS, F10007)
    record("ApolarSwap C12 (rk1=5) raw", "apolar_c12_r5", alg_c12_5, F10007, "exact-int B(3,3,3,2)+C12_rk1_5")
    record("ApolarSwap C12 (rk1=5) + dY0", "apolar_c12_r5_dY0", apply_universal_dY0_sb_flips(*alg_c12_5, msb, F10007), F10007, "exact-int B(3,3,3,2)+C12_r5+dY0")

    # ApolarSwap C12 (rk1=6) raw
    alg_c12_6, msb = build_apolar_int((3, 3, 3, 2), PTS_C12_RK1_6_PLUS, PTS_C12_RK1_6_MINUS, F10007)
    record("ApolarSwap C12 (rk1=6) raw", "apolar_c12_r6", alg_c12_6, F10007, "exact-int B(3,3,3,2)+C12_rk1_6")

    # Champion 1: ApolarSwap C12 (rk1=6) + universal 3-step dY0 flip
    alg_best = apply_universal_dY0_sb_flips(*alg_c12_6, msb, F10007)
    record("ApolarSwap C12(rk1=6)+3step dY0", "apolar_best_3step", alg_best, F10007, "exact-int C12_rk1_6 + 3-step dY0")

    # Champion 2 (distinct flip orbit): ApolarSwap C12 (rk1=6) + 4-step C+SB flip
    alg_alt4 = apply_alt_4step_CSB_flip(*alg_c12_6, F10007)
    record("ApolarSwap C12(rk1=6)+4step C+SB", "apolar_best_4step", alg_alt4, F10007, "exact-int C12_rk1_6 + 4-step C+SB")

    # -------------------------------------------------------------------------
    print("\n" + "=" * 155)
    print("PART 4: Multi-Field (F_10009, F_{10^9+7}) and EXACT Q(z) Verification of Champion Algorithms")
    print("=" * 155)
    for F_ver in (F10009, F1e97):
        a_v, msb_v = build_apolar_int((3, 3, 3, 2), PTS_C12_RK1_6_PLUS, PTS_C12_RK1_6_MINUS, F_ver)
        record(f"Champion 3-step ({F_ver.name})", "apolar_best_3step", apply_universal_dY0_sb_flips(*a_v, msb_v, F_ver), F_ver, f"exact-int C12_rk1_6 + 3-step ({F_ver.name})")
        record(f"Champion 4-step ({F_ver.name})", "apolar_best_4step", apply_alt_4step_CSB_flip(*a_v, F_ver), F_ver, f"exact-int C12_rk1_6 + 4-step ({F_ver.name})")

    a_q, msb_q = build_apolar_int((3, 3, 3, 2), PTS_C12_RK1_6_PLUS, PTS_C12_RK1_6_MINUS, Fqz)
    alg_q_best = apply_universal_dY0_sb_flips(*a_q, msb_q, Fqz)
    record("Champion 3-step EXACT Q(z)", "apolar_best_3step", alg_q_best, Fqz, "exact-int C12_rk1_6 + 3-step (Q(z))", check_second_dir=False)

    # -------------------------------------------------------------------------
    print("\n" + "=" * 155)
    print("SUMMARY DISTRIBUTIONS (All Compact-Family Runs)")
    print("=" * 155)
    n_tot = len(all_records)
    n_viol_9 = sum(1 for _, _, r, _ in all_records if not r["ok_9"])
    n_viol_9p = sum(1 for _, _, r, _ in all_records if not r["ok_9p"])
    n_viol_K = sum(1 for _, _, r, _ in all_records if not koszul_ok(r))
    n_viol_C = sum(1 for _, _, r, _ in all_records if not controls_ok(r))
    print(f"Total verified runs: {n_tot} | Violations: (9)={n_viol_9}, (9')={n_viol_9p}, Koszul={n_viol_K}, Controls={n_viol_C}")
    for key_name, fn in [
        ("g", lambda r: r["g"]),
        ("d_Om", lambda r: r["d_Om"]),
        ("d_Y", lambda r: r["d_Y"]),
        ("dim_Hlam", lambda r: r["dim_Hlam"]),
        ("t_lam", lambda r: r["t_lam"]),
        ("S_9", lambda r: r["slack_9"]),
    ]:
        cnt = Counter(fn(r) for _, _, r, _ in all_records)
        print(f"  {key_name:8s}: {dict(sorted(cnt.items()))}")
    rm_vals = sorted(round(r["r"] / r["m"], 3) for _, _, r, _ in all_records)
    print(f"  r/m     : min={rm_vals[0]:.3f}, median={rm_vals[len(rm_vals)//2]:.3f}, max={rm_vals[-1]:.3f}")

    # Ranked Top-10 distinct algorithms with smallest S_9 at t_lam >= 1
    print("\n" + "=" * 155)
    print("TOP-10 DISTINCT ALGORITHMS WITH SMALLEST SLACK S_9 AT t_lam >= 1 (NO HK DIRECT SUMS)")
    print("=" * 155)
    seen_keys = set()
    distinct_tL = []
    for label, alg_key, res, repro_tag in all_records:
        if res["t_lam"] >= 1 and alg_key not in seen_keys:
            seen_keys.add(alg_key)
            denom = 4 * res["d_Y"] + res["d"] + 3 * res["g"]
            quot = 4.0 * res["t_lam"] / denom
            distinct_tL.append((res["slack_9"], -quot, res["r"] / res["m"], label, res, repro_tag))
    distinct_tL.sort(key=lambda x: (x[0], x[1], x[2]))
    for rank, (s9, neg_q, rm, label, res, repro_tag) in enumerate(distinct_tL[:10], 1):
        print(f"#{rank:2d} " + format_compact_row(label, res, repro_tag))

    print(f"\nElapsed: {time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()
