#!/usr/bin/env python3
"""Exact CEGAR-SAT solver v3 for Model 1 GF(2) Fano cores (e=2, x=sigma=0).
100% sound and complete for Model 1 (D >= 16, D = ell + 3):
- Exact local rank conditions: dim(Ntilde_c) == 2 * r_c
- Theorem 1: all (triple, weight) pairs distinct (boolean x[ti][w])
- Theorem 2: no triple appears with all 3 weights (at most 2 per triple)
- Theorem 3: no weight-1 vector e_t in Mtilde (proven impossible for D >= 16)
- Exact single-weight (H) constraints: k_w >= 1 => p_w >= k_w + 2 (using exact bidirectional unary counters)
- Exact lossless symmetry breaking: D_0 >= D_1 >= D_2 and k_0 >= k_1 >= k_2 >= 0, k_1 >= 1
- Exact H-violation + M / Mtilde CEGAR clauses
"""
import time
import sys
from collections import defaultdict
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType

TRIPLES = [(a, b, a ^ b) for a in range(1, 8) for b in range(1, 8) if a != b]
TRIPLE_TO_IDX = {t: i for i, t in enumerate(TRIPLES)}
assert len(TRIPLES) == 42

def popcount(x):
    return bin(x).count('1')

POINT_LINES = {}
for p in range(1, 8):
    etas = [v for v in range(1, 8) if popcount(v & p) % 2 == 0]
    assert len(etas) == 3 and (etas[0] ^ etas[1]) == etas[2]
    POINT_LINES[p] = etas

def triple_line(triple):
    a, b, c = triple
    for v in range(1, 8):
        if popcount(v & a) % 2 == 0 and popcount(v & b) % 2 == 0:
            return v
    raise RuntimeError("No line found")

TRIPLE_ETA = [triple_line(t) for t in TRIPLES]

POINT_INC = {}
for col in range(3):
    for p in range(1, 8):
        etas = POINT_LINES[p]
        lst = []
        for ti, tr in enumerate(TRIPLES):
            if tr[col] == p:
                L = etas.index(TRIPLE_ETA[ti])
                for wi in range(3):
                    lst.append((ti, wi, L))
        POINT_INC[(col, p)] = lst

VECS = [(1, 0), (0, 1), (1, 1)]
MAT_MASKS = []
for m00 in (0, 1):
    for m01 in (0, 1):
        for m10 in (0, 1):
            for m11 in (0, 1):
                mask = 0
                for L in range(3):
                    u0, u1 = VECS[L]
                    for wi in range(3):
                        v0, v1 = VECS[wi]
                        val = (u0 * m00 * v0 + u0 * m01 * v1 + u1 * m10 * v0 + u1 * m11 * v1) % 2
                        if val:
                            mask |= (1 << (L * 3 + wi))
                MAT_MASKS.append(mask)

NONZERO_HYPERPLANES = [
    [(L, wi) for L in range(3) for wi in range(3) if (mask >> (L * 3 + wi)) & 1]
    for mask in MAT_MASKS[1:]
]

# For each cell (L, wi), list the 8 nonzero hyperplanes containing (L, wi)
HYPERPLANES_FOR_CELL = {}
for L in range(3):
    for wi in range(3):
        HYPERPLANES_FOR_CELL[(L, wi)] = [
            [cell for cell in nz if cell != (L, wi)]
            for nz in NONZERO_HYPERPLANES if (L, wi) in nz
        ]
        assert len(HYPERPLANES_FOR_CELL[(L, wi)]) == 8

RANK1_FOR_W = {0: [], 1: [], 2: []}
for wi_req in range(3):
    v0, v1 = VECS[wi_req]
    for a0 in (0, 1):
        for a1 in (0, 1):
            if (a0 * v0 + a1 * v1) % 2 != 1:
                continue
            for y0 in (0, 1):
                for y1 in (0, 1):
                    m_idx = ((y0 & a0) << 3) | ((y0 & a1) << 2) | ((y1 & a0) << 1) | (y1 & a1)
                    RANK1_FOR_W[wi_req].append(MAT_MASKS[m_idx])

def gf2_rref(rows, ncols):
    a = list(rows)
    pivs = []
    r = 0
    for j in range(ncols):
        found = next((i for i in range(r, len(a)) if (a[i] >> j) & 1), None)
        if found is None:
            continue
        a[r], a[found] = a[found], a[r]
        for i in range(len(a)):
            if i != r and ((a[i] >> j) & 1):
                a[i] ^= a[r]
        pivs.append(j)
        r += 1
    return a[:r], pivs

