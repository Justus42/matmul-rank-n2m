#!/usr/bin/env python3
# Checks for claudecode-a9-se9-system.md (A9, characteristic 2, rho = 3, triple (6,3,1),
# outer form K4 with isolated one-block).
#
# The report reduces the SE9 system to the quotient equations RE5 at the four K4 nodes.
# At a node X (two-block, three Lambda-edges XY with marking parameter tau_{XY,X} = gamma_Y)
# the full block equation of RE1 reads, with a free k-coefficient B_X(x) = b1 x + b0,
#       sum_j c_j (x + g_j) z_j = (b1 x + b0) k_X          (z_j = marking directions at X)
# Normalised basis of X_X: z1 = (1,0), z2 = (0,1), z3 = (p,q), p q != 0 (the scalings of
# the z_j are absorbed into c_j; this changes no dimension and no support).
#
#   Part 0  control: sympy really computes in characteristic 2
#   Part 1  Groebner bases over GF(2) (sympy, modulus=2) for the local node systems
#           N0 (node outside K), N1 (local solution space has dimension <= 1),
#           N2 (generic k_X: full support), N3 (k_X parallel to a marking: unit support);
#           explicit certificates (cofactors) for N0
#   Part 2  exhaustive search over GF(4) and GF(8):
#           2a  all local node data (normalised z, all k_X, all ordered distinct gamma)
#           2b  the global lemma: all 4-tuples of admissible local lines v_X, dim N <= 2
#   Part 3  counter-checks: drop one hypothesis, the system becomes solvable
#   Part 4  reach: the other outer forms of SE1, generic random data over GF(2^16)
# Inequations enter via auxiliary variables (u*f + 1 = 0). Part 4 uses a fixed random seed.
import sys, time, itertools, random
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
        print('     GB size', len(G), ' first elements:', G[:3])
    return one

# ---------------------------------------------------------------------------------- Part 0
print('Part 0: control (characteristic 2 versus 0)')
x = symbols('x')
G2, _ = gb([x**2 + 1, x + 1], [x])
G0 = list(groebner([x**2 + 1, x + 1], x, order='grevlex').exprs)
print(f'  GB(x^2+1, x+1) mod 2 = {G2}   over Q = {G0}')
assert G2 == [x + 1] and G0 == [1]

# ---------------------------------------------------------------------------------- Part 1
print('Part 1: Groebner bases over GF(2), local node systems')
p, q, k1, k2, g1, g2, g3 = symbols('p q k1 k2 g1 g2 g3')
c1, c2, c3, d1, d2, d3, b1, b0, e1, e0 = symbols('c1 c2 c3 d1 d2 d3 b1 b0 e1 e0')
wp, wq, y12, y13, y23, m, u, v1, v2, v3 = symbols('wp wq y12 y13 y23 m u v1 v2 v3')

def node_eqs(c, B1, B0, K1, K2):
    # x-coefficient and constant coefficient of sum_j c_j (x+g_j) z_j + (B1 x + B0) k = 0
    a1_, a2_, a3_ = c
    return [a1_ + a3_ * p + B1 * K1, a2_ + a3_ * q + B1 * K2,
            g1 * a1_ + g3 * a3_ * p + B0 * K1, g2 * a2_ + g3 * a3_ * q + B0 * K2]

INEQ = [p * wp + 1, q * wq + 1, (g1 + g2) * y12 + 1, (g1 + g3) * y13 + 1, (g2 + g3) * y23 + 1]
IGEN = [wp, wq, y12, y13, y23]
C, D = (c1, c2, c3), (d1, d2, d3)

# N0: node outside K (k_X = 0): every solution c is zero. Three cases c_j != 0.
N0_gens = [p, q, g1, g2, g3, c1, c2, c3] + IGEN + [u]
N0_base = node_eqs(C, 0, 0, 0, 0)
f1, f2, f3, f4 = N0_base
f5, f6, f7, f8, f9 = INEQ
def telescoping(lin, ineq_idx, eqs):
    # sum lin[i]*eqs[i] = prod_{j in ineq_idx} (eqs[j] + 1)  ==>  cofactors for 1 (char 2)
    cof = list(lin)
    for t, j in enumerate(ineq_idx):
        rest = 1
        for jj in ineq_idx[t + 1:]:
            rest = rest * (eqs[jj] + 1)
        cof[j] = cof[j] + rest
    return cof
