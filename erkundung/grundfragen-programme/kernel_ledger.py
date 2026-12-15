#!/usr/bin/env python3
"""Kernel ledger of a decomposition of <n,2,m>: common kernel D, return span U_*, return chains.

Outside the stages, unverified, no status.

Companion to erkundung/fable-grundfragen.md. For a rank-one decomposition
(u_t, v_t, w_t), t = 1..r, of the matrix multiplication tensor <n,2,m> the
script builds the generic slice used throughout erkundung/n2n/:

    a(x)_t = <u_t, x p>,  p = (1, z);      b(y)_t = <v_t, v y^T>,  v = (-z, 1)^T,
    J = a(x_0) . b(Y),    Q = ker W / J,   F_x(y) = [a(x) . b(y)] in Q,

with z and the basis x_0, ..., x_{n-1} of X chosen at random in F_p,
p = 2^31 - 1 (rational coefficients are reduced modulo p). It prints

    e      = r - (n+2) m                    (dim Q = m + e)
    rho    = rank F_{x_1},   l = rank L,    h = rank of the skew augmentation H
    delta  = dim(sum_{i>=2} F_{x_i}(ker F_{x_1}))
    lam    = dim Q - l                      (slack of l)
    ups    = (n-1) e - (h - l)              (slack of Yang's equation (1))
    indep  = whether the r bilinear forms u_t (x) v_t are linearly independent
    s      = dim D,  D = common kernel of all F_x
    p*     = dim U_*,  U_* = (sum_{y in D} E_y(X)) / D   (return span)
    g      = rank of G_x : D -> Y/D, y -> E_y x mod D, for the basis directions
    chain  = dim D_1, dim D_2, ...  with D_0 = D, D_{j+1} = {y in D : E_y(X) in D_j}
    pair   = dim(E_y(X) + E_y'(X)) for random pairs in D (minimum and maximum seen)
    growth = dim(sum_{y in D'} E_y(X)) for random subspaces D' of D of dimension 1, 2, 3, ...

For n = 3 one has h = m - s, hence the identity  s = 3 (5m - r) + lam + ups.
All ranks are ranks modulo p at one random point; two seeds are run and must
agree. This is a computation on examples, not a proof of anything.

Usage:  python3 kernel_ledger.py [--seeds S1,S2] [--growth K] FILE [FILE ...]
        FILE: JSON in the format of verfahren/README.md (entries may be strings "a/b").
Exit code 0 if both seeds agree for every file and all sanity checks hold.
Needs numpy.
"""
import argparse
import itertools
import json
import sys

import numpy as np

P = 2147483647
MASK = (1 << 16) - 1


def modmat(a, b):
    """Matrix product modulo P without overflow in int64."""
    a = np.asarray(a, dtype=np.int64) % P
    b = np.asarray(b, dtype=np.int64) % P
    hi, lo = a >> 16, a & MASK
    out = np.zeros((a.shape[0], b.shape[1]), dtype=np.int64)
    step = 256
    for start in range(0, a.shape[1], step):
        sl = slice(start, start + step)
        part_hi = (hi[:, sl] @ b[sl]) % P
        part_lo = (lo[:, sl] @ b[sl]) % P
        out = (out + ((part_hi << 16) % P) + part_lo) % P
    return out


def echelon(mat):
    """Reduced row echelon form modulo P. Returns (matrix, pivot columns)."""
    mat = np.array(mat, dtype=np.int64) % P
    rows, cols = mat.shape
    pivots = []
    rk = 0
    for c in range(cols):
        if rk == rows:
            break
        nz = np.nonzero(mat[rk:, c])[0]
        if nz.size == 0:
            continue
        piv = rk + int(nz[0])
        if piv != rk:
            mat[[rk, piv]] = mat[[piv, rk]]
        inv = pow(int(mat[rk, c]), P - 2, P)
        mat[rk] = (mat[rk] * inv) % P
        col = mat[:, c].copy()
        col[rk] = 0
        idx = np.nonzero(col)[0]
        if idx.size:
            mat[idx] = (mat[idx] - (col[idx, None] * mat[rk][None, :]) % P) % P
        pivots.append(c)
        rk += 1
    return mat, pivots


def rank(mat):
    mat = np.asarray(mat)
    if mat.size == 0:
        return 0
    return len(echelon(mat)[1])


def nullspace(mat):
    """Columns of the result span {x : mat x = 0} modulo P."""
    mat = np.asarray(mat, dtype=np.int64)
    cols = mat.shape[1]
    red, pivots = echelon(mat)
    free = [c for c in range(cols) if c not in set(pivots)]
    basis = np.zeros((cols, len(free)), dtype=np.int64)
    for k, f in enumerate(free):
        basis[f, k] = 1
        for i, c in enumerate(pivots):
            basis[c, k] = (-red[i, f]) % P
    return basis


