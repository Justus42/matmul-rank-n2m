"""UC1 + UC2 + UC3 + (C in N) for n = 1, with Delta_f from an actual key selection.

A (x) C is 6-bit (block j = A coordinate j, bits 2j, 2j+1; bit 0 = eps0 gamma,
bit 1 = eps1 gamma).  L in Hom(A, A (x) C) is the triple (L(e0), L(e1), L(e2)).
UC2 (Dot, A section 4.1): a (x) f(L p) + f(p) L(a) in U_C + Delta_f for all f, a, p.
C in N: N cap C = sum_f f(U_C) + Gamma(S_L), Gamma(L) spanned by f(L p) with
f(p) = 0 and f(L p) + f'(L p') with f(p) = f'(p') = 1.
UC3 (relaxed per key): (eps0 N_b, eps1 N_b) = (L(p) + p (x) nu, L(q) + q (x) nu)
modulo U_C for some L in S_L, nu in C.  Keys failing UC3 cannot be active; they
are removed and everything is recomputed (greatest fixpoint).
"""
from kmc import *
from uc1 import AT, fcontract, subs_of, frank
def red(v, piv):
    for b in sorted(piv, reverse=True):
        if v >> b & 1: v ^= piv[b]
    return v
def pivots(vs):
    piv = {}
    for v in vs:
        v = red(v, piv)
        if v:
            b = v.bit_length() - 1
            for bb in list(piv):
                if piv[bb] >> b & 1: piv[bb] ^= v
            piv[b] = v
    return piv
def Lp(L, p):
    r = 0
    for j in range(3):
        if p >> j & 1: r ^= L[j]
    return r
def tensA(a, c):  # a in A (3-bit), c in C (2-bit) -> 6-bit
    r = 0
    for j in range(3):
        if a >> j & 1: r ^= c << (2 * j)
    return r
def dotb(a, b): return (0x96 >> (a & b)) & 1
BASIS_L = [tuple((1 << i) if j == jj else 0 for jj in range(3)) for j in range(3) for i in range(6)]
def solve_SL(UCb, Df):
    """basis of S_L (as tuples) modulo nothing; conditions mod U_C + Delta_f"""
    rows_per_L = []
    pivf = {f: pivots(list(UCb) + list(Df[f])) for f in range(1, 8)}
    for L in BASIS_L:
        vec = []
        for f in range(1, 8):
            for a in (1, 2, 4):
                for p in (1, 2, 4):
                    x = tensA(a, fcontract(f, Lp(L, p)))
                    if dotb(f, p): x ^= Lp(L, a)
                    vec.append(red(x, pivf[f]))
        rows_per_L.append(vec)
    # kernel of the linear map F2^18 -> (6-bit)^63
    n = len(BASIS_L)
    packed = []
    for i in range(n):
        v = 0
        for t, x in enumerate(rows_per_L[i]): v |= x << (6 * t)
        packed.append(v)
    # gaussian elimination tracking combinations
    piv = {}
    kern = []
    for i in range(n):
        v, comb = packed[i], 1 << i
        while v:
            b = v.bit_length() - 1
            if b in piv: v ^= piv[b][0]; comb ^= piv[b][1]
            else: piv[b] = (v, comb); break
        if not v: kern.append(comb)
    out = []
    for comb in kern:
        L = [0, 0, 0]
        for i in range(n):
            if comb >> i & 1:
                for j in range(3): L[j] ^= BASIS_L[i][j]
        out.append(tuple(L))
    return out
DOT = [[bin(a & b).count('1') & 1 for b in range(8)] for a in range(8)]
FC = [[fcontract(f, x) for x in range(64)] for f in range(8)]
def gamma_span(SL, UCb):
    vs = []
    for f in range(1, 8):
        for x in UCb: vs.append(FC[f][x])
    for L in SL:
        img = [Lp(L, p) for p in range(8)]
        one = None
        for f in range(1, 8):
            for p in range(1, 8):
                g = FC[f][img[p]]
                if not DOT[f][p]: vs.append(g)
                elif one is None: one = g
                else: vs.append(g ^ one)
        if rank(vs) == 2: return 2
    return rank(vs)
def uc3_ok(SL, UCb, e0, e1, p, q):
    piv = pivots(list(UCb))
    gens = []
    for L in SL: gens.append((red(Lp(L, p), piv) << 6) | red(Lp(L, q), piv))
    for nu in (1, 2): gens.append((red(tensA(p, nu), piv) << 6) | red(tensA(q, nu), piv))
    tgt = (red(e0, piv) << 6) | red(e1, piv)
    return rank(gens + [tgt]) == rank(gens)