for j, cj in enumerate(C):
    eqs = N0_base + INEQ + [cj * u + 1]
    ok = report(f'N0 (k_X = 0, c{j+1} != 0)', eqs, N0_gens)
    f10 = eqs[-1]
    zero = [0] * len(eqs)
    if j == 2:    # y13 wp u (g1 f1 + f3) = (f8+1)(f5+1)(f10+1)
        lin = zero[:]; lin[0] = y13 * wp * u * g1; lin[2] = y13 * wp * u
        cof = telescoping(lin, [7, 4, 9], eqs)
    elif j == 0:  # y13 u (g3 f1 + f3) = (f8+1)(f10+1)
        lin = zero[:]; lin[0] = y13 * u * g3; lin[2] = y13 * u
        cof = telescoping(lin, [7, 9], eqs)
    else:         # y23 u (g3 f2 + f4) = (f9+1)(f10+1)
        lin = zero[:]; lin[1] = y23 * u * g3; lin[3] = y23 * u
        cof = telescoping(lin, [8, 9], eqs)
    print(f'     certificate N0 c{j+1}:', check_cert(eqs, cof, N0_gens))

# N1: two solutions c, d (own k-coefficients) are linearly dependent: every 2x2 minor vanishes.
N1_gens = [p, q, k1, k2, g1, g2, g3] + list(C) + list(D) + [b1, b0, e1, e0] + IGEN + [m]
def N1_system(i, j, ineq=INEQ, gens=N1_gens):
    eqs = node_eqs(C, b1, b0, k1, k2) + node_eqs(D, e1, e0, k1, k2) + list(ineq) + [
        m * (C[i] * D[j] + C[j] * D[i]) + 1]
    return eqs, gens
for (i, j) in [(0, 1), (0, 2), (1, 2)]:
    eqs, gens = N1_system(i, j)
    report(f'N1 (dim N_X <= 1, minor {i+1}{j+1})', eqs, gens)

# N2: k_X parallel to none of z1, z2, z3: a solution with one zero entry is zero.
KGEN = [k2 * v1 + 1, k1 * v2 + 1, (k1 * q + k2 * p) * v3 + 1]
N2_gens = [p, q, k1, k2, g1, g2, g3] + list(C) + [b1, b0] + IGEN + [v1, v2, v3, u]
for j in range(3):
    for l in range(3):
        if l == j: continue
        eqs = node_eqs(C, b1, b0, k1, k2) + INEQ + KGEN + [C[j], C[l] * u + 1]
        report(f'N2 (k generic, c{j+1} = 0, c{l+1} != 0)', eqs, N2_gens)

# N3: k_X parallel to z_j: every solution is supported on edge j.
N3_gens = [p, q, k1, k2, g1, g2, g3] + list(C) + [b1, b0] + IGEN + [u]
PAR = [k2, k1, k1 * q + k2 * p]      # det(k, z_j) = 0
for j in range(3):
    for l in range(3):
        if l == j: continue
        eqs = node_eqs(C, b1, b0, k1, k2) + INEQ + [PAR[j], C[l] * u + 1]
        report(f'N3 (k parallel z{j+1}, c{l+1} != 0)', eqs, N3_gens)
print(f'  Part 1 time {time.time() - T0:.1f}s')

# ---------------------------------------------------------------------------------- Part 2
print('Part 2: exhaustive search over GF(4) and GF(8)')
MOD = {1: 0b11, 2: 0b111, 3: 0b1011}
def tables(mdeg):
    qq = 1 << mdeg
    exp, log = [0] * (2 * qq), [0] * qq
    z = 1
    for t in range(qq - 1):
        exp[t] = z; log[z] = t
        z <<= 1
        if z & qq: z ^= MOD[mdeg]
    for t in range(qq - 1, 2 * qq): exp[t] = exp[t - (qq - 1)]
    mul = np.zeros((qq, qq), dtype=np.uint8)
    inv = np.zeros(qq, dtype=np.uint8)
    for a in range(1, qq):
        inv[a] = exp[(qq - 1 - log[a]) % (qq - 1)]
        for b in range(1, qq):
            mul[a, b] = exp[log[a] + log[b]]
    return qq, mul, inv