def gf2_nullspace(rows, ncols):
    a, pivs = gf2_rref(rows, ncols)
    piv_set = set(pivs)
    free = [j for j in range(ncols) if j not in piv_set]
    basis = []
    for fj in free:
        vec = (1 << fj)
        for row_i, pj in enumerate(pivs):
            if (a[row_i] >> fj) & 1:
                vec |= (1 << pj)
        basis.append(vec)
    return basis

def gf2_in_span(vec, basis_rows):
    basis = {}
    for x in basis_rows:
        while x:
            b = x.bit_length() - 1
            if b in basis: x ^= basis[b]
            else: basis[b] = x; break
    x = vec
    while x:
        b = x.bit_length() - 1
        if b in basis: x ^= basis[b]
        else: return False
    return True

def analyze_model(terms):
    ell = len(terms)
    W0 = [VECS[wi][0] for _, wi in terms]
    W1 = [VECS[wi][1] for _, wi in terms]
    M_checks = []
    Mt_checks = []
    D = 0
    Dtilde = 0
    for col in range(3):
        by_p = defaultdict(list)
        for idx, (ti, wi) in enumerate(terms):
            by_p[TRIPLES[ti][col]].append(idx)
        for p, ids in by_p.items():
            k = len(ids)
            w_rows = []
            for row in (W0, W1):
                m = 0
                for pos, idx in enumerate(ids):
                    if row[idx]:
                        m |= (1 << pos)
                if m:
                    w_rows.append(m)
            nc_b, _ = gf2_rref(w_rows, k)
            D += len(nc_b)
            for h_small in gf2_nullspace(nc_b, k):
                h_big = 0
                for pos, idx in enumerate(ids):
                    if (h_small >> pos) & 1:
                        h_big |= (1 << idx)
                M_checks.append(h_big)

            etas = POINT_LINES[p]
            nt_rows = []
            for nmask in nc_b:
                m1 = 0
                m2 = 0
                for pos, idx in enumerate(ids):
                    if (nmask >> pos) & 1:
                        eta = TRIPLE_ETA[terms[idx][0]]
                        if eta == etas[0]:
                            m1 |= (1 << pos)
                        elif eta == etas[1]:
                            m2 |= (1 << pos)
                        else:
                            m1 |= (1 << pos)
                            m2 |= (1 << pos)
                if m1: nt_rows.append(m1)
                if m2: nt_rows.append(m2)
            nt_b, _ = gf2_rref(nt_rows, k)
            Dtilde += len(nt_b)
            for h_small in gf2_nullspace(nt_b, k):
                h_big = 0
                for pos, idx in enumerate(ids):
                    if (h_small >> pos) & 1:
                        h_big |= (1 << idx)
                Mt_checks.append(h_big)

    M_basis = gf2_nullspace(M_checks, ell)
    Mt_basis = gf2_nullspace(Mt_checks, ell)
    e_val = len(M_basis)
    et_val = len(Mt_basis)
    x_val = (2 * D - Dtilde) + (et_val - 3 * e_val)
    sig_val = 2 * ell - 2 * D + 3 * e_val
    return {
        'ell': ell, 'D': D, 'Dtilde': Dtilde,
        'e': e_val, 'etilde': et_val, 'x': x_val, 'sigma_formal': sig_val,
        'M_basis': M_basis, 'Mt_basis': Mt_basis
    }

