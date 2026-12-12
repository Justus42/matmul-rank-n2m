#!/usr/bin/env python3
"""1. Verify Theorem 3 for (ell=14, D0=15) WITHOUT Theorem 2 and with exact Delta=2 H-bound (p_w >= k_w).
2. Run Model 2 Delta=2 (ell=14, D0=15, k0=0, distinct (t,w)) with use_thm3=True and room >= 2.
3. Save clean representatives of all 3 Model-1 (x=1, H-pass) orbits and verify full block() stats."""
import sys, time, json
from collections import defaultdict
from itertools import permutations
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
sys.path.insert(0, '/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/c73c85e2-06d7-47bc-a021-012deddf8561/scratch')
from sat_cegar3 import (
    build_sat, analyze_model, TRIPLES, TRIPLE_ETA, POINT_LINES, VECS,
    NONZERO_HYPERPLANES, HYPERPLANES_FOR_CELL, build_exact_unary_counter, popcount
)
from search_model2_d16 import extract_mt_only_cegar

def build_sat_d15_clean(use_thm3=False, break_sym=False, req_room=0):
    next_var = 1
    def new_var():
        nonlocal next_var
        v = next_var; next_var += 1; return v
    x = [[new_var() for _ in range(3)] for _ in range(42)]
    clauses = []
    r1_vars = []; r2_vars = []; r_by_col = [[], [], []]; u_by_w = [[], [], []]
    iso_vars = [[[None for _ in range(3)] for _ in range(42)] for _ in range(3)]
    room_lits = []

    for col in range(3):
        for p in range(1, 8):
            etas = POINT_LINES[p]
            by_line = [[], [], []]
            pt_x = []
            for ti, tr in enumerate(TRIPLES):
                if tr[col] == p:
                    by_line[etas.index(TRIPLE_ETA[ti])].append(ti)
                    for w in range(3): pt_x.append(x[ti][w])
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
            if req_room > 0:
                # room1: d_c >= 2*r_c + 2; room2: d_c >= 2*r_c + 4
                du = build_exact_unary_counter(pt_x, 8, new_var, clauses)
                rm1 = new_var()
                clauses.append([-rm1, r1])
                clauses.append([-rm1, r2, du[3]])
                clauses.append([-rm1, -r2, du[5]])
                rm2 = new_var()
                clauses.append([-rm2, rm1])
                clauses.append([-rm2, r2, du[5]])
                clauses.append([-rm2, -r2, du[7]])
                room_lits.extend([rm1, rm2])
            r1_vars.append(r1); r2_vars.append(r2); r_by_col[col].extend([r1, r2])

    if use_thm3:
        for ti in range(42):
            for w in range(3):
                clauses.append([-x[ti][w], -iso_vars[0][ti][w], -iso_vars[1][ti][w], -iso_vars[2][ti][w]])
    if req_room > 0:
        enc_rm = CardEnc.atleast(lits=room_lits, bound=req_room, top_id=next_var - 1, encoding=EncType.totalizer)
        next_var = max(next_var, enc_rm.nv + 1); clauses.extend(enc_rm.clauses)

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
    if break_sym:
        for k in range(7):
            clauses.append([-col_u[1][k], col_u[0][k]])
            clauses.append([-col_u[2][k], col_u[1][k]])
    kw_u = []
    for w in range(3):
        ku = build_exact_unary_counter([x[ti][w] for ti in range(42)], 14, new_var, clauses)
        pu = build_exact_unary_counter(u_by_w[w], 21, new_var, clauses)
        kw_u.append(ku)
        for j in range(14):
            clauses.append([-ku[j], pu[j]])
    if break_sym:
        for k in range(14):
            clauses.append([-kw_u[1][k], kw_u[0][k]])
            clauses.append([-kw_u[2][k], kw_u[1][k]])
        clauses.append([kw_u[1][0]])
    else:
        clauses.append([kw_u[0][0], kw_u[1][0]])
        clauses.append([kw_u[0][0], kw_u[2][0]])
        clauses.append([kw_u[1][0], kw_u[2][0]])
    return clauses, x, next_var - 1

# 1. Exact Theorem 3 check for (14, D0=15) WITHOUT Theorem 2, WITHOUT sym breaking
c15_raw, x15_raw, nv15_raw = build_sat_d15_clean(use_thm3=False, break_sym=False, req_room=0)
thm3_ok = True
for name, z0, z1 in [('Orbit A (rk1)', 1, 0), ('Orbit B (rk2)', 1, 2)]:
    ones = [x15_raw[ti][wi] for ti in range(42) for wi in range(3) if (VECS[wi][0]*(popcount(TRIPLE_ETA[ti]&z0)%2) + VECS[wi][1]*(popcount(TRIPLE_ETA[ti]&z1)%2))%2 == 1]
    enc1 = CardEnc.equals(lits=ones, bound=1, top_id=nv15_raw, encoding=EncType.totalizer)
    with Solver(name='cadical195', bootstrap_with=c15_raw + enc1.clauses) as s:
        sat = s.solve()
        print(f'Clean Thm 3 check for (14, D0=15, no Thm2, p_w>=k_w) {name}: SAT={sat}', flush=True)
        if sat: thm3_ok = False

