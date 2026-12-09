#!/usr/bin/env python3
# Checks for claudecode-a9-sd6-system.md (A9, characteristic 2, rho = 3, type SD6).
#
# The report reduces the SD6 system to local block systems at the markings of the two
# Lambda-lines L1, L2 with J = <w_L1, w_L2>, plus one unit relation c^1 (SD1) at two blocks.
# This script decides these subsystems:
#   Part 0  control: sympy really computes in characteristic 2
#   Part 1  Groebner bases over GF(2) (sympy, modulus=2) for the systems A, B, C, D, E, F;
#           explicit certificates (cofactors) for A, B, C, D, verified by expansion mod 2
#   Part 2  exhaustive search over GF(4) and GF(8) for B, D (alpha normalised) and E
#   Part 3  counter-checks: drop one hypothesis, the system becomes solvable
# Inequations enter via auxiliary variables (u*f + 1 = 0). No random numbers are used.
#
# Notation (all signs are + in characteristic 2):
#   al1, al2   the parameters alpha_1, alpha_2 with K2(alpha_i) in F^x w_{L_i}
#   r(x) = (x+s1)(x+s2)  eigen-polynomial of the L1-marking direction e at a block P
#                        (s1, s2 = parameters of the two other markings of L1)
#   T, N       block operators on X_P, M(x) = x^2 I + x T + N
#   k_P = kap*e + kp*f   block component of k
#   c = theta_1 * omega  (omega = coefficient of w_L1 at P), so that
#   M_P(x) k_P = (x+al1)(x+al2) k_P + c (x+al2) e  (+ the w_L2 term where L2 marks P)
import sys, time, itertools
import numpy as np
from sympy import symbols, groebner, Poly, expand

T0 = time.time()

def gb(eqs, gens):
    t = time.time()
    G = groebner(eqs, *gens, modulus=2, order='grevlex')
    return list(G.exprs), time.time() - t

def check_cert(eqs, cofs, gens):
    s = sum(h * f for h, f in zip(cofs, eqs)) - 1
    return Poly(expand(s), *gens, modulus=2).is_zero

def report(name, eqs, gens, expect_one=True):
    G, dt = gb(eqs, gens)
    one = (G == [1])
    status = 'OK' if one == expect_one else 'UNEXPECTED'
    print(f'  {name}: vars={len(gens)} eqs={len(eqs)} maxdeg={max(Poly(e, *gens).total_degree() for e in eqs)}'
          f'  GB=[1]: {one}  ({dt:.2f}s)  {status}')
    if not one:
        print('     GB size', len(G), ' first elements:', G[:4])
    return one

# ---------------------------------------------------------------------------------- Part 0
print('Part 0: control (characteristic 2 versus 0)')
x = symbols('x')
G2, _ = gb([x**2 + 1, x + 1], [x])
G0 = list(groebner([x**2 + 1, x + 1], x, order='grevlex').exprs)
print(f'  GB(x^2+1, x+1) mod 2 = {G2}   over Q = {G0}')
assert G2 == [x + 1] and G0 == [1]

# ---------------------------------------------------------------------------------- Part 1
print('Part 1: Groebner bases over GF(2)')

# System A: three distinct marking parameters t1,t2,t3 of L1, every r_i(al2) = 0.
t1, t2, t3, al2, u12, u13, u23 = symbols('t1 t2 t3 al2 u12 u13 u23')
D1, D2, D3 = al2 + t1, al2 + t2, al2 + t3
A_eqs = [D2 * D3, D1 * D3, D1 * D2,
         (t1 + t2) * u12 + 1, (t1 + t3) * u13 + 1, (t2 + t3) * u23 + 1]
A_gens = [t1, t2, t3, al2, u12, u13, u23]
A_cof = [u13 * u12, u13 * (u23 + u12), u13 * u23, u13 * D3, 1, u13 * D1]
report('A (all three r_i(al2) = 0)', A_eqs, A_gens)
print('     certificate A:', check_cert(A_eqs, A_cof, A_gens))

