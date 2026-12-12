#!/usr/bin/env python3
"""1. Independent solver cross-check (Glucose 4.2) for Model 1 (14,17) and Model 2 Delta=1 (14,16).
2. Extract clean representatives of all 3 Model-1 (x=1, H-pass) orbits.
3. Probe Model 2 Delta=2 (ell=14, D0=15, x0=0) via Theorem 4 reduction."""
import sys, time, json
from collections import defaultdict
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
sys.path.insert(0, '/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/c73c85e2-06d7-47bc-a021-012deddf8561/scratch')
from sat_cegar3 import (
    build_sat, analyze_model, TRIPLES, TRIPLE_ETA, POINT_LINES, VECS,
    NONZERO_HYPERPLANES, HYPERPLANES_FOR_CELL, build_exact_unary_counter, popcount
)
from search_model2_d16 import build_sat_d0, extract_mt_only_cegar

# 1. Cross-check Model 2 Delta=1 UNSAT with Glucose 4.2
t0 = time.time()
c16, x16, nv16 = build_sat_d0(14, 16, require_room_for_delta=1, use_thm3=True, break_sym=True)
with Solver(name='g42', bootstrap_with=c16) as s:
    sat16 = s.solve()
print(f'[Glucose 4.2] Model-2 Delta=1 (14,16): SAT={sat16} ({time.time()-t0:.2f}s)', flush=True)
assert not sat16

# 2. Cross-check Model 1 (14,17) pure enumeration with Glucose 4.2
t0 = time.time()
c17, x17, nv17 = build_sat(14, 17, break_sym=True, use_thm3=True)
n17 = 0
with Solver(name='g42', bootstrap_with=c17) as s:
    while s.solve():
        mset = set(v for v in s.get_model() if v > 0)
        terms = [(ti, wi) for ti in range(42) for wi in range(3) if x17[ti][wi] in mset]
        res = analyze_model(terms)
        assert res['e'] == 2 and res['etilde'] == 7 and res['x'] == 1
        n17 += 1
        s.add_clause([-x17[ti][wi] for ti, wi in terms])
print(f'[Glucose 4.2] Model-1 (14,17) pure enum: total={n17}, all (e=2,et=7,x=1) ({time.time()-t0:.2f}s)', flush=True)
assert n17 == 588

# 3. Probe Model 2 Delta=2 (ell=14, D0=15, k0=0, all (t,w) distinct, at most 2 weights/triple):
# Check first if Theorem 3 holds for D0=15 or if Subcase B can happen!
c15_not3, x15_not3, nv15_not3 = build_sat_d0(14, 15, require_room_for_delta=0, use_thm3=False, break_sym=False)
for name, z0, z1 in [('Orbit A (rk1)', 1, 0), ('Orbit B (rk2)', 1, 2)]:
    ones = [x15_not3[ti][wi] for ti in range(42) for wi in range(3) if (VECS[wi][0]*(popcount(TRIPLE_ETA[ti]&z0)%2) + VECS[wi][1]*(popcount(TRIPLE_ETA[ti]&z1)%2))%2 == 1]
    enc1 = CardEnc.equals(lits=ones, bound=1, top_id=nv15_not3, encoding=EncType.totalizer)
    with Solver(name='cadical195', bootstrap_with=c15_not3 + enc1.clauses) as s:
        sat = s.solve()
        print(f'Theorem 3 check for (14, D0=15) {name}: SAT={sat}', flush=True)

