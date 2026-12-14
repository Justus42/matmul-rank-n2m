#!/usr/bin/env python3
"""Positive control: profile (rho, l, h, delta, dim D) of the generic slice of
real <4,2,5> schemes, Yang's Eq. (1), Lemma 11, Lemma 14, the star bound (S),
strong normalization (SN) over the algebraic closure, the identities (8), and,
for schemes with a common kernel, the return identity (R), the quadric closure
(QS) and the Koszul bound (K).  Everything is exact modulo p = 2^31 - 1 at a
random inner point z (a randomized stand-in for the transcendental z).

Schemes: the 32-product scheme (FMM catalogue, AlphaEvolve), the classical
40-product scheme, and direct sums of Hopcroft-Kerr pieces from the catalogue:
  34 = <4,2,2>(14) + <4,2,3>(20)   (split of the m side)
  34b = <4,2,1>(8, classical) + <4,2,4>(26)   (split of the m side)
  36 = <2,2,5>(18) + <2,2,5>(18)   (split of the n side)
"""
import bz2
import itertools
import os
import random
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib425 import (P, fetch, parse_maple_tensor, brent_defect, to_format,
                    Slice, rank, nullspace, rref, inv, had, rand_vec, unit_vec)

CACHE = os.environ.get('FMM_CACHE', '/tmp/fmm-cache')
n, m = 4, 5
p = P


def catalogue(name):
    raw, sha = fetch(f'https://fmm.univ-lille.fr/{name}_tensor.mpl.bz2', CACHE)
    dims, triads = parse_maple_tensor(bz2.decompress(raw).decode())
    assert brent_defect(dims, triads) == 0
    return dims, triads, sha


def zeros(r, c):
    return [[Fraction(0)] * c for _ in range(r)]


def classical(a, b, c):
    """tr(XYZ) = sum_{ijk} X_ij Y_jk Z_ki, format (a,b,c)."""
    out = []
    for i in range(a):
        for j in range(b):
            for k in range(c):
                U, V, Wm = zeros(a, b), zeros(b, c), zeros(c, a)
                U[i][j] = V[j][k] = Wm[k][i] = Fraction(1)
                out.append((U, V, Wm))
    return out


def dsum_m(t1, m1, t2, m2, nn=4):
    """<nn,2,m1> + <nn,2,m2> -> <nn,2,m1+m2> (Y = [Y1 Y2], Z = [Z1; Z2])."""
    M = m1 + m2
    out = []
    for off, mm, ts in ((0, m1, t1), (m1, m2, t2)):
        for U, V, Wm in ts:
            V2, W2 = zeros(2, M), zeros(M, nn)
            for j in range(2):
                for k in range(mm):
                    V2[j][off + k] = V[j][k]
            for k in range(mm):
                for i in range(nn):
                    W2[off + k][i] = Wm[k][i]
            out.append(([row[:] for row in U], V2, W2))
    return out


def dsum_n(t1, n1, t2, n2, mm=5):
    """<n1,2,mm> + <n2,2,mm> -> <n1+n2,2,mm> (X = [X1; X2], Z = [Z1 Z2])."""
    N = n1 + n2
    out = []
    for off, nn, ts in ((0, n1, t1), (n1, n2, t2)):
        for U, V, Wm in ts:
            U2, W2 = zeros(N, 2), zeros(mm, N)
            for i in range(nn):
                for j in range(2):
                    U2[off + i][j] = U[i][j]
            for k in range(mm):
                for i in range(nn):
                    W2[k][off + i] = Wm[k][i]
            out.append((U2, [row[:] for row in V], W2))
    return out