def to_mod(text):
    text = str(text)
    if '/' in text:
        num, den = text.split('/')
        return int(num) % P * pow(int(den) % P, P - 2, P) % P
    return int(text) % P


def load(path):
    data = json.load(open(path))
    if data['k'] != 2:
        raise SystemExit('expected a decomposition of <n,2,m>: ' + path)
    n, m = data['n'], data['m']
    prods = data['products']
    u = np.array([[to_mod(x) for row in pr['u'] for x in row] for pr in prods], dtype=np.int64)   # r x 2n
    v = np.array([[to_mod(x) for row in pr['v'] for x in row] for pr in prods], dtype=np.int64)   # r x 2m
    w = np.array([[to_mod(x) for row in pr['w'] for x in row] for pr in prods], dtype=np.int64)   # r x nm
    return n, m, u, v, w


def brent_ok(n, m, u, v, w):
    """All Brent equations modulo P."""
    for i in range(n):
        for k in range(2):
            left = (v * u[:, [2 * i + k]]) % P                    # r x 2m
            got = modmat(left.T, w)                               # 2m x nm
            want = np.zeros((2 * m, n * m), dtype=np.int64)
            for j in range(m):
                want[k * m + j, i * m + j] = 1
            if not np.array_equal(got, want):
                return False
    return True


def analyse(n, m, u, v, w, seed, growth):
    """Invariants of the generic slice of a true decomposition (z and the basis of X random)."""
    rng = np.random.default_rng(seed)
    r = u.shape[0]
    z = int(rng.integers(2, P))
    a = (u[:, 0::2] + u[:, 1::2] * z) % P                         # r x n
    b = (-v[:, :m] * z + v[:, m:]) % P                            # r x m
    while True:
        basis = rng.integers(0, P, size=(n, n), dtype=np.int64)
        ax = modmat(a, basis.T)                                   # column c: a(x_c)
        if rank(basis) == n and np.all(ax[:, 0]):
            break
    assert rank(w) == n * m, 'W is not surjective'
    for c in range(n):
        assert not np.any(modmat(w.T, (ax[:, [c]] * b) % P)), 'Psi not in ker W'
    # the bilinear forms u_t (x) v_t are independent iff ker W is spanned by the three product spaces
    forms = np.array([np.outer(u[t], v[t]).ravel() for t in range(r)], dtype=np.int64) % P
    out = slice_invariants(n, m, ax, b, rng, growth)
    e = r - (n + 2) * m
    out.update(r=r, e=e, lam=m + e - out['l'], ups=(n - 1) * e - (out['h'] - out['l']), indep=rank(forms) == r)
    return out