def build_exact_unary_counter(lits, max_k, new_var, clauses):
    """Build exact bidirectional unary counter out[0..max_k-1] where
    out[j] <=> sum(lits) >= j + 1 (exact in BOTH directions!).
    Uses a binary-tree merge (totalizer with BOTH directions), O(n * max_k) clauses."""
    def merge(A, B):
        # A[i] <=> sumA >= i+1; B[j] <=> sumB >= j+1
        m = min(len(A) + len(B), max_k)
        C = [new_var() for _ in range(m)]
        # Forward (=>): sumA >= a and sumB >= b => sumC >= a+b (for a in 0..len(A), b in 0..len(B), 1 <= a+b <= m)
        for a in range(len(A) + 1):
            for b in range(len(B) + 1):
                s = a + b
                if 1 <= s <= m:
                    cl = [C[s - 1]]
                    if a > 0: cl.append(-A[a - 1])
                    if b > 0: cl.append(-B[b - 1])
                    clauses.append(cl)
        # Backward (<=): sumA <= a and sumB <= b => sumC <= a+b
        # i.e. (a < len(A) ? !A[a] : True) and (b < len(B) ? !B[b] : True) => !C[a+b] (for a+b < m)
        for a in range(len(A) + 1):
            for b in range(len(B) + 1):
                s = a + b
                if s < m:
                    cl = [-C[s]]
                    if a < len(A): cl.append(A[a])
                    if b < len(B): cl.append(B[b])
                    clauses.append(cl)
        return C

    nodes = [[lit] for lit in lits]
    while len(nodes) > 1:
        nxt = []
        for i in range(0, len(nodes), 2):
            if i + 1 < len(nodes):
                nxt.append(merge(nodes[i], nodes[i + 1]))
            else:
                nxt.append(nodes[i])
        nodes = nxt
    return nodes[0]

def find_h_violation(terms, x_vars):
    ell = len(terms)
    if ell > 14:
        return None
    pt_info = []
    for col in range(3):
        by_p = defaultdict(list)
        for idx, (ti, wi) in enumerate(terms):
            by_p[TRIPLES[ti][col]].append((idx, wi))
        for p, lst in by_p.items():
            ms = [0, 0, 0]
            for idx, wi in lst:
                ms[wi] |= (1 << idx)
            pt_info.append((col, p, ms[0], ms[1], ms[2]))

    w_masks = [0, 0, 0]
    for idx, (_, wi) in enumerate(terms):
        w_masks[wi] |= (1 << idx)

    full_mask = (1 << ell) - 1
    best_om = None
    best_sz = 999
    m0s = [x[2] for x in pt_info]
    m1s = [x[3] for x in pt_info]
    m2s = [x[4] for x in pt_info]
    npts = len(pt_info)
    wm0, wm1, wm2 = w_masks
    for C in range(1, full_mask):
        rk_C = (1 if (C & wm0) else 0) + (1 if (C & wm1) else 0) + (1 if (C & wm2) else 0)
        if rk_C > 2: rk_C = 2
        sz_C = C.bit_count()
        need = 2 * sz_C + 3 * rk_C
        s = 0
        for j in range(npts):
            r = (1 if (C & m0s[j]) else 0) + (1 if (C & m1s[j]) else 0) + (1 if (C & m2s[j]) else 0)
            if r > 2: r = 2
            s += r
        if 2 * s < need:
            om_sz = ell - sz_C
            if 2 - rk_C <= 1 and om_sz < best_sz:
                best_sz = om_sz
                best_om = full_mask ^ C
                if best_sz <= 4:
                    break
    if best_om is None:
        return None

    om_idxs = [i for i in range(ell) if (best_om >> i) & 1]
    om_set = {terms[i] for i in om_idxs}
    C_mask = full_mask ^ best_om
    D_om = 0
    B_H = set()
    for col, p, m0, m1, m2 in pt_info:
        v_ws = {w for w, m in enumerate((m0, m1, m2)) if m & best_om}
        w_ws = {w for w, m in enumerate((m0, m1, m2)) if m & C_mask}
        rk_V = min(2, len(v_ws))
        rk_W = min(2, len(w_ws))
        rk_VW = min(2, len(v_ws | w_ws))
        D_c = rk_VW - rk_W
        D_om += D_c
        if D_c == 0:
            continue
        if D_c == 2:
            for ti, wi, L in POINT_INC[(col, p)]:
                if (ti, wi) not in om_set:
                    B_H.add((ti, wi))
        elif D_c == 1:
            if rk_V == 2:
                w_only = next(iter(w_ws))
                for ti, wi, L in POINT_INC[(col, p)]:
                    if (ti, wi) not in om_set and wi != w_only:
                        B_H.add((ti, wi))
            else:
                v_only = next(iter(v_ws))
                w_allow = next(iter(w_ws)) if rk_W == 1 else (v_only + 1) % 3
                for ti, wi, L in POINT_INC[(col, p)]:
                    if (ti, wi) not in om_set and wi != w_allow:
                        B_H.add((ti, wi))

    if 2 * D_om > 2 * len(om_idxs) + 3:
        return [-x_vars[ti][wi] for ti, wi in om_set] + [x_vars[ti][wi] for ti, wi in B_H]
    return None

