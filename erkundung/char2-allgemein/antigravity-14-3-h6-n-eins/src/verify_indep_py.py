"""Independent pure-Python strict-RREF certificate verifier for antigravity-14-3-h6-n-eins.

Checks three concrete certificates from scratch (no C++, strict back-substituted
RREF everywhere):
  1. u = 0, n = 2, mask id = 0 (delta = 220, P = Q = 1, all 6 allowed keys):
     rejected by KMC-f across all 7 relation types J (dim J in {0, 1}) even
     without Satz P and without D1.
     With --false-no-f, KMC-f is disabled and mask #0 falsely passes.
  2. u = 0, n = 2, mask id = 411 (delta = 022, P = Q = 1, all rho' = 0 budget
     selections, need = 5): passes KMC-f alone (no D1), rejected by KMC-f + D1
     across all 7 J types and all budget selections.
     With --false-no-d1, D1 is disabled and mask #411 passes.
  3. u = 1, theta = 3, delta = 122, n = 1, mask id = 0, (k, v, dU) = (0, 3, 5):
     explicit hyperplane phi = (1, 0, 4) in A x N = F2^15 passes pure-width=14,
     pure-price=26>=25, Y-ref, |alive|=7=need, dim I=12, dim(I+active)=15, but
     FAILS Brent inclusion (brent=False, tau_missing=4).
"""
import os, sys

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'opus-14-3-h6-budget', 'src'))
from budget import types, refsets, kernel, constraints, subspaces, common_normal, allowed, basis_of, profiles, selections
from masks import capacity, wval
from kmc import vvis_refs, delta_vectors, jtypes, Nb, epsN
from uc1 import uc1_ok

def rref(vs):
    piv = {}
    for v in vs:
        for b in sorted(piv, reverse=True):
            if (v >> b) & 1:
                v ^= piv[b]
        if v:
            b = v.bit_length() - 1
            for bb in list(piv):
                if (piv[bb] >> b) & 1:
                    piv[bb] ^= v
            piv[b] = v
    return [piv[b] for b in sorted(piv, reverse=True)]

def red(v, B):
    for p in B:
        if (v >> (p.bit_length() - 1)) & 1:
            v ^= p
    return v

def dot3(a, b):
    return bin(a & b).count('1') & 1

def cross3(a, b):
    a0, a1, a2 = a & 1, (a >> 1) & 1, (a >> 2) & 1
    b0, b1, b2 = b & 1, (b >> 1) & 1, (b >> 2) & 1
    return ((a1 & b2) ^ (a2 & b1)) | (((a2 & b0) ^ (a0 & b2)) << 1) | (((a0 & b1) ^ (a1 & b0)) << 2)

def tens(a, v, width):
    r = 0
    for j in range(3):
        if (a >> j) & 1:
            r |= v << (width * j)
    return r

def fc(f, x, width):
    mask = (1 << width) - 1
    r = 0
    for j in range(3):
        if (f >> j) & 1:
            r ^= (x >> (width * j)) & mask
    return r

def qtens(x, Jb, n):
    w = 2 * n
    mask = (1 << w) - 1
    r = 0
    for j in range(3):
        r |= red((x >> (w * j)) & mask, Jb) << (w * j)
    return r

def check_u0_n2_mask(Sb, refs, ks, JT, p0, p1, use_f=True, use_d1=False):
    n = 2
    vv = rref(vvis_refs(Sb, refs, n))
    D, Df = delta_vectors(Sb, ks, n)
    surv_J = []
    for Jb in JT:
        Jr = rref(Jb)
        dJ = len(Jr)
        dC = 4 - dJ
        assert len(rref([red(v, Jr) for v in vv])) == dC, 'V_vis mod J != C'
        dU_max = 3 * (2 - dJ) + 2
        Dq = rref([qtens(d, Jr, n) for d in D])
        if 3 * dC - len(Dq) > dU_max:
            continue
        ok = True
        if use_f:
            for f in range(1, 8):
                Sf = rref([fc(f, d, 2 * n) for d in Dq])
                Dfq = rref([qtens(d, Jr, n) for d in Df[f]])
                rhs = rref(Dfq + [tens(1 << j, s, 2 * n) for s in Sf for j in range(3)])
                if 3 * dC - len(rhs) > dU_max:
                    ok = False
                    break
        if ok and use_d1:
            for f in range(1, 8):
                if dot3(f, p0) == 0 and dot3(f, p1) == 0:
                    Dfq = rref([qtens(d, Jr, n) for d in Df[f]])
                    if 3 * dC - len(Dfq) > dU_max:
                        ok = False
                        break
        if ok:
            surv_J.append(dJ)
    return surv_J