def build_schemes():
    S = {}
    d, t, sha = catalogue('2x4x5')
    S['32 (AlphaEvolve)'] = to_format(d, t, (4, 2, 5))[1]
    S['40 (klassisch)'] = classical(4, 2, 5)
    d, t, _ = catalogue('2x2x4'); t422 = to_format(d, t, (4, 2, 2))[1]
    d, t, _ = catalogue('2x3x4'); t423 = to_format(d, t, (4, 2, 3))[1]
    S['34 = 422(14) + 423(20)'] = dsum_m(t422, 2, t423, 3)
    d, t, _ = catalogue('2x4x4'); t424 = to_format(d, t, (4, 2, 4))[1]
    S['34b = 421(8) + 424(26)'] = dsum_m(classical(4, 2, 1), 1, t424, 4)
    d, t, _ = catalogue('2x2x5'); t225 = to_format(d, t, (2, 2, 5))[1]
    S['36 = 225(18) + 225(18)'] = dsum_n(t225, 2, t225, 2)
    for k, v in S.items():
        assert brent_defect((4, 2, 5), v) == 0, k
    return S


# ------------------------------------------------------------ slice data

def fmat(sl, x):
    """columns f_x(e_k) = a(x) * b(e_k), as an r x m row-list."""
    ax = sl.a(x)
    return [[ax[t] * sl.B[t][k] % p for k in range(m)] for t in range(sl.r)]


def hcat(*Ms):
    return [sum((M[i] for M in Ms), []) for i in range(len(Ms[0]))]


def neg(M):
    return [[(-v) % p for v in row] for row in M]


def Z(r, c):
    return [[0] * c for _ in range(r)]


def profile(sl, x0, basis, xs_rho):
    r = sl.r
    J = fmat(sl, x0)
    f = [fmat(sl, x) for x in basis]
    l = rank(hcat(J, *f)) - m
    # H(u,v,w) = (f2u+f3v, -f1u+f3w, -f1v-f2w) modulo J^3
    f1, f2, f3 = f
    rows = []
    blocks = [[f2, f3, Z(r, m)], [neg(f1), Z(r, m), f3], [Z(r, m), neg(f1), neg(f2)]]
    for bi, brow in enumerate(blocks):
        Jb = [J if bj == bi else Z(r, m) for bj in range(3)]
        rows += hcat(*brow, *Jb)
    h = rank(rows) - 3 * m
    ranks = [rank(hcat(J, fmat(sl, x))) - m for x in xs_rho]
    rho = max(ranks)
    # delta at a direction of maximal rank (first of xs_rho with max rank)
    x1 = xs_rho[ranks.index(rho)]
    ker = nullspace(hcat(fmat(sl, x1), neg(J)))
    Nbasis = [v[:m] for v in ker]
    dimN = rank(Nbasis) if Nbasis else 0
    imgs = []
    for e in range(n):
        fe = fmat(sl, unit_vec(n, e))
        for y in Nbasis:
            imgs.append([sum(fe[t][k] * y[k] for k in range(m)) % p for t in range(r)])
    delta = (rank(J_cols_plus(J, imgs)) - m) if imgs else 0
    # common kernel D: y with f_i(y) in J for i = 1,2,3
    sysrows = []
    for i in range(3):
        Jb = [neg(J) if j == i else Z(r, m) for j in range(3)]
        sysrows += hcat(f[i], *Jb)
    kerD = nullspace(sysrows)
    Dbasis = [v[:m] for v in kerD]
    dimD = rank(Dbasis) if Dbasis else 0
    return dict(rho=rho, l=l, h=h, delta=delta, dimN=dimN, dimD=dimD,
                Dbasis=Dbasis, ranks=ranks)


def J_cols_plus(J, vecs):
    """rows of [J | vecs as columns]."""
    return [J[t] + [v[t] for v in vecs] for t in range(len(J))]


# ------------------------------------------------------------ (SN) over closure

def sn_closure(sl):
    """SN fails over the algebraic closure iff some S has rk A_S < n and
    rk B_{complement} < m.  Maximal S with rk A_S <= n-1 are the hyperplane
    flats spanned by the A_t (if the A_t span X^*)."""
    A, B, r = sl.A, sl.B, sl.r
    if rank(A) < n or rank(B) < m:
        return False, 'a or b not injective'
    seen = set()
    for i, j, k in itertools.combinations(range(r), 3):
        M3 = [A[i], A[j], A[k]]
        if rank(M3) < 3:
            continue
        nv = nullspace(M3)[0]          # normal vector of the hyperplane
        S = frozenset(t for t in range(r) if sum(a * b for a, b in zip(A[t], nv)) % p == 0)
        if S in seen:
            continue
        seen.add(S)
        comp = [B[t] for t in range(r) if t not in S]
        if not comp or rank(comp) < m:
            return False, f'flat {sorted(S)}'
    return True, f'{len(seen)} hyperplane flats checked'