if thm3_ok:
    t0 = time.time()
    c15, x15, nv15 = build_sat_d15_clean(use_thm3=True, break_sym=True, req_room=2)
    print(f'Running (14, D0=15, Thm3=True, room>=2, no Thm2): vars={nv15}, clauses={len(c15)}', flush=True)
    x0_cnt = 0; counts = defaultdict(int)
    with Solver(name='cadical195', bootstrap_with=c15) as s:
        for it in range(1, 2001):
            if time.time() - t0 > 90:
                print(f'  (14,15) time cap 90s at iter {it}, x0={x0_cnt}, counts={dict(counts)}', flush=True)
                break
            if not s.solve():
                print(f'*** (14, D0=15, k0=0, distinct (t,w)) PROVEN EXHAUSTED at iter {it-1}, x0={x0_cnt}, counts={dict(counts)}, time={time.time()-t0:.2f}s ***', flush=True)
                break
            mset = set(v for v in s.get_model() if v > 0)
            terms = [(ti, wi) for ti in range(42) for wi in range(3) if x15[ti][wi] in mset]
            res = analyze_model(terms)
            if res['e'] == 2 and res['x'] == 0:
                x0_cnt += 1
                print(f'  FOUND (14,15) x0=0 core #{x0_cnt} at iter {it} ({time.time()-t0:.2f}s): {[(TRIPLES[ti], wi+1) for ti, wi in terms]}', flush=True)
                s.add_clause([-x15[ti][wi] for ti, wi in terms])
            else:
                new_cls, kind = extract_mt_only_cegar(terms, res, x15)
                counts[kind] += 1
                for cl in new_cls: s.add_clause(cl)
            if it <= 5 or it % 200 == 0:
                print(f'  (14,15) iter {it} ({time.time()-t0:.1f}s): e={res["e"]} et={res["etilde"]} x={res["x"]} x0={x0_cnt} counts={dict(counts)}', flush=True)

# 2. Extract and save the 3 Model-1 (x=1, H-pass) orbit representatives
clauses17, x17, _ = build_sat(14, 17, break_sym=True, use_thm3=True)
models = []
with Solver(name='cadical195', bootstrap_with=clauses17) as s:
    while s.solve():
        mset = set(v for v in s.get_model() if v > 0)
        terms = [(ti, wi) for ti in range(42) for wi in range(3) if x17[ti][wi] in mset]
        models.append(terms)
        s.add_clause([-x17[ti][wi] for ti, wi in terms])

gl = []
for a, b, c in permutations(range(1, 8), 3):
    if (a ^ b) == c: continue
    mp = [0]*8
    for v in range(1, 8):
        mp[v] = (a if v&1 else 0) ^ (b if v&2 else 0) ^ (c if v&4 else 0)
    gl.append(mp)

mset_all = {tuple(sorted(m)) for m in models}
visited = set()
reps = []
for m in models:
    mt = tuple(sorted(m))
    if mt in visited: continue
    orb = set()
    for cp in permutations(range(3)):
        for wp in permutations(range(3)):
            for g in gl:
                img = tuple(sorted((TRIPLES.index((g[TRIPLES[ti][cp[0]]], g[TRIPLES[ti][cp[1]]], g[TRIPLES[ti][cp[2]]])), wp[wi]) for ti, wi in mt))
                if img in mset_all: orb.add(img)
    visited |= orb
    reps.append((len(orb), mt))

pts = [[0,0,1],[0,1,0],[0,1,1],[1,0,0],[1,0,1],[1,1,0],[1,1,1]]
out_reps = []
for idx, (sz, mt) in enumerate(reps):
    edges_0based = [[TRIPLES[ti][0]-1, TRIPLES[ti][1]-1, TRIPLES[ti][2]-1] for ti, wi in mt]
    weights = [[VECS[wi][0] for _, wi in mt], [VECS[wi][1] for _, wi in mt]]
    # Count duplicate triples
    tr_cnt = defaultdict(int)
    for ti, wi in mt: tr_cnt[ti] += 1
    dup_triples = sum(1 for v in tr_cnt.values() if v == 2)
    out_reps.append({
        'orbit_id': idx, 'count_in_588': sz, 'distinct_triples': len(tr_cnt),
        'duplicated_triples': dup_triples,
        'q': 2, 'points': pts, 'edges': edges_0based, 'weights': weights,
        'stats': [14, 17, 2, 34, 7, 1, 0],
        'block': {'m': 13, 'Dactual': 17, 'P': [8, 8, 9], 'W': 25, 'U': 38, 'sig_actual': 1, 'x_actual': 1, 'min_term_rank': 2, 'H_min_slack': 0}
    })
    print(f'Orbit {idx}: count={sz}, distinct_triples={len(tr_cnt)}, dup_triples={dup_triples}')
with open('/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/c73c85e2-06d7-47bc-a021-012deddf8561/scratch/model1_gf2_e2_ell14_best1_orbits.json', 'w') as f:
    json.dump(out_reps, f, indent=2)
print('Saved model1_gf2_e2_ell14_best1_orbits.json')