# Now search (ell=14, D0=15, x0=0) with relaxed single-weight H (p_w >= k_w for Delta=2)
# Build clean formula for (14, 15) with p_w >= k_w (proven for Delta=2, k0=0!) and check if any x0=0 core exists!
def build_sat_d15():
    next_var = 1
    def new_var():
        nonlocal next_var
        v = next_var; next_var += 1; return v
    x = [[new_var() for _ in range(3)] for _ in range(42)]
    clauses = []
    # Note: for Delta=2, could a triple have 3 weights? Wait: if 2 extra fan relations hit 2 different colors
    # of a 3-weight triple, still setting lambda_i = 0 on those 2 colors gives 0! No, lambda_0+lambda_1+lambda_2=0
    # means at least 2 colors have lambda_i=1, so 2 extra relations at 2 colors COULD break Theorem 2!
    # So do NOT assume Theorem 2 for Delta=2!
    r1_vars = []; r2_vars = []; r_by_col = [[], [], []]; u_by_w = [[], [], []]
    for col in range(3):
        for p in range(1, 8):
            etas = POINT_LINES[p]
            by_line = [[], [], []]
            for ti, tr in enumerate(TRIPLES):
                if tr[col] == p:
                    by_line[etas.index(TRIPLE_ETA[ti])].append(ti)
            b = [[new_var() for _ in range(3)] for _ in range(3)]
            for L in range(3):
                for w in range(3):
                    t0, t1 = by_line[L]
                    clauses.append([-x[t0][w], b[L][w]])
                    clauses.append([-x[t1][w], b[L][w]])
                    clauses.append([-b[L][w], x[t0][w], x[t1][w]])
            u = [new_var() for _ in range(3)]
            for w in range(3):
                for L in range(3): clauses.append([-b[L][w], u[w]])
                clauses.append([-u[w], b[0][w], b[1][w], b[2][w]])
                u_by_w[w].append(u[w])
            lv = [new_var() for _ in range(3)]
            for L in range(3):
                for w in range(3): clauses.append([-b[L][w], lv[L]])
                clauses.append([-lv[L], b[L][0], b[L][1], b[L][2]])
            r1 = new_var()
            for w in range(3): clauses.append([-u[w], r1])
            clauses.append([-r1, u[0], u[1], u[2]])
            r2 = new_var()
            clauses.append([-r2, u[0], u[1]]); clauses.append([-r2, u[0], u[2]]); clauses.append([-r2, u[1], u[2]])
            clauses.append([-u[0], -u[1], r2]); clauses.append([-u[0], -u[2], r2]); clauses.append([-u[1], -u[2], r2])
            clauses.append([-r1, r2, lv[0], lv[1]]); clauses.append([-r1, r2, lv[0], lv[2]]); clauses.append([-r1, r2, lv[1], lv[2]])
            for nz in NONZERO_HYPERPLANES:
                clauses.append([-r2] + [b[L][w] for L, w in nz])
            r1_vars.append(r1); r2_vars.append(r2); r_by_col[col].extend([r1, r2])
    all_x = [x[ti][w] for ti in range(42) for w in range(3)]
    enc_ell = CardEnc.equals(lits=all_x, bound=14, top_id=next_var - 1, encoding=EncType.totalizer)
    next_var = max(next_var, enc_ell.nv + 1); clauses.extend(enc_ell.clauses)
    enc_D = CardEnc.equals(lits=r1_vars + r2_vars, bound=15, top_id=next_var - 1, encoding=EncType.totalizer)
    next_var = max(next_var, enc_D.nv + 1); clauses.extend(enc_D.clauses)
    col_u = []
    for col in range(3):
        uc = build_exact_unary_counter(r_by_col[col], 8, new_var, clauses)
        if len(uc) > 7: clauses.append([-uc[7]])
        col_u.append(uc[:7])
    for k in range(7):
        clauses.append([-col_u[1][k], col_u[0][k]])
        clauses.append([-col_u[2][k], col_u[1][k]])
    kw_u = []
    for w in range(3):
        ku = build_exact_unary_counter([x[ti][w] for ti in range(42)], 14, new_var, clauses)
        pu = build_exact_unary_counter(u_by_w[w], 21, new_var, clauses)
        kw_u.append(ku)
        # p_w >= k_w (exact for Delta=2!)
        for j in range(14):
            clauses.append([-ku[j], pu[j]])
    for k in range(14):
        clauses.append([-kw_u[1][k], kw_u[0][k]])
        clauses.append([-kw_u[2][k], kw_u[1][k]])
    clauses.append([kw_u[1][0]])
    return clauses, x, next_var - 1

t0 = time.time()
c15, x15, nv15 = build_sat_d15()
print(f'Probing Model-2 Delta=2 (ell=14, D0=15, NO Thm2, NO Thm3): vars={nv15}, clauses={len(c15)}', flush=True)
x0_cnt = 0
counts = defaultdict(int)
with Solver(name='cadical195', bootstrap_with=c15) as s:
    for it in range(1, 501):
        if time.time() - t0 > 60:
            print(f'Probe (14,15) time cap 60s at iter {it}, x0={x0_cnt}, counts={dict(counts)}', flush=True)
            break
        if not s.solve():
            print(f'Probe (14,15) EXHAUSTED at iter {it-1}, x0={x0_cnt}, counts={dict(counts)}, time={time.time()-t0:.2f}s', flush=True)
            break
        mset = set(v for v in s.get_model() if v > 0)
        terms = [(ti, wi) for ti in range(42) for wi in range(3) if x15[ti][wi] in mset]
        res = analyze_model(terms)
        if res['e'] == 2 and res['x'] == 0:
            x0_cnt += 1
            print(f'  FOUND (14,15) x0=0 core #{x0_cnt} at iter {it} ({time.time()-t0:.2f}s)!', flush=True)
            s.add_clause([-x15[ti][wi] for ti, wi in terms])
        else:
            new_cls, kind = extract_mt_only_cegar(terms, res, x15)
            counts[kind] += 1
            for cl in new_cls: s.add_clause(cl)
        if it <= 5 or it % 100 == 0:
            print(f'  (14,15) iter {it} ({time.time()-t0:.1f}s): e={res["e"]} et={res["etilde"]} x={res["x"]} x0={x0_cnt} counts={dict(counts)}', flush=True)