def extract_cegar_clauses(terms, res, x_vars):
    ell = len(terms)
    clauses = []

    h_cl = find_h_violation(terms, x_vars)
    if h_cl is not None:
        return [h_cl], 'H'

    A_rows = [
        sum((VECS[wi][0] << i) for i, (_, wi) in enumerate(terms)),
        sum((VECS[wi][1] << i) for i, (_, wi) in enumerate(terms)),
    ]
    AG_rows = []
    for row_idx in (0, 1):
        for bit in (0, 1, 2):
            m = 0
            for i, (ti, wi) in enumerate(terms):
                if VECS[wi][row_idx] and ((TRIPLE_ETA[ti] >> bit) & 1):
                    m |= (1 << i)
            AG_rows.append(m)

    if res['e'] > 2:
        mb = res['M_basis']
        extras = []
        if len(mb) <= 8:
            for mask in range(1, 1 << len(mb)):
                vec = 0
                for b_i in range(len(mb)):
                    if (mask >> b_i) & 1:
                        vec ^= mb[b_i]
                if not gf2_in_span(vec, A_rows):
                    extras.append(vec)
        else:
            extras = [v for v in mb if not gf2_in_span(v, A_rows)]
        extras.sort(key=popcount)
        for mu in extras[:5]:
            S_idxs = [i for i in range(ell) if (mu >> i) & 1]
            if len({terms[i][1] for i in S_idxs}) < 3:
                continue
            S_set = {terms[i] for i in S_idxs}
            T_set = set(terms)
            B = set()
            ok = True
            for col in range(3):
                by_p_S = defaultdict(list)
                by_p_Z = defaultdict(list)
                for i in range(ell):
                    p = TRIPLES[terms[i][0]][col]
                    if (mu >> i) & 1:
                        by_p_S[p].append(i)
                    else:
                        by_p_Z[p].append(i)
                for p, idxs in by_p_S.items():
                    ws = {terms[i][1] for i in idxs}
                    z_ws = {terms[i][1] for i in by_p_Z[p]}
                    cands = [
                        (a0, a1) for a0, a1 in VECS
                        if all((a0 * VECS[w][0] + a1 * VECS[w][1]) % 2 == 1 for w in ws)
                        and all((a0 * VECS[w][0] + a1 * VECS[w][1]) % 2 == 0 for w in z_ws)
                    ]
                    if not cands:
                        ok = False; break
                    best_Bc = None
                    for a0, a1 in cands:
                        Bc = {(ti, wi) for ti, wi, L in POINT_INC[(col, p)] if (ti, wi) not in S_set and (a0 * VECS[wi][0] + a1 * VECS[wi][1]) % 2 == 1}
                        assert not (Bc & T_set)
                        if best_Bc is None or len(Bc) < len(best_Bc):
                            best_Bc = Bc
                    B |= best_Bc
                if not ok:
                    break
            if ok:
                assert not (B & T_set)
                clauses.append([-x_vars[ti][wi] for ti, wi in S_set] + [x_vars[ti][wi] for ti, wi in B])
                return clauses, 'M'

    if res['e'] == 2 and res['etilde'] > 6:
        mtb = res['Mt_basis']
        extras = []
        if len(mtb) <= 10:
            for mask in range(1, 1 << len(mtb)):
                vec = 0
                for b_i in range(len(mtb)):
                    if (mask >> b_i) & 1:
                        vec ^= mtb[b_i]
                if not gf2_in_span(vec, AG_rows):
                    extras.append(vec)
        else:
            extras = [v for v in mtb if not gf2_in_span(v, AG_rows)]
        extras.sort(key=popcount)
        T_set = set(terms)
        for om in extras:
            S_idxs = [i for i in range(ell) if (om >> i) & 1]
            k = len(S_idxs)
            all1_S = (1 << k) - 1
            ag_S = []
            for row in AG_rows:
                m = 0
                for pos, idx in enumerate(S_idxs):
                    if (row >> idx) & 1:
                        m |= (1 << pos)
                if m:
                    ag_S.append(m)
            if gf2_in_span(all1_S, ag_S):
                continue
            S_set = {terms[i] for i in S_idxs}
            B = set()
            ok = True
            for col in range(3):
                by_p_S = defaultdict(list)
                by_p_Z = defaultdict(list)
                for i in range(ell):
                    p = TRIPLES[terms[i][0]][col]
                    if (om >> i) & 1:
                        by_p_S[p].append(i)
                    else:
                        by_p_Z[p].append(i)
                for p, idxs in by_p_S.items():
                    etas = POINT_LINES[p]
                    ws = {terms[i][1] for i in idxs}
                    s_cells = {etas.index(TRIPLE_ETA[terms[i][0]]) * 3 + terms[i][1] for i in idxs}
                    z_cells = {etas.index(TRIPLE_ETA[terms[i][0]]) * 3 + terms[i][1] for i in by_p_Z[p]}
                    if s_cells & z_cells:
                        ok = False; break
                    mat_pool = RANK1_FOR_W[next(iter(ws))] if len(ws) == 1 else MAT_MASKS
                    cands = [
                        mm for mm in mat_pool
                        if all((mm >> cell) & 1 for cell in s_cells)
                        and all(not ((mm >> cell) & 1) for cell in z_cells)
                    ]
                    if not cands:
                        ok = False; break
                    best_Bc = None
                    for mm in cands:
                        Bc = {(ti, wi) for ti, wi, L in POINT_INC[(col, p)] if (ti, wi) not in S_set and ((mm >> (L * 3 + wi)) & 1)}
                        assert not (Bc & T_set)
                        if best_Bc is None or len(Bc) < len(best_Bc):
                            best_Bc = Bc
                    B |= best_Bc
                if not ok:
                    break
            if ok:
                assert not (B & T_set)
                clauses.append([-x_vars[ti][wi] for ti, wi in S_set] + [x_vars[ti][wi] for ti, wi in B])
                return clauses, 'Mt'

    return [[-x_vars[ti][wi] for ti, wi in terms]], 'FB'