# ------------------------------------------------------------ identities (8)

def check_8(sl, rng):
    x, y = rand_vec(n, rng=rng), rand_vec(m, rng=rng)
    ax, by = sl.a(x), sl.b(y)
    adx = [sum(sl.Adot[t][i] * x[i] for i in range(n)) % p for t in range(sl.r)]
    bdy = [sum(sl.Bdot[t][k] * y[k] for k in range(m)) % p for t in range(sl.r)]
    xyT = [[x[i] * y[k] % p for k in range(m)] for i in range(n)]
    mxyT = [[(-v) % p for v in row] for row in xyT]
    zero = [[0] * m for _ in range(n)]
    return (sl.W(had(ax, by)) == zero, sl.W(had(adx, by)) == xyT,
            sl.W(had(ax, bdy)) == mxyT)


# ------------------------------------------------------------ dual numbers

def dmul(a, b):
    return ((a[0] * b[0]) % p, (a[0] * b[1] + a[1] * b[0]) % p)


def dinv(a):
    i0 = inv(a[0])
    return (i0, (-a[1] * i0 * i0) % p)


def dsub(a, b):
    return ((a[0] - b[0]) % p, (a[1] - b[1]) % p)


def nullspace_dual(M):
    """Nullspace basis over F_p[eps]/eps^2; entries are pairs.  Free variables
    are set to the constant 1, so each basis vector is the expansion of a
    rational function of z (pivot entries must be units)."""
    M = [row[:] for row in M]
    rows, cols = len(M), len(M[0])
    piv, r = [], 0
    for c in range(cols):
        k = next((i for i in range(r, rows) if M[i][c][0]), None)
        if k is None:
            # all real parts zero below r in this column; for a generic point
            # the eps parts vanish too (checked)
            assert all(M[i][c] == (0, 0) for i in range(r, rows)), 'non-generic'
            continue
        M[r], M[k] = M[k], M[r]
        iv = dinv(M[r][c])
        M[r] = [dmul(v, iv) for v in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != (0, 0):
                fct = M[i][c]
                M[i] = [dsub(v, dmul(fct, w)) for v, w in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == rows:
            break
    free = [c for c in range(cols) if c not in piv]
    basis = []
    for fcol in free:
        x = [(0, 0)] * cols
        x[fcol] = (1, 0)
        for i, c in enumerate(piv):
            x[c] = ((-M[i][fcol][0]) % p, (-M[i][fcol][1]) % p)
        basis.append(x)
    return basis


def dual_fmat(sl, x):
    ax = sl.a(x)
    adx = [sum(sl.Adot[t][i] * x[i] for i in range(n)) % p for t in range(sl.r)]
    return [[(ax[t] * sl.B[t][k] % p, (adx[t] * sl.B[t][k] + ax[t] * sl.Bdot[t][k]) % p)
             for k in range(m)] for t in range(sl.r)]


def check_R(sl, x0, basis):
    """For a scheme with dim D >= 1: build y in D(z) as a rational function,
    mu = b(y)/a(x0), E with b(Ex) = mu*a(x), and test (R) on all pairs of
    standard basis vectors; then the rank of mu*Sym^2(a) (QS)."""
    r = sl.r
    J = dual_fmat(sl, x0)
    f = [dual_fmat(sl, x) for x in basis]
    zr = [[(0, 0)] * m for _ in range(r)]
    negJ = [[((-v[0]) % p, (-v[1]) % p) for v in row] for row in J]
    rows = []
    for i in range(3):
        rows += [f[i][t] + sum(((negJ[t] if j == i else zr[t]) for j in range(3)), [])
                 for t in range(r)]
    ker = nullspace_dual(rows)
    ys = [v[:m] for v in ker if any(c[0] for c in v[:m])]
    y = ys[0]
    by0 = [sum(sl.B[t][k] * y[k][0] for k in range(m)) % p for t in range(r)]
    by1 = [sum(sl.Bdot[t][k] * y[k][0] + sl.B[t][k] * y[k][1] for k in range(m)) % p
           for t in range(r)]
    ax0 = sl.a(x0)
    adx0 = [sum(sl.Adot[t][i] * x0[i] for i in range(n)) % p for t in range(r)]
    mu = [dmul((by0[t], by1[t]), dinv((ax0[t], adx0[t]))) for t in range(r)]
    mu0 = [v[0] for v in mu]
    dmu = [v[1] for v in mu]
    # E e_i: solve b(u) = mu0 * a(e_i)
    Bm = [row[:] for row in sl.B]
    E = []
    for i in range(n):
        rhs = had(mu0, sl.a(unit_vec(n, i)))
        R, piv = rref([Bm[t] + [rhs[t]] for t in range(r)])
        assert m not in piv, 'mu*a(x) not in b(Y)'
        u = [0] * m
        for row, c in zip(R, piv):
            u[c] = row[m]
        E.append(u)
    ok = True
    for i in range(n):
        for j in range(n):
            lhs = sl.W(had(dmu, had(sl.a(unit_vec(n, i)), sl.a(unit_vec(n, j)))))
            rhs = [[(-(unit_vec(n, j)[a] * E[i][k] + unit_vec(n, i)[a] * E[j][k])) % p
                    for k in range(m)] for a in range(n)]
            ok &= lhs == rhs
    quad = [had(mu0, had(sl.a(unit_vec(n, i)), sl.a(unit_vec(n, j))))
            for i in range(n) for j in range(i, n)]
    rkE = rank([list(c) for c in zip(*E)])
    return ok, rank(quad), rkE


def main(seed=1):
    rng = random.Random(seed)
    S = build_schemes()
    for name, triads in S.items():
        r = len(triads)
        print(f'=== {name}: r = {r}')
        for trial in range(2):
            z = rng.randrange(p)
            sl = Slice(n, m, triads, z)
            assert rank(sl.Wmatrix()) == n * m
            x0 = rand_vec(n, rng=rng)
            assert all(sl.a(x0))
            basis = [rand_vec(n, rng=rng) for _ in range(3)]
            xs = [rand_vec(n, rng=rng) for _ in range(4)]
            pr = profile(sl, x0, basis, xs)
            dimQ = r - (n + 1) * m
            yang1 = (n - 1) * m + pr['h'] <= pr['l'] + (n - 1) * dimQ
            star = 2 * pr['h'] >= 3 * pr['rho'] + pr['l'] + 2 * pr['delta']
            lem11 = pr['h'] >= pr['l']
            lem14 = pr['rho'] >= n - 1
            K = (pr['dimD'] == 0) or (3 * pr['dimD'] + 1 <= 3 * m - pr['h'])
            sn, snmsg = sn_closure(sl) if trial == 0 else (None, 'skipped')
            e8 = check_8(sl, rng)
            print(f'  z#{trial}: rho={pr["rho"]} l={pr["l"]} h={pr["h"]} delta={pr["delta"]}'
                  f' dimN={pr["dimN"]} dimD={pr["dimD"]} dimQ={dimQ} | (1) h<=l+{(n-1)*(dimQ-m)}:'
                  f' {yang1}  L11: {lem11}  L14: {lem14}  (S): {star}  (K): {K}'
                  f'  (8): {e8}  (SN): {sn} ({snmsg})')
            if pr['dimD'] >= 1:
                okR, qrank, rkE = check_R(sl, x0, basis)
                print(f'         (R) on all basis pairs: {okR}; rank E = {rkE};'
                      f' dim mu*Sym^2(a) = {qrank} (QS needs 10)')


if __name__ == '__main__':
    main()
