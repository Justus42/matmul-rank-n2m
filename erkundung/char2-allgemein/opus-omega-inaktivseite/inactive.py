"""Inactive models of 14.3/H6 (rho' = 0) and their normal quotients.

An inactive model is a list of oriented lines (p_i, q_i), i < kappa, and a
subspace K of the formal space F = F_2^{2 kappa} (coordinates a_i = bit 2i,
b_i = bit 2i+1).  The right space is X_in = F / K.  Colour rights:
colour 0: a_i at point p_i, colour 1: b_i at q_i, colour 2: a_i + b_i at
p_i + q_i.  W_{c,P} is the span of the colour-c rights at point P.

check(model) returns all invariants used in the report:
  j, b, rho'-directness, K4, zero rights, f_1, the d_n^in, the r_n^in and
  the identity sum d^in = 7 j - 4 b + sum r_n^in.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import gf2

PTS = range(1, 8)


def nf(n, p):
    return bin(n & p).count('1') & 1


def line_normal(p, q):
    for n in PTS:
        if nf(n, p) == 0 and nf(n, q) == 0:
            return n
    raise ValueError


def rights(i):
    a, b = 1 << (2 * i), 1 << (2 * i + 1)
    return (a, b, a ^ b)


def cells(lines):
    """dict (c, P) -> list of indices."""
    out = {}
    for i, (p, q) in enumerate(lines):
        for c, P in enumerate((p, q, p ^ q)):
            out.setdefault((c, P), []).append(i)
    return out


def tensor(P, x, w):
    """P (x) x in A (x) F as a 3w-bit vector (block k = coordinate k of P)."""
    v = 0
    for k in range(3):
        if P >> k & 1:
            v |= x << (k * w)
    return v


def dim_mod(vecs, Kb):
    """dim of span(vecs) in F / K."""
    b = dict(Kb)
    r = 0
    for v in vecs:
        if gf2.add(b, v):
            r += 1
    return r


def check(lines, Kvecs):
    kappa = len(lines)
    w = 2 * kappa
    Kb = gf2.span(Kvecs)
    dK = len(Kb)
    j = w - dK
    C = cells(lines)
    res = {'kappa': kappa, 'j': j, 'dimK': dK}
    # zero rights
    zero = any(gf2.reduce_vec(Kb, rights(i)[c]) == 0 for i in range(kappa) for c in range(3))
    res['zero_right'] = zero
    # groups
    W = {}
    for (c, P), idx in C.items():
        W[c, P] = [rights(i)[c] for i in idx]
    dims = {cp: dim_mod(v, Kb) for cp, v in W.items()}
    b = sum(dims.values())
    res['b'] = b
    res['bc'] = tuple(sum(d for (c, P), d in dims.items() if c == cc) for cc in range(3))
    # w_c = dim of the colour span in X
    res['wc'] = tuple(dim_mod([x for (c, P), v in W.items() if c == cc for x in v], Kb) for cc in range(3))
    # A (x) K
    AK = gf2.span([tensor(P, k, w) for k in Kb.values() for P in (1, 2, 4)])
    # B^E generators
    BE = [tensor(P, x, w) for (c, P), v in W.items() for x in v]
    dBE = dim_mod(BE, AK)
    res['dim_BE'] = dBE
    res['direct'] = (dBE == b)
    percol = []
    for cc in range(3):
        g = [tensor(P, x, w) for (c, P), v in W.items() if c == cc for x in v]
        percol.append(dim_mod(g, AK) == res['bc'][cc])
    res['rho0'] = all(percol)
    cross = [tensor(q, rights(i)[0], w) for i, (p, q) in enumerate(lines)]
    res['K4'] = (dim_mod(BE + cross, AK) == b + kappa)
    # f_1: no nonzero common vector of two different groups
    keys = sorted(W)
    f1 = True
    for x in range(len(keys)):
        for y in range(x + 1, len(keys)):
            d1, d2 = dims[keys[x]], dims[keys[y]]
            if d1 and d2 and dim_mod(W[keys[x]] + W[keys[y]], Kb) < d1 + d2:
                f1 = False
    res['f1'] = f1
    # normal quotients
    normals = [line_normal(p, q) for (p, q) in lines]
    din = []
    rin = []
    for n in PTS:
        off = [rights(i)[k] for i in range(kappa) if normals[i] != n for k in (0, 1)]
        dimWn = dim_mod(off, Kb)
        din.append(j - dimWn)
        g4 = sum(d for (c, P), d in dims.items() if nf(n, P) == 1)
        rin.append(g4 - dimWn)
    res['d_in'] = tuple(din)
    res['r_in'] = tuple(rin)
    res['sum_d_in'] = sum(din)
    res['identity'] = (sum(din) == 7 * j - 4 * b + sum(rin))
    res['normals'] = tuple(normals)
    # local codes and ker T
    res['Tot'] = sum(len(C[cp]) - dims[cp] for cp in C)
    keys = sorted(C)
    col = []
    for i in range(kappa):
        # image of the triangle of i in the direct sum of the groups (formal, mod K)
        col.append([(cp, rights(i)[cp[0]]) for cp in keys if i in C[cp]])
    # ker T = { S : for each cell, sum of rights in S lies in K }
    # Encode the map F_2^kappa -> (+)_cells F/K by reduced representatives.
    vecs = []
    for i in range(kappa):
        v = 0
        for pos, cp in enumerate(keys):
            if i in C[cp]:
                v |= gf2.reduce_vec(Kb, rights(i)[cp[0]]) << (pos * w)
        vecs.append(v)
    res['k0'] = kappa - gf2.rank(vecs)
    return res