def load_u0_n2_targets(targets):
    JT = jtypes(2)
    found = {}
    idx = 0
    for K, ds, th, ys in types(0):
        dstr = ''.join(map(str, ds))
        for pl, refs in refsets(0, K, ys):
            B = kernel(constraints(K, refs))
            for S in sorted(subspaces(B), key=sorted):
                if len(S) != 4 or common_normal(S):
                    continue
                ks = allowed(S, K)
                if capacity(ks) < 2:
                    continue
                Sb = basis_of(S)
                vv = vvis_refs(Sb, refs, 2)
                D_all, _ = delta_vectors(Sb, ks, 2)
                if 3 * len(rref(vv)) - 8 > len(rref(D_all)):
                    continue
                def qdim(vs, Jb, tensor=False):
                    g = [tens(1 << j, x, 4) for x in Jb for j in range(3)] if tensor else list(Jb)
                    return len(rref(g + list(vs))) - len(rref(g))
                if not any(3 * qdim(vv, Jb) - 2 - 3 * (2 - len(Jb)) <= qdim(D_all, Jb, True) for Jb in JT):
                    continue
                if idx in targets:
                    found[idx] = (K, ys, dstr, pl, refs, Sb, ks)
                    if len(found) == len(targets):
                        return found, JT
                idx += 1
    raise RuntimeError(f'Missing targets: {set(targets) - set(found)}')

def find_u1_th3_n1_id0():
    for K, ds, th, ys in types(1):
        if th != 3 or ds != (1, 2, 2):
            continue
        for pl, refs in refsets(1, K, ys):
            B = kernel(constraints(K, refs))
            for S in sorted(subspaces(B), key=sorted):
                if len(S) != 2 or common_normal(S):
                    continue
                ks = allowed(S, K)
                if capacity(ks) < 3:
                    continue
                Sb = basis_of(S)
                if not uc1_ok(1, vvis_refs(Sb, refs, 1), *delta_vectors(Sb, ks, 1)):
                    continue
                return Sb, ks
    raise RuntimeError('u1 th3 delta=122 id=0 not found')

def prod_vec(p, q, x, y, h=5):
    w = 9 * h
    return tens(p, x, 3 * h) | (tens(p, y, 3 * h) << w) | (tens(q, x, 3 * h) << (2 * w)) | (tens(q, y, 3 * h) << (3 * w))

def tau_vec(p, x, h=5):
    w = 9 * h
    t = tens(p, x, 3 * h)
    return (t << w) | (t << (2 * w))