# Common local data at an L1-marking block P.
s1, s2, al1, kap, kp, c, v, w, y = symbols('s1 s2 al1 kap kp c v w y')
def r(z): return (z + s1) * (z + s2)
e1 = (s1 + s2) * kap + (al1 + al2) * kap + c          # x^1 coefficient, e-component
e0 = s1 * s2 * kap + al1 * al2 * kap + al2 * c        # x^0 coefficient, e-component
gc, gr, ga = c * v + 1, r(al2) * w + 1, (al1 + al2) * y + 1
B_eqs = [e1, e0, gc, gr, ga]
B_gens = [s1, s2, al1, al2, kap, c, v, w, y]
B_cof = [v * y * al1 + v * y * r(al1) * w * al2, v * y + v * y * r(al1) * w,
         1, v * y * r(al1) * kap, v * c]
report('B (one-block, r(al2) != 0)', B_eqs, B_gens)
print('     certificate B:', check_cert(B_eqs, B_cof, B_gens))

# System C: two-block with a second marking direction e' (eigen-polynomial x^2+tq x+nq,
# arbitrary, may equal r); the w_L2 term c2*(x+al1)*e' may be zero.
tq, nq, c2 = symbols('tq nq c2')
f1 = tq * kp + (al1 + al2) * kp + c2
f0 = nq * kp + al1 * al2 * kp + al1 * c2
C_eqs = [e1, e0, f1, f0, gc, gr, ga]
C_gens = B_gens + [kp, tq, nq, c2]
C_cof = B_cof[:2] + [0, 0] + B_cof[2:]
report('C (two-block, second marking)', C_eqs, C_gens)
print('     certificate C:', check_cert(C_eqs, C_cof, C_gens))

# System D: two-block with L1 as only marking: basis (e, f),
# T = [[s1+s2, t12], [0, t22]], N = [[s1 s2, n12], [0, n22]], k_P = (kap, kp), hypothesis kp = 0.
t12, t22, n12, n22 = symbols('t12 t22 n12 n22')
d1 = e1 + t12 * kp
d0 = e0 + n12 * kp
d1f = t22 * kp + (al1 + al2) * kp
d0f = n22 * kp + al1 * al2 * kp
D_gens = B_gens + [kp, t12, t22, n12, n22]
D_eqs = [d1, d0, d1f, d0f, kp, gc, gr, ga]
# e1 = d1 + t12*kp, e0 = d0 + n12*kp
cB = dict(zip(['e1', 'e0', 'gc', 'gr', 'ga'], B_cof))
D_cof = [cB['e1'], cB['e0'], 0, 0, cB['e1'] * t12 + cB['e0'] * n12, cB['gc'], cB['gr'], cB['ga']]
report('D (two-block, only L1, kp = 0)', D_eqs, D_gens)
print('     certificate D:', check_cert(D_eqs, D_cof, D_gens))
report('D without kp = 0 (counter-check)', [d1, d0, d1f, d0f, gc, gr, ga], D_gens, expect_one=False)

# System E: unit relation c^1 at two blocks P (only L1) and Q (only L2) with kp, kq != 0.
# Frame of H1: a = (1,a1,a2), b = (b0,b1,b2); n_H1 = a x b; lift index i in {1,2};
# c_i = b_i + a_i b0, F_P(x) = 1 + (x+b0)(P_i+a_i)/c_i. f-component of SD1 times c_i n(P).
a1, a2, b0, b1, b2, p1, p2, q1, q2 = symbols('a1 a2 b0 b1 b2 p1 p2 q1 q2')
dd0, dd1, s, kq, wc, wP, wQ, ws, zP, zQ, y1, y2 = symbols('dd0 dd1 s kq wc wP wQ ws zP zQ y1 y2')
nH = (a1 * b2 + a2 * b1, a2 * b0 + b2, b1 + a1 * b0)
nP = nH[0] + nH[1] * p1 + nH[2] * p2
nQ = nH[0] + nH[1] * q1 + nH[2] * q2
geo_gens = [a1, a2, b0, b1, b2, p1, p2, q1, q2]
def sd1_f(ci, ai, Pi, nPt, kf):
    return [(ci * nPt * dd1 + s * (Pi + ai)) * kf,
            (ci * nPt * dd0 + s * (ci + b0 * (Pi + ai))) * kf]
