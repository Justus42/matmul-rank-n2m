#!/usr/bin/env python3
"""Search Model 2 (Delta=1 extra local fan relation) via Theorem 4 reduction:
Find (ell=14, D0=16, e0=2, x0=0) Model-1 cores, and test EVERY possible extra local fan relation
n* in F2^{Omega_c} \ N_c^0 at any colored point c with d_c >= 2*r_c^0 + 2!
"""
import time, sys
from collections import defaultdict
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
sys.path.insert(0, '/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/c73c85e2-06d7-47bc-a021-012deddf8561/scratch')
from sat_cegar3 import (
    TRIPLES, TRIPLE_ETA, POINT_LINES, POINT_INC, VECS, NONZERO_HYPERPLANES,
    HYPERPLANES_FOR_CELL, build_exact_unary_counter, analyze_model,
    extract_cegar_clauses, gf2_rref, gf2_nullspace, popcount
)

def build_sat_d0(ell, D0, require_room_for_delta=1, use_thm3=True, break_sym=True):
    """Build SAT for Model-1 core with (ell, D0, Dtilde0=2*D0), plus optional constraint
    that at least one colored point has d_c >= 2*r_c + 2 (necessary for Delta >= 1 with no zero-weight terms)."""
    next_var = 1
    def new_var():
        nonlocal next_var
        v = next_var
        next_var += 1
        return v

    x = [[new_var() for _ in range(3)] for _ in range(42)]
    clauses = []

    # Theorem 2 (still holds for Delta=1!)
    for ti in range(42):
        clauses.append([-x[ti][0], -x[ti][1], -x[ti][2]])

    r1_vars = []
    r2_vars = []
    r_by_col = [[], [], []]
    u_by_w = [[], [], []]
    iso_vars = [[[None for _ in range(3)] for _ in range(42)] for _ in range(3)]
    has_room_vars = []

    for col in range(3):
        for p in range(1, 8):
            etas = POINT_LINES[p]
            by_line = [[], [], []]
            pt_x_lits = []
            for ti, tr in enumerate(TRIPLES):
                if tr[col] == p:
                    L = etas.index(TRIPLE_ETA[ti])
                    by_line[L].append(ti)
                    for w in range(3):
                        pt_x_lits.append(x[ti][w])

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

            clauses.append([-r1, r2, lv[0], lv[1]])
            clauses.append([-r1, r2, lv[0], lv[2]])
            clauses.append([-r1, r2, lv[1], lv[2]])
            for nz in NONZERO_HYPERPLANES:
                clauses.append([-r2] + [b[L][w] for L, w in nz])

            if use_thm3:
                for L in range(3):
                    t0, t1 = by_line[L]
                    other_Ls = [L2 for L2 in range(3) if L2 != L]
                    for ti, t_opp in ((t0, t1), (t1, t0)):
                        for w in range(3):
                            iso = new_var()
                            iso_vars[col][ti][w] = iso
                            for L2 in other_Ls:
                                clauses.append([-x[ti][w], x[t_opp][w], r2, b[L2][w], iso])
                            for other_cells in HYPERPLANES_FOR_CELL[(L, w)]:
                                clauses.append([-x[ti][w], x[t_opp][w], -r2] + [b[L2][w2] for L2, w2 in other_cells] + [iso])

            if require_room_for_delta > 0:
                # d_c >= 2*r_c + 2:
                # If r_c == 1 (r1 and !r2): d_c >= 4
                # If r_c == 2 (r2): d_c >= 6
                # (r_c == 0 implies d_c == 0, impossible to have d_c >= 2!)
                du = build_exact_unary_counter(pt_x_lits, 6, new_var, clauses)
                room = new_var()
                # room => r1 (must have terms!)
                clauses.append([-room, r1])
                # room and !r2 => d_c >= 4 (du[3])
                clauses.append([-room, r2, du[3]])
                # room and r2 => d_c >= 6 (du[5])
                clauses.append([-room, -r2, du[5]])
                has_room_vars.append(room)

            r1_vars.append(r1)
            r2_vars.append(r2)
            r_by_col[col].extend([r1, r2])

    if use_thm3:
        for ti in range(42):
            for w in range(3):
                clauses.append([-x[ti][w], -iso_vars[0][ti][w], -iso_vars[1][ti][w], -iso_vars[2][ti][w]])

    if require_room_for_delta > 0:
        clauses.append(has_room_vars)

    all_x = [x[ti][w] for ti in range(42) for w in range(3)]
    enc_ell = CardEnc.equals(lits=all_x, bound=ell, top_id=next_var - 1, encoding=EncType.totalizer)
    next_var = max(next_var, enc_ell.nv + 1)
    clauses.extend(enc_ell.clauses)

    all_r = r1_vars + r2_vars
    enc_D = CardEnc.equals(lits=all_r, bound=D0, top_id=next_var - 1, encoding=EncType.totalizer)
    next_var = max(next_var, enc_D.nv + 1)
    clauses.extend(enc_D.clauses)

    # Per-color D0_col <= ell // 2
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

    # Single-weight (H) in FULL core (D=17):
    # Note: in FULL core with D=17, for C = S_w, D(Omega') = 17 - sum_c rk(N_c|_C) >= 17 - (p_w + Delta)!
    # Wait: if Delta = 1, removing S_w reduces dim N_c by at most u_{c,w} + 1 at c*, so sum_c drop <= p_w + 1!
    # Therefore 2*(17 - (p_w + 1)) <= 2*(14 - k_w) + 3 => 32 - 2*p_w <= 31 - 2*k_w => p_w >= k_w + 1!
    kw_u = []
    for w in range(3):
        w_lits = [x[ti][w] for ti in range(42)]
        ku = build_exact_unary_counter(w_lits, ell, new_var, clauses)
        pu = build_exact_unary_counter(u_by_w[w], 21, new_var, clauses)
        kw_u.append(ku)
        # p_w >= k_w + 1 when k_w >= 1
        for j in range(len(ku)):
            t_idx = j + 1
            if t_idx < len(pu):
                clauses.append([-ku[j], pu[t_idx]])
            else:
                clauses.append([-ku[j]])

    if break_sym:
        for k in range(ell):
            clauses.append([-kw_u[1][k], kw_u[0][k]])
            clauses.append([-kw_u[2][k], kw_u[1][k]])
        clauses.append([kw_u[1][0]])
    else:
        clauses.append([kw_u[0][0], kw_u[1][0]])
        clauses.append([kw_u[0][0], kw_u[2][0]])
        clauses.append([kw_u[1][0], kw_u[2][0]])

    return clauses, x, next_var - 1