def verify_u1_id0_witness():
    Sb, ks = find_u1_th3_n1_id0()
    h = 5
    phi = 1 | (0 << 5) | (4 << 10)
    Ubig = rref([v for v in range(1, 1 << 15) if (bin(v & phi).count('1') & 1) == 0])
    assert len(Ubig) == 14
    def wedge(a, x):
        r = 0
        for j in range(3):
            r ^= tens(cross3(a, 1 << j), (x >> (h * j)) & 31, h)
        return r
    N = rref([wedge(p, u) for p in (1, 2, 4) for u in Ubig])
    Pp = {p: rref([nu for nu in range(1, 32) if red(tens(p, nu, h), Ubig) == 0]) for p in range(1, 8)}
    pw = rref([tens(p, nu, h) for p in range(1, 8) for nu in Pp[p]])
    pp = rref([sum(nu << (h * (3 * a + b)) for a in range(3) if (p >> a) & 1 for b in range(3) if (p >> b) & 1)
               for p in range(1, 8) for nu in Pp[p]])
    def lift25(x):
        return sum(((x >> (2 * j)) & 3) << (h * j) for j in range(3))
    def solve_w(p, tgt):
        piv = {}
        ker = []
        for u in Ubig:
            v = wedge(p, u); comb = u
            for b in sorted(piv, reverse=True):
                if (v >> b) & 1:
                    v ^= piv[b][0]; comb ^= piv[b][1]
            if v:
                piv[v.bit_length() - 1] = (v, comb)
            else:
                ker.append(comb)
        v = tgt; sol = 0
        for b in sorted(piv, reverse=True):
            if (v >> b) & 1:
                v ^= piv[b][0]; sol ^= piv[b][1]
        if v:
            return None
        return sol, ker
    y1 = lift25(tens(wval(Sb[0], 1, 1), 2, 2))
    y2 = lift25(tens(wval(Sb[0], 2, 1), 3, 2))
    sy1 = solve_w(1, y1); sy2 = solve_w(1, y2)
    assert sy1 is not None and sy2 is not None
    I_gens = [tens(cross3(p, q), nu, h) for p in range(1, 8) for q in range(p + 1, 8)
              for nu in range(1, 32) if red(nu, Pp[p]) == 0 and red(nu, Pp[q]) == 0]
    I_b = rref(I_gens)
    IA_gens = list(I_b)
    sel7 = {(p, q, 1) for p in (1, 4, 5) for q in (1, 4, 5) if p != q} | {(1, 2, 2)}
    alive = []
    for (p, q, b) in ks:
        if (p, q, b) not in sel7:
            continue
        ns = Nb(Sb, p, q, b)
        vx = lift25(epsN(ns, 0, 1))
        vy = lift25(epsN(ns, 1, 1))
        vs = [nu for nu in range(32) if red(tens(p, nu, h) ^ vx, Ubig) == 0 and red(tens(q, nu, h) ^ vy, Ubig) == 0]
        if vs:
            alive.append((p, q, b, vs, vx, vy))
            for nu in vs:
                IA_gens.append(tens(cross3(p, q), nu, h))
    IA_b = rref(IA_gens)
    R_gens = []
    for p in range(1, 8):
        for nu in Pp[p]:
            x = tens(p, nu, h)
            for l, r in ((p, p), (p, 0), (0, p)):
                R_gens.append(prod_vec(l, r, x, 0, h))
                R_gens.append(prod_vec(l, r, 0, x, h))
    def placeY(a, b):
        return prod_vec(0, 1, a ^ b, a, h)
    R_gens.append(placeY(sy1[0], sy2[0]))
    for x in sy1[1]: R_gens.append(placeY(x, 0))
    for y in sy2[1]: R_gens.append(placeY(0, y))
    for p in range(1, 8):
        for q in range(p + 1, 8):
            for nu in range(1, 32):
                if red(nu, Pp[p]) == 0 and red(nu, Pp[q]) == 0:
                    R_gens.append(prod_vec(p, q, tens(p, nu, h), tens(q, nu, h), h))
    for (p, q, b, vs, vx, vy) in alive:
        v0 = vs[0]
        R_gens.append(prod_vec(p, q, tens(p, v0, h) ^ vx, tens(q, v0, h) ^ vy, h))
        for w in rref([nu ^ v0 for nu in vs]):
            R_gens.append(prod_vec(p, q, tens(p, w, h), tens(q, w, h), h))
    R_b = rref(R_gens)
    tau_miss = sum(1 for p in (1, 2, 4) for u in Ubig if red(tau_vec(p, u, h), R_b) != 0)
    return len(Ubig), len(N), len(pw), len(pp), len(alive), len(I_b), len(IA_b), len(R_b), tau_miss

def main():
    false_no_f = '--false-no-f' in sys.argv
    false_no_d1 = '--false-no-d1' in sys.argv

    found, JT = load_u0_n2_targets({0, 411})
    _, _, d0, pl0, refs0, Sb0, ks0 = found[0]
    surv0 = check_u0_n2_mask(Sb0, refs0, ks0, JT, pl0[0], pl0[1], use_f=(not false_no_f), use_d1=False)
    print(f'u0_n2_cert_id0 delta={d0} pl={pl0} nk={len(ks0)} use_f={not false_no_f} surv_dJ={surv0}')

    K1, ys1, d1_str, pl1, refs1, Sb1, ks1 = found[411]
    prof1 = profiles(0, K1, ys1)
    sels1 = set()
    for (caps, km), _ in prof1.items():
        if km != 12: continue  # rho'=0, need=5
        for fs in selections(K1, refs1, ks1, caps, 5):
            sels1.add(fs)
    n_pass_nod1 = sum(1 for fs in sels1 if check_u0_n2_mask(Sb1, refs1, sorted(fs), JT, pl1[0], pl1[1], True, False))
    n_pass_d1 = sum(1 for fs in sels1 if check_u0_n2_mask(Sb1, refs1, sorted(fs), JT, pl1[0], pl1[1], True, not false_no_d1))
    print(f'u0_n2_cert_d1_id411 delta={d1_str} pl={pl1} nsels={len(sels1)} pass_no_d1={n_pass_nod1} use_d1={not false_no_d1} pass_d1={n_pass_d1}')

    if not false_no_f and not false_no_d1:
        dU, nr, pw, pp, al, dI, dIA, dR, tmiss = verify_u1_id0_witness()
        print(f'u1_th3_id0_brent_cert dimU={dU} nr={nr} pure_w={pw} pure_p={pp} alive={al} dimI={dI} dimIA={dIA} dimR={dR} tau_miss={tmiss}')
        assert surv0 == []
        assert n_pass_nod1 > 0 and n_pass_d1 == 0
        assert (dU, nr, pw, pp, al, dI, dIA, dR, tmiss) == (14, 15, 14, 26, 7, 12, 15, 121, 4)

if __name__ == '__main__':
    main()