def slice_invariants(n, m, ax, b, rng, growth):
    """Ranks, common kernel, return span and return chains of the slice (ax: r x n, column 0 without zeros; b: r x m)."""
    r = ax.shape[0]
    psi = [(ax[:, [c]] * b) % P for c in range(n)]                # r x m each; psi[0] spans J
    assert rank(psi[0]) == m
    rho = rank(np.hstack([psi[0], psi[1]])) - m
    l = rank(np.hstack(psi)) - m
    # skew augmentation H: for i < j the free entry c_ij in Y goes to F_j in component i, -F_i in component j
    zero = np.zeros((r, m), dtype=np.int64)
    blocks = []
    for i, j in itertools.combinations(range(1, n), 2):
        col = [zero] * (n - 1)
        col[i - 1] = psi[j]
        col[j - 1] = (-psi[i]) % P
        blocks.append(np.vstack(col))
    jdiag = [np.vstack([psi[0] if c == d else zero for c in range(n - 1)]) for d in range(n - 1)]
    h = rank(np.hstack(jdiag + blocks)) - (n - 1) * m if blocks else 0
    # common kernel: a(x_i).b(y) = a(x_0).b(y_i) for i = 1..n-1, unknowns (y, y_1, ..., y_{n-1})
    rows = []
    for i in range(1, n):
        row = [psi[i]] + [(-psi[0]) % P if d == i else zero for d in range(1, n)]
        rows.append(np.hstack(row))
    ker = nullspace(np.vstack(rows))                              # nm x s
    s = ker.shape[1]
    dbas = ker[:m]                                                # m x s, basis of D
    ret = [ker[m * i: m * (i + 1)] for i in range(1, n)]          # E_{x_i} on the basis of D
    # delta = dim(sum_{i>=2} F_i(N)) in Q, N = ker F_1; t = rank of (F_3, -F_2) modulo im F_1 (n = 4 only)
    nker = nullspace(np.hstack([psi[1], (-psi[0]) % P]))[:m]      # m x (m - rho), basis of N
    assert nker.shape[1] == m - rho
    moved = [modmat(psi[i], nker) for i in range(2, n)]
    delta = rank(np.hstack([psi[0]] + moved)) - m if moved else 0
    out = dict(rho=rho, l=l, h=h, s=s, delta=delta)
    if n == 4:
        base = np.hstack([psi[0], psi[1]])
        zb = np.zeros_like(base)
        stacked = np.hstack([np.vstack([base, zb]), np.vstack([zb, base]), np.vstack([psi[3], (-psi[2]) % P])])
        out['t'] = rank(stacked) - 2 * (m + rho)
    if s == 0:
        out.update(pstar=0, g=[], chain=[], pair=None, growth=[])
        return out
    assert rank(dbas) == s
    out['pstar'] = rank(np.hstack([dbas] + ret)) - s
    out['g'] = [rank(np.hstack([dbas, ret[i]])) - s for i in range(n - 1)]
    # return chains, in coordinates with respect to the basis of D
    chain = []
    zs = np.zeros((m, s), dtype=np.int64)
    # D_1 in coordinates: c with E_{x_i}(D c) = D c_i for all i; then E_{x_i} acts on D_1 by the matrices img[i]
    sol = nullspace(np.vstack([np.hstack([ret[i]] + [(-dbas) % P if d == i else zs for d in range(n - 1)])
                               for i in range(n - 1)]))
    first = sol[:s]                                               # coordinates of a basis of D_1
    img = [sol[s * (i + 1): s * (i + 2)] for i in range(n - 1)]   # E_{x_i}(D first) = D img[i]
    chain.append(first.shape[1])
    cur = first
    while 0 < cur.shape[1] < (s if len(chain) == 1 else chain[-2]):
        k = cur.shape[1]
        gamma = solve_coords(first, cur)                          # cur = first gamma
        zk = np.zeros((s, k), dtype=np.int64)
        sol = nullspace(np.vstack([np.hstack([modmat(img[i], gamma)] + [(-cur) % P if d == i else zk for d in range(n - 1)])
                                   for i in range(n - 1)]))
        cur = modmat(cur, sol[:k])
        chain.append(cur.shape[1])
    out['chain'] = chain
    # images E_y(X) for y = D c
    def image(c):
        cols = [modmat(dbas, c)] + [modmat(ret[i], c) for i in range(n - 1)]
        return np.hstack(cols)
    if s >= 2:
        dims = []
        for _ in range(8):
            c1 = rng.integers(0, P, size=(s, 1), dtype=np.int64)
            c2 = rng.integers(0, P, size=(s, 1), dtype=np.int64)
            dims.append(rank(np.hstack([image(c1), image(c2)])))
        for i, j in itertools.islice(itertools.combinations(range(s), 2), 40):
            c1 = np.zeros((s, 1), dtype=np.int64); c1[i] = 1
            c2 = np.zeros((s, 1), dtype=np.int64); c2[j] = 1
            dims.append(rank(np.hstack([image(c1), image(c2)])))
        out['pair'] = (min(dims), max(dims))
    else:
        out['pair'] = None
    prof = []
    for k in range(1, min(s, growth) + 1):
        c = rng.integers(0, P, size=(s, k), dtype=np.int64)
        prof.append(rank(image(c)))
    out['growth'] = prof
    return out


def solve_coords(basis, vectors):
    """Coordinates gamma with basis * gamma = vectors (basis has independent columns)."""
    k = basis.shape[1]
    red, pivots = echelon(np.hstack([basis, vectors]))
    assert pivots[:k] == list(range(k)) and all(p < k for p in pivots), 'vectors not in the span'
    return red[:k, k:]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('files', nargs='+')
    parser.add_argument('--seeds', default='1,2')
    parser.add_argument('--growth', type=int, default=6)
    args = parser.parse_args()
    seeds = [int(x) for x in args.seeds.split(',')]
    all_ok = True
    for path in args.files:
        n, m, u, v, w = load(path)
        name = path.split('/')[-1]
        if not brent_ok(n, m, u, v, w):
            print('%s: NOT a decomposition of <%d,2,%d> modulo p' % (name, n, m))
            all_ok = False
            continue
        results = [analyse(n, m, u, v, w, seed, args.growth) for seed in seeds]
        res = results[0]
        stable = all(x == res for x in results[1:])
        all_ok &= stable
        line = ('%s: n=%d m=%d r=%d e=%d | rho=%d l=%d h=%d delta=%d lam=%d ups=%d indep=%s | s=%d p*=%d g=%s chain=%s pair=%s growth=%s'
                % (name, n, m, res['r'], res['e'], res['rho'], res['l'], res['h'], res['delta'], res['lam'], res['ups'],
                   'yes' if res['indep'] else 'no', res['s'], res['pstar'], res['g'], res['chain'], res['pair'], res['growth']))
        all_ok &= res['ups'] >= 0 and res['lam'] >= 0
        if n == 3:
            sigma = 5 * m - res['r']
            ident = res['s'] == 3 * sigma + res['lam'] + res['ups']
            all_ok &= ident
            line += ' | sigma=%d, s = 3 sigma + lam + ups: %s' % (sigma, 'ok' if ident else 'FAIL')
        if not stable:
            line += ' | UNSTABLE between seeds'
        print(line, flush=True)
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