def E_system(i):
    ai, bi = (a1, b1) if i == 1 else (a2, b2)
    Pi, Qi = (p1, q1) if i == 1 else (p2, q2)
    ci = bi + ai * b0
    eqs = sd1_f(ci, ai, Pi, nP, kp) + sd1_f(ci, ai, Qi, nQ, kq) + [
        ci * wc + 1, nP * wP + 1, nQ * wQ + 1, s * ws + 1, kp * zP + 1, kq * zQ + 1,
        (p1 + q1) * y1 + (p2 + q2) * y2 + 1]
    gens = geo_gens + [dd0, dd1, s, kp, kq, wc, wP, wQ, ws, zP, zQ, y1, y2]
    return eqs, gens, ci
for i in (1, 2):
    eqs, gens, _ = E_system(i)
    report(f'E (SD1 f-component at P and Q, lift index {i})', eqs, gens)
eqs, gens, _ = E_system(1)
report('E without P != Q (counter-check)', eqs[:-1], gens[:-2], expect_one=False)

# System F: both special blocks with full operator data and SD1 (e- and f-component),
# hypotheses r_P(al2) != 0 and r_Q(al1) != 0 instead of kp, kq != 0.
g0, g1, h0, h1 = symbols('g0 g1 h0 h1')            # Lambda-terms c_L F_{L,P}(x) z_{L,P} on e, e'
sg1, sg2, lam, lamp, cq, vq, wq = symbols('sg1 sg2 lam lamp cq vq wq')
u12_, u22_, m12, m22 = symbols('u12_ u22_ m12 m22')
def rq(z): return (z + sg1) * (z + sg2)
F_K2 = [d1, d0, d1f, d0f,
        (sg1 + sg2) * lam + u12_ * lamp + (al1 + al2) * lam + cq,
        sg1 * sg2 * lam + m12 * lamp + al1 * al2 * lam + al1 * cq,
        u22_ * lamp + (al1 + al2) * lamp,
        m22 * lamp + al1 * al2 * lamp]
def sd1_full(ci, ai, Pi, nPt, ke, kf, G0, G1):
    # c_i n(P) (G0 + G1 x) e = (c_i n(P) d(x) + s c_i F_P(x)) (ke e + kf f)
    A1 = ci * nPt * dd1 + s * (Pi + ai)
    A0 = ci * nPt * dd0 + s * (ci + b0 * (Pi + ai))
    return [ci * nPt * G1 + A1 * ke, ci * nPt * G0 + A0 * ke, A1 * kf, A0 * kf]
def F_system(i):
    ai, bi = (a1, b1) if i == 1 else (a2, b2)
    Pi, Qi = (p1, q1) if i == 1 else (p2, q2)
    ci = bi + ai * b0
    eqs = F_K2 + sd1_full(ci, ai, Pi, nP, kap, kp, g0, g1) + sd1_full(ci, ai, Qi, nQ, lam, lamp, h0, h1) + [
        gc, gr, ga, cq * vq + 1, rq(al1) * wq + 1,
        ci * wc + 1, nP * wP + 1, nQ * wQ + 1, s * ws + 1,
        (p1 + q1) * y1 + (p2 + q2) * y2 + 1]
    gens = (D_gens + [sg1, sg2, lam, lamp, cq, vq, wq, u12_, u22_, m12, m22, g0, g1, h0, h1]
            + geo_gens + [dd0, dd1, s, wc, wP, wQ, ws, y1, y2])
    return eqs, gens
for i in (1, 2):
    eqs, gens = F_system(i)
    report(f'F (combined, lift index {i})', eqs, gens)
print(f'  Part 1 time {time.time() - T0:.1f}s')

# ---------------------------------------------------------------------------------- Part 2
print('Part 2: exhaustive search over GF(4) and GF(8)')
MOD = {2: 0b111, 3: 0b1011}
def tables(m):
    q = 1 << m
    exp, log = [0] * (2 * q), [0] * q
    z = 1
    for k in range(q - 1):
        exp[k] = z; log[z] = k
        z <<= 1
        if z & q: z ^= MOD[m]
    for k in range(q - 1, 2 * q): exp[k] = exp[k - (q - 1)]
    mul = np.zeros((q, q), dtype=np.uint8)
    for a in range(1, q):
        for b in range(1, q):
            mul[a, b] = exp[log[a] + log[b]]
    return q, mul