def try_extend_delta1(terms):
    """Given an (ell=14, D0=16, e0=2, x0=0) core, test EVERY possible extra local fan relation n*
    at every colored point c with d_c >= 2*r_c + 2!"""
    ell = len(terms)
    W0 = [VECS[wi][0] for _, wi in terms]
    W1 = [VECS[wi][1] for _, wi in terms]
    # Precompute base local codes
    base_Nc = {}
    base_Ntc = {}
    for col in range(3):
        by_p = defaultdict(list)
        for idx, (ti, wi) in enumerate(terms):
            by_p[TRIPLES[ti][col]].append(idx)
        for p, ids in by_p.items():
            k = len(ids)
            w_rows = []
            for row in (W0, W1):
                m = sum((1 << pos) for pos, idx in enumerate(ids) if row[idx])
                if m: w_rows.append(m)
            nc_b, _ = gf2_rref(w_rows, k)
            etas = POINT_LINES[p]
            nt_rows = []
            for nmask in nc_b:
                m1 = m2 = 0
                for pos, idx in enumerate(ids):
                    if (nmask >> pos) & 1:
                        eta = TRIPLE_ETA[terms[idx][0]]
                        if eta == etas[0]: m1 |= (1 << pos)
                        elif eta == etas[1]: m2 |= (1 << pos)
                        else: m1 |= (1 << pos); m2 |= (1 << pos)
                if m1: nt_rows.append(m1)
                if m2: nt_rows.append(m2)
            nt_b, _ = gf2_rref(nt_rows, k)
            base_Nc[(col, p)] = (ids, nc_b)
            base_Ntc[(col, p)] = (ids, nt_b)

    for (col, p), (ids, nc_b) in base_Nc.items():
        k = len(ids)
        rc = len(nc_b)
        if k < 2 * rc + 2:
            continue
        etas = POINT_LINES[p]
        nt_b = base_Ntc[(col, p)][1]
        # Try every nonzero n* in F2^k not in span(nc_b)
        # Note k <= 12 (usually 4..8)
        if k > 12:
            continue
        for nstar in range(1, 1 << k):
            # check rank increase in Nc
            nc2, _ = gf2_rref(nc_b + [nstar], k)
            if len(nc2) != rc + 1:
                continue
            # check dim Ntilde increases by 2!
            m1 = m2 = 0
            for pos, idx in enumerate(ids):
                if (nstar >> pos) & 1:
                    eta = TRIPLE_ETA[terms[idx][0]]
                    if eta == etas[0]: m1 |= (1 << pos)
                    elif eta == etas[1]: m2 |= (1 << pos)
                    else: m1 |= (1 << pos); m2 |= (1 << pos)
            nt2, _ = gf2_rref(nt_b + ([m1] if m1 else []) + ([m2] if m2 else []), k)
            if len(nt2) != 2 * (rc + 1):
                continue
            # Compute global e and etilde!
            M_checks = []
            Mt_checks = []
            for key, (k_ids, k_nc) in base_Nc.items():
                use_nc = nc2 if key == (col, p) else k_nc
                use_nt = nt2 if key == (col, p) else base_Ntc[key][1]
                kk = len(k_ids)
                for h_s in gf2_nullspace(use_nc, kk):
                    M_checks.append(sum((1 << k_ids[pos]) for pos in range(kk) if (h_s >> pos) & 1))
                for h_s in gf2_nullspace(use_nt, kk):
                    Mt_checks.append(sum((1 << k_ids[pos]) for pos in range(kk) if (h_s >> pos) & 1))
            e_new = len(gf2_nullspace(M_checks, ell))
            et_new = len(gf2_nullspace(Mt_checks, ell))
            if e_new == 2 and et_new == 6:
                return ((col, p), ids, nstar)
    return None