def build_sat(ell, D_target, break_sym=True, use_thm3=True):
    next_var = 1
    def new_var():
        nonlocal next_var
        v = next_var
        next_var += 1
        return v

    x = [[new_var() for _ in range(3)] for _ in range(42)]
    clauses = []

    # Theorem 2: no triple appears with all 3 weights
    for ti in range(42):
        clauses.append([-x[ti][0], -x[ti][1], -x[ti][2]])

    r1_vars = []
    r2_vars = []
    r_by_col = [[], [], []]
    u_by_w = [[], [], []]

    # Store iso[col][ti][w] variables for Theorem 3
    iso_vars = [[[None for _ in range(3)] for _ in range(42)] for _ in range(3)]

    for col in range(3):
        for p in range(1, 8):
            etas = POINT_LINES[p]
            by_line = [[], [], []]
            for ti, tr in enumerate(TRIPLES):
                if tr[col] == p:
                    L = etas.index(TRIPLE_ETA[ti])
                    by_line[L].append(ti)

            b = [[new_var() for _ in range(3)] for _ in range(3)]
            for L in range(3):
                for w in range(3):
                    t0, t1 = by_line[L]
                    clauses.append([-x[t0][w], b[L][w]])
                    clauses.append([-x[t1][w], b[L][w]])
                    clauses.append([-b[L][w], x[t0][w], x[t1][w]])

            u = [new_var() for _ in range(3)]
            for w in range(3):
                for L in range(3):
                    clauses.append([-b[L][w], u[w]])
                clauses.append([-u[w], b[0][w], b[1][w], b[2][w]])
                u_by_w[w].append(u[w])

            lv = [new_var() for _ in range(3)]
            for L in range(3):
                for w in range(3):
                    clauses.append([-b[L][w], lv[L]])
                clauses.append([-lv[L], b[L][0], b[L][1], b[L][2]])

            r1 = new_var()
            for w in range(3):
                clauses.append([-u[w], r1])
            clauses.append([-r1, u[0], u[1], u[2]])

            r2 = new_var()
            clauses.append([-r2, u[0], u[1]])
            clauses.append([-r2, u[0], u[2]])
            clauses.append([-r2, u[1], u[2]])
            clauses.append([-u[0], -u[1], r2])
            clauses.append([-u[0], -u[2], r2])
            clauses.append([-u[1], -u[2], r2])

            # Local dim(Ntilde_c) == 2 * r_c
            clauses.append([-r1, r2, lv[0], lv[1]])
            clauses.append([-r1, r2, lv[0], lv[2]])
            clauses.append([-r1, r2, lv[1], lv[2]])
            for nz in NONZERO_HYPERPLANES:
                clauses.append([-r2] + [b[L][w] for L, w in nz])

            # Theorem 3: iso[col][ti][w] forced True whenever e_{(ti,w)} in Ntilde_{(col,p)}
            if use_thm3:
                for L in range(3):
                    t0, t1 = by_line[L]
                    other_Ls = [L2 for L2 in range(3) if L2 != L]
                    for ti, t_opp in ((t0, t1), (t1, t0)):
                        for w in range(3):
                            iso = new_var()
                            iso_vars[col][ti][w] = iso
                            # r_c == 1 case: not r2 and not x[t_opp][w] and at least one other line empty => iso
                            for L2 in other_Ls:
                                clauses.append([-x[ti][w], x[t_opp][w], r2, b[L2][w], iso])
                            # r_c == 2 case: r2 and not x[t_opp][w] and some hyperplane has all other cells empty => iso
                            for other_cells in HYPERPLANES_FOR_CELL[(L, w)]:
                                clauses.append([-x[ti][w], x[t_opp][w], -r2] + [b[L2][w2] for L2, w2 in other_cells] + [iso])

            r1_vars.append(r1)
            r2_vars.append(r2)
            r_by_col[col].extend([r1, r2])

    if use_thm3:
        for ti in range(42):
            for w in range(3):
                clauses.append([-x[ti][w], -iso_vars[0][ti][w], -iso_vars[1][ti][w], -iso_vars[2][ti][w]])

    # Global cardinality: sum x == ell
    all_x = [x[ti][w] for ti in range(42) for w in range(3)]
    enc_ell = CardEnc.equals(lits=all_x, bound=ell, top_id=next_var - 1, encoding=EncType.totalizer)
    next_var = max(next_var, enc_ell.nv + 1)
    clauses.extend(enc_ell.clauses)

    # Global cardinality: sum (r1 + r2) == D_target
    all_r = r1_vars + r2_vars
    enc_D = CardEnc.equals(lits=all_r, bound=D_target, top_id=next_var - 1, encoding=EncType.totalizer)
    next_var = max(next_var, enc_D.nv + 1)
    clauses.extend(enc_D.clauses)

    # Exact bidirectional per-color counters for D_col <= ell // 2 and symmetry D_0 >= D_1 >= D_2
    col_u = []
    max_Dcol = ell // 2
    for col in range(3):
        u_col = build_exact_unary_counter(r_by_col[col], max_Dcol + 1, new_var, clauses)
        if len(u_col) > max_Dcol:
            clauses.append([-u_col[max_Dcol]])
        col_u.append(u_col[:max_Dcol])

    if break_sym:
        for k in range(max_Dcol):
            clauses.append([-col_u[1][k], col_u[0][k]])
            clauses.append([-col_u[2][k], col_u[1][k]])

    # Exact bidirectional per-weight counters for k_w and p_w
    # Single-weight (H): for D = ell + 3, k_w >= 1 => p_w >= k_w + 2
    diff_need = (2 * (D_target - ell) - 3 + 1) // 2
    assert diff_need == 2

    kw_u = []
    for w in range(3):
        w_lits = [x[ti][w] for ti in range(42)]
        ku = build_exact_unary_counter(w_lits, ell, new_var, clauses)
        pu = build_exact_unary_counter(u_by_w[w], 21, new_var, clauses)
        kw_u.append(ku)
        for j in range(len(ku)):
            t_idx = j + diff_need
            if t_idx < len(pu):
                clauses.append([-ku[j], pu[t_idx]])
            else:
                clauses.append([-ku[j]])

    if break_sym:
        for k in range(ell):
            clauses.append([-kw_u[1][k], kw_u[0][k]])
            clauses.append([-kw_u[2][k], kw_u[1][k]])
        # k_1 >= 1 (at least 2 weights used globally)
        clauses.append([kw_u[1][0]])
    else:
        clauses.append([kw_u[0][0], kw_u[1][0]])
        clauses.append([kw_u[0][0], kw_u[2][0]])
        clauses.append([kw_u[1][0], kw_u[2][0]])

    return clauses, x, next_var - 1