def grid(q, n):
    # all q^n tuples as n arrays of uint8
    idx = np.indices((q,) * n, dtype=np.uint8).reshape(n, -1)
    return [idx[k] for k in range(n)]

for m in (2, 3):
    q, MUL = tables(m)
    M = lambda a, b: MUL[a, b]
    t = time.time()
    # B: variables s1, s2, al1, al2, kap, c (no normalisation)
    S1, S2, A1, A2, K, C = grid(q, 6)
    E1 = M(S1 ^ S2, K) ^ M(A1 ^ A2, K) ^ C
    E0 = M(M(S1, S2), K) ^ M(M(A1, A2), K) ^ M(A2, C)
    rA2 = M(A2 ^ S1, A2 ^ S2)
    base = (E1 == 0) & (E0 == 0) & (C != 0) & (A1 != A2)
    nB, nB_ctrl = int(np.sum(base & (rA2 != 0))), int(np.sum(base))
    print(f'  GF({q}) B: solutions {nB} (expected 0); without r(al2) != 0: {nB_ctrl}')
    # D: normalised al1 = 0, al2 = 1; variables s1, s2 outer; t12, t22, n12, n22, kap, kp, c inner
    T12, T22, N12, N22, K, KP, C = grid(q, 7)
    nD = nD_ctrl = 0
    for a, b in itertools.product(range(q), repeat=2):
        ra2 = int(MUL[1 ^ a, 1 ^ b])
        if ra2 == 0: continue
        sa = np.uint8(a ^ b); pr = np.uint8(MUL[a, b])
        D1_ = M(sa, K) ^ M(T12, KP) ^ K ^ C
        D0_ = M(pr, K) ^ M(N12, KP) ^ C
        D1f = M(T22, KP) ^ KP
        D0f = M(N22, KP)
        ok = (D1_ == 0) & (D0_ == 0) & (D1f == 0) & (D0f == 0) & (C != 0)
        nD += int(np.sum(ok & (KP == 0)))
        nD_ctrl += int(np.sum(ok))
    print(f'  GF({q}) D (al1=0, al2=1): solutions with kp = 0: {nD} (expected 0); with kp != 0: {nD_ctrl}')
    # E: variables a1 a2 b0 b1 b2 p1 p2 q1 q2, s eliminated (d/s), outer loop over (a1, a2)
    nE = {1: 0, 2: 0}; nE_ctrl = {1: 0, 2: 0}
    B0, B1, B2, P1, P2, Q1, Q2 = grid(q, 7)
    for a1v, a2v in itertools.product(range(q), repeat=2):
        A1v, A2v = np.uint8(a1v), np.uint8(a2v)
        n0 = M(A1v, B2) ^ M(A2v, B1); n1 = M(A2v, B0) ^ B2; n2 = B1 ^ M(A1v, B0)
        nPv = n0 ^ M(n1, P1) ^ M(n2, P2)
        nQv = n0 ^ M(n1, Q1) ^ M(n2, Q2)
        for i in (1, 2):
            ai, bi, Pi, Qi = (A1v, B1, P1, Q1) if i == 1 else (A2v, B2, P2, Q2)
            ci = bi ^ M(ai, B0)
            c1 = M(nQv, Pi ^ ai) == M(nPv, Qi ^ ai)
            c0 = M(nQv, ci ^ M(B0, Pi ^ ai)) == M(nPv, ci ^ M(B0, Qi ^ ai))
            ok = c1 & c0 & (ci != 0) & (nPv != 0) & (nQv != 0)
            nE_ctrl[i] += int(np.sum(ok))
            nE[i] += int(np.sum(ok & ((P1 != Q1) | (P2 != Q2))))
    print(f'  GF({q}) E: solutions with P != Q: index1 {nE[1]}, index2 {nE[2]} (expected 0);'
          f' including P = Q: {nE_ctrl[1]}, {nE_ctrl[2]}')
    print(f'  GF({q}) time {time.time() - t:.1f}s')

print(f'total time {time.time() - T0:.1f}s')