def extract_mt_only_cegar(terms, res, x_vars):
    """Exact M / Mtilde CEGAR without assuming D = ell + 3."""
    from sat_cegar3 import gf2_in_span, MAT_MASKS, RANK1_FOR_W
    ell = len(terms)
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
    T_set = set(terms)
    if res['e'] > 2:
        mb = res['M_basis']
        extras = []
        if len(mb) <= 8:
            for mask in range(1, 1 << len(mb)):
                vec = 0
                for b_i in range(len(mb)):
                    if (mask >> b_i) & 1: vec ^= mb[b_i]
                if not gf2_in_span(vec, A_rows): extras.append(vec)
        else:
            extras = [v for v in mb if not gf2_in_span(v, A_rows)]
        extras.sort(key=popcount)
        for mu in extras[:5]:
            S_idxs = [i for i in range(ell) if (mu >> i) & 1]
            if len({terms[i][1] for i in S_idxs}) < 3: continue
            S_set = {terms[i] for i in S_idxs}
            B = set(); ok = True
            for col in range(3):
                by_p_S = defaultdict(list); by_p_Z = defaultdict(list)
                for i in range(ell):
                    p = TRIPLES[terms[i][0]][col]
                    (by_p_S if (mu >> i) & 1 else by_p_Z)[p].append(i)
                for p, idxs in by_p_S.items():
                    ws = {terms[i][1] for i in idxs}
                    z_ws = {terms[i][1] for i in by_p_Z[p]}
                    cands = [(a0, a1) for a0, a1 in VECS if all((a0*VECS[w][0]+a1*VECS[w][1])%2==1 for w in ws) and all((a0*VECS[w][0]+a1*VECS[w][1])%2==0 for w in z_ws)]
                    if not cands: ok = False; break
                    best_Bc = min(({(ti, wi) for ti, wi, L in POINT_INC[(col, p)] if (ti, wi) not in S_set and (a0*VECS[wi][0]+a1*VECS[wi][1])%2==1} for a0, a1 in cands), key=len)
                    B |= best_Bc
                if not ok: break
            if ok:
                return [[-x_vars[ti][wi] for ti, wi in S_set] + [x_vars[ti][wi] for ti, wi in B]], 'M'
    if res['e'] == 2 and res['etilde'] > 6:
        mtb = res['Mt_basis']
        extras = []
        if len(mtb) <= 10:
            for mask in range(1, 1 << len(mtb)):
                vec = 0
                for b_i in range(len(mtb)):
                    if (mask >> b_i) & 1: vec ^= mtb[b_i]
                if not gf2_in_span(vec, AG_rows): extras.append(vec)
        else:
            extras = [v for v in mtb if not gf2_in_span(v, AG_rows)]
        extras.sort(key=popcount)
        for om in extras:
            S_idxs = [i for i in range(ell) if (om >> i) & 1]
            k = len(S_idxs); all1_S = (1 << k) - 1
            ag_S = [sum((1 << pos) for pos, idx in enumerate(S_idxs) if (row >> idx) & 1) for row in AG_rows]
            if gf2_in_span(all1_S, [m for m in ag_S if m]): continue
            S_set = {terms[i] for i in S_idxs}
            B = set(); ok = True
            for col in range(3):
                by_p_S = defaultdict(list); by_p_Z = defaultdict(list)
                for i in range(ell):
                    p = TRIPLES[terms[i][0]][col]
                    (by_p_S if (om >> i) & 1 else by_p_Z)[p].append(i)
                for p, idxs in by_p_S.items():
                    etas = POINT_LINES[p]; ws = {terms[i][1] for i in idxs}
                    s_cells = {etas.index(TRIPLE_ETA[terms[i][0]]) * 3 + terms[i][1] for i in idxs}
                    z_cells = {etas.index(TRIPLE_ETA[terms[i][0]]) * 3 + terms[i][1] for i in by_p_Z[p]}
                    if s_cells & z_cells: ok = False; break
                    mat_pool = RANK1_FOR_W[next(iter(ws))] if len(ws) == 1 else MAT_MASKS
                    cands = [mm for mm in mat_pool if all((mm >> c) & 1 for c in s_cells) and all(not ((mm >> c) & 1) for c in z_cells)]
                    if not cands: ok = False; break
                    best_Bc = min(({(ti, wi) for ti, wi, L in POINT_INC[(col, p)] if (ti, wi) not in S_set and ((mm >> (L*3+wi)) & 1)} for mm in cands), key=len)
                    B |= best_Bc
                if not ok: break
            if ok:
                return [[-x_vars[ti][wi] for ti, wi in S_set] + [x_vars[ti][wi] for ti, wi in B]], 'Mt'
    return [[-x_vars[ti][wi] for ti, wi in terms]], 'FB'