def verify_f1_satisfies_formula():
    """Positive sanity check: verify the known F1 core (ell=17, D=20, x=0, sigma=0)
    satisfies ALL clauses of build_sat(17, 20, break_sym=False, use_thm3=True)!"""
    # F1 from fable-dichte.md §5 and chatgpt-fano-g1-f2.md line 210:
    T1 = [(a, b, a ^ b) for a in (1, 2, 3) for b in (5, 6, 7)]
    f = lambda v: v ^ (3 if v & 4 else 0)
    T2 = [tuple(map(f, t)) for t in T1]
    # Glued at T1[1] == T2[0] = (1, 6, 7)!
    assert T1[1] == T2[0]
    # Weight assignment: T1 \ {shared} -> w=0 ((1,0)), T2 \ {shared} -> w=1 ((0,1)), shared -> w=2 ((1,1))
    terms = []
    for t in T1:
        if t == T1[1]:
            terms.append((TRIPLE_TO_IDX[t], 2))
        else:
            terms.append((TRIPLE_TO_IDX[t], 0))
    for t in T2:
        if t != T2[0]:
            terms.append((TRIPLE_TO_IDX[t], 1))
    assert len(terms) == 17 and len(set(terms)) == 17
    res = analyze_model(terms)
    print('F1 direct analyze:', {k: res[k] for k in ('ell','D','Dtilde','e','etilde','x','sigma_formal')}, flush=True)
    assert res['ell'] == 17 and res['D'] == 20 and res['Dtilde'] == 40 and res['e'] == 2 and res['etilde'] == 6 and res['x'] == 0
    clauses, x, nv = build_sat(17, 20, break_sym=False, use_thm3=True)
    assump = []
    tset = set(terms)
    for ti in range(42):
        for w in range(3):
            assump.append(x[ti][w] if (ti, w) in tset else -x[ti][w])
    with Solver(name='cadical195', bootstrap_with=clauses) as s:
        ok = s.solve(assumptions=assump)
        print('F1 satisfies ALL SAT v3 clauses (break_sym=False):', ok, flush=True)
        assert ok

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'test_f1':
        verify_f1_satisfies_formula()
        sys.exit(0)
    ell = int(sys.argv[1])
    D_target = int(sys.argv[2])
    max_iters = int(sys.argv[3]) if len(sys.argv) > 3 else 5000
    t0 = time.time()
    clauses, x, nv = build_sat(ell, D_target, break_sym=True, use_thm3=True)
    print(f'CEGAR-SAT v3 ell={ell}, D={D_target}: vars={nv}, init_clauses={len(clauses)} ({time.time()-t0:.2f}s)', flush=True)
    counts = defaultdict(int)
    min_x = 999
    with Solver(name='cadical195', bootstrap_with=clauses) as solver:
        for it in range(1, max_iters + 1):
            sat = solver.solve()
            if not sat:
                print(f'*** PROVEN UNSAT *** after {it-1} iters {dict(counts)}, min_x={min_x}, time={time.time()-t0:.2f}s', flush=True)
                break
            model = solver.get_model()
            mset = set(v for v in model if v > 0)
            terms = [(ti, wi) for ti in range(42) for wi in range(3) if x[ti][wi] in mset]
            res = analyze_model(terms)
            if res['e'] == 2 and res['x'] < min_x:
                min_x = res['x']
            if res['e'] == 2 and res['x'] == 0 and res['sigma_formal'] == 0:
                print(f'*** FOUND HIT AT ITER {it} ({time.time()-t0:.2f}s)! ***', flush=True)
                print('stats:', {k: res[k] for k in ('ell','D','Dtilde','e','etilde','x','sigma_formal')}, flush=True)
                print('terms:', [(TRIPLES[ti], wi+1) for ti, wi in terms], flush=True)
                break
            new_cls, kind = extract_cegar_clauses(terms, res, x)
            counts[kind] += 1
            for cl in new_cls:
                assert not any((lit in mset) if lit > 0 else ((-lit) not in mset) for lit in cl), "Clause failed to block model!"
                solver.add_clause(cl)
            if it <= 15 or it % 100 == 0:
                print(f'iter {it} ({time.time()-t0:.2f}s): e={res["e"]} et={res["etilde"]} x={res["x"]} kind={kind} len={[len(c) for c in new_cls]} counts={dict(counts)}', flush=True)
        else:
            print(f'Reached max_iters={max_iters} ({time.time()-t0:.2f}s), min_x={min_x}, counts={dict(counts)}', flush=True)