def batch_rank(Mat, MUL, INV):
    # Mat: (n, r, c) uint8 over GF(2^m); returns ranks (n,)
    Mat = Mat.copy()
    n, r, c = Mat.shape
    rank = np.zeros(n, dtype=np.int64)
    used = np.zeros((n, r), dtype=bool)
    ar = np.arange(n)
    for col in range(c):
        cand = (Mat[:, :, col] != 0) & ~used
        has = cand.any(axis=1)
        piv = np.argmax(cand, axis=1)
        idx = ar[has]; pr = piv[has]
        if idx.size == 0: continue
        prow = Mat[idx, pr, :]                                   # (h, c)
        prow = MUL[INV[prow[:, col]][:, None], prow]             # normalise
        Mat[idx, pr, :] = prow
        used[idx, pr] = True
        rank[idx] += 1
        fac = Mat[idx, :, col].copy()                            # (h, r)
        fac[np.arange(idx.size), pr] = 0
        Mat[idx] ^= MUL[fac[:, :, None], prow[:, None, :]]
    return rank

def grid(qq, n):
    idx = np.indices((qq,) * n, dtype=np.uint8).reshape(n, -1)
    return [idx[t] for t in range(n)]

def local_rows(MUL, G1, G2, G3, P, Q, K1, K2, extra):
    # unknowns (c1, c2, c3, b1, b0); rows of node_eqs; extra: list of unit rows on c_j
    n = G1.size
    Z = np.zeros(n, dtype=np.uint8); O = np.ones(n, dtype=np.uint8)
    rows = [[O, Z, P, K1, Z], [Z, O, Q, K2, Z],
            [G1, Z, MUL[G3, P], Z, K1], [Z, G2, MUL[G3, Q], Z, K2]]
    for j in extra:
        rows.append([O if t == j else Z for t in range(3)] + [Z, Z])
    return np.stack([np.stack(r, axis=1) for r in rows], axis=1)

def local_dim(MUL, INV, data, extra=()):
    G1, G2, G3, P, Q, K1, K2 = data
    full = batch_rank(local_rows(MUL, G1, G2, G3, P, Q, K1, K2, extra), MUL, INV)
    kb = ((K1 != 0) | (K2 != 0)).astype(np.int64) * 2           # rank of the b-columns
    return (5 - full) - (2 - kb)                                 # dim of projection to c

for mdeg in (2, 3):
    qq, MUL, INV = tables(mdeg)
    t = time.time()
    G1, G2, G3, P, Q, K1, K2 = grid(qq, 7)
    dist = (G1 != G2) & (G1 != G3) & (G2 != G3)
    pq = (P != 0) & (Q != 0)
    sel = dist & pq
    data = [a[sel] for a in (G1, G2, G3, P, Q, K1, K2)]
    G1s, G2s, G3s, Ps, Qs, K1s, K2s = data
    dimN = local_dim(MUL, INV, data)
    kzero = (K1s == 0) & (K2s == 0)
    det = [K2s, K1s, MUL[K1s, Qs] ^ MUL[K2s, Ps]]                # det(k, z_j)
    par = [(dd == 0) & ~kzero for dd in det]
    gen = ~kzero & ~par[0] & ~par[1] & ~par[2]
    print(f'  GF({qq}) 2a local: cases {dimN.size}; max dim N_X = {dimN.max()} (expected 1);'
          f' dim 1 occurs {int(np.sum(dimN == 1))} times')
    print(f'      k_X = 0: max dim {dimN[kzero].max()} (expected 0)')
    ok_gen = True
    for j in range(3):
        dj = local_dim(MUL, INV, data, extra=(j,))
        ok_gen &= bool(np.all(dj[gen] == 0))
    print(f'      k_X generic: a solution with one zero entry is zero: {ok_gen};'
          f' dim 1 there in {int(np.sum(dimN[gen] == 1))} of {int(np.sum(gen))} cases')
    ok_par = True
    for j in range(3):
        others = tuple(l for l in range(3) if l != j)
        dsub = local_dim(MUL, INV, data, extra=others)
        ok_par &= bool(np.all(dsub[par[j]] == dimN[par[j]]))
        ok_par &= bool(np.all(dimN[par[j]] == 1))
    print(f'      k_X parallel z_j: N_X = unit line on edge j: {ok_par}')
    # counter-checks (Part 3, computed here with the same tables)
    selc = pq & ~dist
    dc = local_dim(MUL, INV, [a[selc] for a in (G1, G2, G3, P, Q, K1, K2)])
    selp = dist & ~pq
    dp = local_dim(MUL, INV, [a[selp] for a in (G1, G2, G3, P, Q, K1, K2)])
    print(f'      counter-check gamma not distinct: max dim N_X = {dc.max()} ({int(np.sum(dc >= 2))} cases with dim >= 2)')
    print(f'      counter-check p q = 0 (dependent directions): max dim N_X = {dp.max()} ({int(np.sum(dp >= 2))} cases)')
    print(f'      GF({qq}) 2a time {time.time() - t:.1f}s')