if __name__ == '__main__':
    max_iters = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    t0 = time.time()
    clauses, x, nv = build_sat_d0(14, 16, require_room_for_delta=1, use_thm3=True, break_sym=True)
    print(f'Model-2 (Delta=1, D0=16) SAT: vars={nv}, clauses={len(clauses)} ({time.time()-t0:.2f}s)', flush=True)
    x0_found = 0
    hits = 0
    counts = defaultdict(int)
    with Solver(name='cadical195', bootstrap_with=clauses) as solver:
        for it in range(1, max_iters + 1):
            if not solver.solve():
                print(f'*** PROVEN EXHAUSTED *** after {it-1} iters, x0_found={x0_found}, hits={hits}, counts={dict(counts)}, time={time.time()-t0:.2f}s', flush=True)
                break
            mset = set(v for v in solver.get_model() if v > 0)
            terms = [(ti, wi) for ti in range(42) for wi in range(3) if x[ti][wi] in mset]
            res = analyze_model(terms)
            if res['e'] == 2 and res['x'] == 0:
                x0_found += 1
                ext = try_extend_delta1(terms)
                if ext is not None:
                    hits += 1
                    print(f'*** MODEL-2 DELTA=1 HIT AT ITER {it} ({time.time()-t0:.2f}s)! ***', flush=True)
                    print('terms:', [(TRIPLES[ti], wi+1) for ti, wi in terms], flush=True)
                    print('extra:', ext, flush=True)
                    break
                if x0_found <= 10 or x0_found % 50 == 0:
                    print(f'  x0_core #{x0_found} at iter {it} ({time.time()-t0:.2f}s): no Delta=1 extension', flush=True)
                solver.add_clause([-x[ti][wi] for ti, wi in terms])
                counts['x0_noext'] += 1
            else:
                new_cls, kind = extract_mt_only_cegar(terms, res, x)
                counts[kind] += 1
                for cl in new_cls:
                    assert not any((lit in mset) if lit > 0 else ((-lit) not in mset) for lit in cl)
                    solver.add_clause(cl)
            if it <= 10 or it % 200 == 0:
                print(f'iter {it} ({time.time()-t0:.2f}s): e={res["e"]} et={res["etilde"]} x={res["x"]} x0={x0_found} counts={dict(counts)}', flush=True)
        else:
            print(f'Reached max_iters={max_iters} ({time.time()-t0:.2f}s), x0_found={x0_found}, hits={hits}, counts={dict(counts)}', flush=True)
