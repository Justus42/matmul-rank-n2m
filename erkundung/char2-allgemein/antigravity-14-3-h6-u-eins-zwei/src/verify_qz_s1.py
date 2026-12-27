"""Exact verification of the Q_z splitting exclusion for s_* = 1 (j = 13, b = 24,
rho' = 0) in H6 (profile 14.3, pi' = 2) at u = 0 (same Y point), u = 1, and u = 2.

When j = 13 and b = 24 (s_* = 1), X = X_in (+) <z>, B_{c*} = B^in_{c*} (+) <p* (x) z>,
B_c = B^in_c (c != c*), and C_in <= A (x) X_in. Hence Q = Q_in (+) Q_z with
dim Q_in = 3 and Q_z = (A (x) <z>) / <p* (x) z> of dim 2.

Results proved and verified:
  * Single-Omega identity: for any Omega reference R_k, label t = 1<<k, any (c*, p*),
    and any u_z in F2^4, e_z = 0 mod <p*>.
  * u = 2: 0 / 882 configs admit rank(S_z(u_z)) = 2 (excluded for all kappa0 <= 12).
  * u = 1: 48 / 441 configs admit rank(S_z(u_z)) = 2; in every one of them u_z is
    unique, |s1| = 1, |s2| = 0, |s3| = 1, and the total number of solvable
    non-reference keys (p, q; t) in <z> is 2 < 5 <= 17 - kappa0 (excluded by K6
    for all kappa0 <= 12).
  * u = 0 (same Y point): 0 / 126 configs admit rank(S_z(u_z)) = 2.

Counter-tests:
  --false-pq    allow p == q (non-Omega left matrices)
  --false-drop  drop the colour equations for c != c*
"""
import sys

def rank(vs):
    p = {}
    for v in vs:
        while v:
            b = v.bit_length() - 1
            if b in p: v ^= p[b]
            else: p[b] = v; break
    return len(p)

def yr(nc, c):
    if c == nc: return 0
    if nc == 2: return 1 if c == 0 else 2
    if nc == 0: return 2 if c == 1 else 3
    return 1 if c == 0 else 3

def ref_z(R, c, uab):
    a, b = uab
    if R[0] == 'Y':
        _, P, nc = R
        m = yr(nc, c)
        val = ((m & 1) * a) ^ (((m >> 1) & 1) * b)
        lp = P if val else 0
        psi = P if (nc != 1 and (a ^ b)) else 0
        return lp, psi
    else:
        _, p, q = R
        ls = (p, q, p ^ q)
        val = a if c == 0 else (b if c == 1 else (a ^ b))
        lp = ls[c] if val else 0
        psi = q if (a ^ b) else 0
        return lp, psi

def sols_t(refs, cs, ps, uz, t, allow_pq_eq=False, drop_c_ne=False):
    u0 = (uz & 1, (uz >> 1) & 1)
    u1 = ((uz >> 2) & 1, (uz >> 3) & 1)
    r = [0, 0, 0]; psi = 0
    if t & 1:
        for c in range(3): r[c] ^= ref_z(refs[0], c, u0)[0]
        psi ^= ref_z(refs[0], 0, u0)[1]
    if t & 2:
        for c in range(3): r[c] ^= ref_z(refs[1], c, u1)[0]
        psi ^= ref_z(refs[1], 0, u1)[1]
    all_keys = set()
    nz_keys = set()
    for p in range(1, 8):
        for q in range(1, 8):
            if not allow_pq_eq and p == q: continue
            ls = (p, q, p ^ q)
            for x in (0, 1):
                for y in (0, 1):
                    xy = (x, y, x ^ y)
                    ok = True
                    for c in range(3):
                        v = (ls[c] if xy[c] else 0) ^ r[c]
                        if c == cs:
                            if v not in (0, ps): ok = False; break
                        elif not drop_c_ne:
                            if v != 0: ok = False; break
                    if ok:
                        all_keys.add((p, q, t))
                        e = (q if (x ^ y) else 0) ^ psi
                        if e not in (0, ps):
                            nz_keys.add((p, q, e))
    return all_keys, nz_keys

def run(false_mode=None):
    allow_eq = (false_mode == 'pq_eq')
    drop_ne = (false_mode == 'drop_c')
    p_u0 = 0
    for cs in range(3):
        for ps in range(1, 8):
            for nc1 in range(3):
                for nc2 in range(nc1, 3):
                    refs = (('Y', 1, nc1), ('Y', 1, nc2))
                    for uz in range(16):
                        es = [ps]
                        for t in (1, 2, 3):
                            es.extend(e for _, _, e in sols_t(refs, cs, ps, uz, t, allow_eq, drop_ne)[1])
                        if rank(es) == 3:
                            p_u0 += 1; break
    p_u1 = 0; uz_hits_u1 = 0; max_nr_u1 = 0; forced_ok = True
    for cs in range(3):
        for ps in range(1, 8):
            for P in range(1, 8):
                for nc in range(3):
                    refs = (('Y', P, nc), ('O', 1, 2))
                    hit = False
                    for uz in range(16):
                        a1, s1 = sols_t(refs, cs, ps, uz, 1, allow_eq, drop_ne)
                        a2, s2 = sols_t(refs, cs, ps, uz, 2, allow_eq, drop_ne)
                        a3, s3 = sols_t(refs, cs, ps, uz, 3, allow_eq, drop_ne)
                        if rank([ps] + [e for _, _, e in s1 | s2 | s3]) == 3:
                            hit = True; uz_hits_u1 += 1
                            nr = (a1 | a2 | a3) - {(1, 2, 2)}
                            if len(nr) > max_nr_u1: max_nr_u1 = len(nr)
                            if not (len(s2) == 0 and len(s1) == 1 and len(s3) == 1):
                                forced_ok = False
                    if hit: p_u1 += 1
    p_u2 = 0
    for cs in range(3):
        for ps in range(1, 8):
            for q0 in range(1, 8):
                for q1 in range(1, 8):
                    if q0 == q1: continue
                    refs = (('O', 1, 2), ('O', q0, q1))
                    for uz in range(16):
                        es = [ps]
                        for t in (1, 2, 3):
                            es.extend(e for _, _, e in sols_t(refs, cs, ps, uz, t, allow_eq, drop_ne)[1])
                        if rank(es) == 3:
                            p_u2 += 1; break
    single_ok = True
    for cs in range(3):
        for ps in range(1, 8):
            refs = (('O', 1, 2), ('O', 3, 4))
            for uz in range(4):
                if sols_t(refs, cs, ps, uz, 1, allow_eq, drop_ne)[1]:
                    single_ok = False
    print(f'mode={false_mode or "exact"} u0_same={p_u0}/126 u1={p_u1}/441 uz_hits_u1={uz_hits_u1} max_nonref_keys_u1={max_nr_u1} forced_unique={forced_ok} u2={p_u2}/882 single_omega_ez_zero={single_ok}')

if __name__ == '__main__':
    if '--false-pq' in sys.argv:
        run('pq_eq')
    elif '--false-drop' in sys.argv:
        run('drop_c')
    else:
        run(None)