# 2b: global lemma. Edges of K4: AB AC AD BC BD CD; node -> its three edges.
EDGES = ['AB', 'AC', 'AD', 'BC', 'BD', 'CD']
NODE_EDGES = {X: [EDGES.index(e) for e in EDGES if X in e] for X in 'ABCD'}
def admissible_lines(qq):
    # 0, all lines with full support (normalised first entry 1), unit lines
    L = [(0, 0, 0)]
    L += [(1, a, b) for a in range(1, qq) for b in range(1, qq)]
    L += [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    return L
def node_constraint_rows(v, edges, MUL):
    rows = []
    a, b, c = edges
    if v == (0, 0, 0):
        for e in edges:
            r = [0] * 6; r[e] = 1; rows.append(r)
    else:
        v1_, v2_, v3_ = v
        for (i, j, vi, vj) in [(a, b, v1_, v2_), (a, c, v1_, v3_), (b, c, v2_, v3_)]:
            r = [0] * 6; r[i] = vj; r[j] = vi; rows.append(r)   # vj c_i + vi c_j = 0
    return rows

for mdeg in (1, 2, 3):
    qq, MUL, INV = tables(mdeg)
    t = time.time()
    Ls = admissible_lines(qq)
    blocks = {X: np.array([node_constraint_rows(v, NODE_EDGES[X], MUL) for v in Ls], dtype=np.uint8)
              for X in 'ABCD'}
    nL = len(Ls)
    maxdim = 0; count = {0: 0, 1: 0, 2: 0, 3: 0}
    dim2_ok = True
    for ia in range(nL):
        IB, IC, ID = [a.ravel() for a in np.indices((nL, nL, nL))]
        Mat = np.concatenate([np.broadcast_to(blocks['A'][ia], (IB.size, 3, 6)),
                              blocks['B'][IB], blocks['C'][IC], blocks['D'][ID]], axis=1)
        dims = 6 - batch_rank(Mat, MUL, INV)
        maxdim = max(maxdim, int(dims.max()))
        for dd in range(4): count[dd] += int(np.sum(dims == dd))
        # every dim-2 configuration: all four nodes unit lines forming a perfect matching
        for kk in np.nonzero(dims == 2)[0]:
            conf = [Ls[ia], Ls[IB[kk]], Ls[IC[kk]], Ls[ID[kk]]]
            if any(sum(1 for w in vv if w) != 1 for vv in conf):
                dim2_ok = False; continue
            pts = [NODE_EDGES[X][vv.index(1) if 1 in vv else [w != 0 for w in vv].index(True)]
                   for X, vv in zip('ABCD', conf)]
            if sorted(pts) not in ([0, 0, 5, 5], [1, 1, 4, 4], [2, 2, 3, 3]):
                dim2_ok = False
    print(f'  GF({qq}) 2b global: {nL}^4 = {nL**4} configurations; max dim N = {maxdim} (expected 2);'
          f' counts by dim {count}; every dim-2 case is a perfect matching of unit lines: {dim2_ok}'
          f'  ({time.time() - t:.1f}s)')

# ---------------------------------------------------------------------------------- Part 3
print('Part 3: counter-checks (Groebner); the exhaustive ones are printed in Part 2')
ineq_no12 = [e for e in INEQ if e != (g1 + g2) * y12 + 1]
gens_no12 = [g for g in N1_gens if g != y12]
eqs, gens = N1_system(0, 1, ineq_no12, gens_no12)
report('N1 minor 12 without g1 != g2 (stays empty, see report)', eqs, gens, expect_one=True)
eqs, gens = N1_system(0, 2, ineq_no12, gens_no12)
report('N1 minor 13 without g1 != g2', eqs, gens, expect_one=False)
ineq_nop = [e for e in INEQ if e != p * wp + 1]
gens_nop = [g for g in N1_gens if g != wp]
eqs, gens = N1_system(1, 2, ineq_nop, gens_nop)
report('N1 minor 23 without p != 0 (z3 parallel z2 allowed)', eqs, gens, expect_one=False)
eqs = N0_base + [p * wp + 1, q * wq + 1, c3 * u + 1]
report('N0 c3 without distinct gammas', eqs, [p, q, g1, g2, g3, c1, c2, c3, wp, wq, u], expect_one=False)
print(f'  Part 1-3 time {time.time() - T0:.1f}s')

# ---------------------------------------------------------------------------------- Part 4
print('Part 4: reach, the six outer forms of SE1, generic random data over GF(2^16)')
POLY16 = 0x1100B
EXP = [0] * (2 * 65535 + 2); LOG = [0] * 65536
zz = 1
for t in range(65535):
    EXP[t] = zz; LOG[zz] = t
    zz <<= 1
    if zz & 0x10000: zz ^= POLY16
    if zz == 1 and t < 65534: raise SystemExit('polynomial not primitive')
for t in range(65535, len(EXP)): EXP[t] = EXP[t - 65535]
def fm(a, b): return 0 if a == 0 or b == 0 else EXP[LOG[a] + LOG[b]]
def finv(a): return EXP[(65535 - LOG[a]) % 65535]
def rank_list(M):
    M = [r[:] for r in M]; rk = 0; ncol = len(M[0]) if M else 0
    for col in range(ncol):
        pr = next((i for i in range(rk, len(M)) if M[i][col]), None)
        if pr is None: continue
        M[rk], M[pr] = M[pr], M[rk]
        iv = finv(M[rk][col]); M[rk] = [fm(iv, a) for a in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col]:
                f = M[i][col]; M[i] = [a ^ fm(f, b) for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk
rng = random.Random(20261209)
def rnz(): return rng.randrange(1, 65536)

# outer forms: two-block nodes with their edges; leaves impose no condition (worst case:
# a leaf in K, or a leaf on a defect line H, whose block term couples c_L with c_H)
FORMS = {
    'K2, leaves 3+2':            {'A': ['AB', 'a1', 'a2', 'a3'], 'B': ['AB', 'b1', 'b2']},
    'K3, leaves 1+1+1':          {'A': ['AB', 'AC', 'a1'], 'B': ['AB', 'BC', 'b1'], 'C': ['AC', 'BC', 'c1']},
    'K3, leaves 2+1+0':          {'A': ['AB', 'AC', 'a1', 'a2'], 'B': ['AB', 'BC', 'b1'], 'C': ['AC', 'BC']},
    'K4, isolated one-block':    {'A': ['AB', 'AC', 'AD'], 'B': ['AB', 'BC', 'BD'], 'C': ['AC', 'BC', 'CD'],
                                  'D': ['AD', 'BD', 'CD']},
    'K4-e, leaf at degree 3':    {'A': ['AB', 'AC', 'AD', 'a1'], 'B': ['AB', 'BC', 'BD'], 'C': ['AC', 'BC'],
                                  'D': ['AD', 'BD']},
    'K4-e, leaf at degree 2':    {'A': ['AB', 'AC', 'AD'], 'B': ['AB', 'BC', 'BD'], 'C': ['AC', 'BC', 'c1'],
                                  'D': ['AD', 'BD']},
}
def distinct_taus(X, es):
    while True:
        ts = [rnz() for _ in es]
        if len(set(ts)) == len(ts): return ts
def set_partitions(items):
    if not items:
        yield []; return
    first, rest = items[0], items[1:]
    for part in set_partitions(rest):
        yield [[first]] + part
        for i in range(len(part)):
            yield part[:i] + [[first] + part[i]] + part[i + 1:]
def form_dim(form, pattern, gam):
    edges = sorted({e for es in form.values() for e in es})
    assert len(edges) == 6
    nodes = list(form)
    ncols = 6 + 2 * len(nodes)
    M = []; Mb = []
    for ni, X in enumerate(nodes):
        es = form[X]
        zs = [(1, 0), (0, 1)] + [(rnz(), rnz()) for _ in es[2:]]
        taus = gam(X, es)
        mode = pattern[ni]
        if mode == 'out': k = (0, 0)
        elif mode == 'gen': k = (rnz(), rnz())
        else:
            s = rnz(); k = (fm(s, zs[mode][0]), fm(s, zs[mode][1]))
        for comp in range(2):
            for coeff in range(2):           # 0: x-coefficient, 1: constant coefficient
                r = [0] * ncols
                for j, e in enumerate(es):
                    val = zs[j][comp] if coeff == 0 else fm(taus[j], zs[j][comp])
                    r[edges.index(e)] ^= fm(scale[(X, e)], val)
                r[6 + 2 * ni + coeff] = k[comp]
                M.append(r)
    full = rank_list(M)
    bcols = rank_list([r[6:] for r in M])
    return (ncols - full) - (2 * len(nodes) - bcols)

summary = {}
for name, form in FORMS.items():
    nodes = list(form)
    modes = [['out', 'gen'] + list(range(len(form[X]))) for X in nodes]
    worst = 0; bad = []
    for pattern in itertools.product(*modes):
        dmin = None
        for trial in range(2):
            scale = {(X, e): rnz() for X in nodes for e in form[X]}
            if name.startswith('K4,'):
                gvals = {X: rnz() for X in nodes}
                while len(set(gvals.values())) < 4: gvals = {X: rnz() for X in nodes}
                gam = lambda X, es: [gvals[e.replace(X, '')] for e in es]
            else:
                gam = distinct_taus
            dd = form_dim(form, pattern, gam)
            dmin = dd if dmin is None else min(dmin, dd)
        worst = max(worst, dmin)
        if dmin >= 3: bad.append(pattern)
    summary[name] = (worst, bad)
    print(f'  {name}: patterns {len(list(itertools.product(*modes)))}, generic max dim N = {worst};'
          f' patterns with dim >= 3: {len(bad)} {bad[:4]}')
print(f'  Part 4 (distinct tau) time {time.time() - T0:.1f}s')

# 4b: the same, but the marking parameters tau_{L,X} at a node may coincide (any set partition
# of the edges at each node); not for K4, where ZA6 gives distinct gamma_Y.
print('Part 4b: reach with coinciding marking parameters at the nodes (generic otherwise)')
for name, form in FORMS.items():
    if name.startswith('K4,'): continue
    nodes = list(form)
    modes = [['out', 'gen'] + list(range(len(form[X]))) for X in nodes]
    parts = [list(set_partitions(list(range(len(form[X]))))) for X in nodes]
    worst = 0; nbad = 0; ntot = 0; bad_examples = []
    bad_needs_coincidence = True
    for pattern in itertools.product(*modes):
        for pp in itertools.product(*parts):
            ntot += 1
            def gam(X, es, pp=pp):
                part = pp[nodes.index(X)]
                vals = distinct_taus(X, part)
                ts = [0] * len(es)
                for bi, blk in enumerate(part):
                    for j in blk: ts[j] = vals[bi]
                return ts
            dmin = None
            for trial in range(2):
                scale = {(X, e): rnz() for X in nodes for e in form[X]}
                dd = form_dim(form, pattern, gam)
                dmin = dd if dmin is None else min(dmin, dd)
            worst = max(worst, dmin)
            if dmin >= 3:
                nbad += 1
                if len(bad_examples) < 3: bad_examples.append((pattern, pp))
    print(f'  {name}: cases {ntot}, generic max dim N = {worst}; cases with dim >= 3: {nbad};'
          f' examples {bad_examples}')
print(f'total time {time.time() - T0:.1f}s')
