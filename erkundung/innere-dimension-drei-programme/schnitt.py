#!/usr/bin/env python3
"""Point slice of a decomposition of <n,k,m> for inner dimension k >= 2 (the case k = 3 is the target).

Outside the stages, unverified, no status.

Companion to erkundung/fable-innere-dimension-drei.md. A decomposition
A B = sum_t alpha_t(A) beta_t(B) C_t of <n,k,m> (A: n x k, B: k x m, C_t: n x m)
is cut at a generic point p = (1, z_1, ..., z_{k-1}) of the projective space of
inner rows. T = p^perp has the basis tau_j = e_{j+1} - z_j e_1 (inner columns),
U = T (x) Y has dimension (k-1) m. With a random basis x_0, ..., x_{n-1} of X:

    a(x)_t   = alpha_t(x p)                 first family, left      (n dimensions)
    b(eta)_t = beta_t(sum_j tau_j y_j^T)    first family, right     ((k-1) m dimensions)
    J = a(x_0) . b(U),   Q = ker W / J,     dim Q = r - (n + k - 1) m = m + e,
    e = r - (n + k) m,   F_x(eta) = [a(x) . b(eta)] in Q.

For k = 2 this is the slice of erkundung/grundfragen-programme/kernel_ledger.py.
All ranks are ranks modulo p = 2^31 - 1 at one random point; two seeds are run
and must agree. This is a computation on examples, not a proof of anything.

Printed per orientation (n,k,m):

    e, rho, l, h, delta      as in kernel_ledger.py, with U in place of Y
    lam   = m + e - l
    s, p*, g, chain, pair    common kernel D in U, return span, ranks of G_x, return chain, pair sums
    yD    = dim sum_j pi_j(D), the smallest Y' with D inside T (x) Y'
    sigR  = codimension of sum_j pi_j(ker M) in X (x) Y, where M: X (x) T (x) Y -> F^r is
            the product map and pi_j reads the tau_j-component (for k = 2: sigR = (k-1) m + l)
    AK    = dim A K,  K = ker W / u,  A = a(X) / u
    Delta = sigR - (r - AK)                          must be >= 0   (inclusion (N))
    eta1  = (n-1) l - h - dim(A P / P)               must be >= 0   (Koszul budget (KW))
    eta2  = n lam - dim(A K / A P)                   must be >= 0
    ups   = (n-1) e - h - m + sigR                   must equal Delta + eta1 + eta2
    gap   = (k-1) m + l - (k-1) sigR                 must be >= 0   (sigR <= m + l/(k-1))
    tau   = for one random tau in T: rank and common kernel of the maps restricted to tau (x) Y,
            dim{y : tau (x) y in D}, and the common kernel of the line slice (J replaced by a(x_0).b(tau (x) Y))

Usage:
    python3 schnitt.py [--seeds 1,2] [--inner K] [--param L] FILE [FILE ...]

FILE is either JSON in the format of verfahren/README.md (any k) or an uncompressed
"*_tensor.mpl" file of the catalogue https://fmm.univ-lille.fr (Triad([U, V, W]) with
A.B = sum Trace(U^T A) Trace(V^T B) W^T; the only symbol allowed in entries is l, set by --param).
Each file is analysed in every orientation (cyclic shifts and transposition of the format)
whose inner dimension is K (default 3). Catalogue files are not part of this repository.
Exit code 0 if both seeds agree and all inequalities above hold. Needs numpy.
"""
import argparse
import itertools
import json
import re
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
    pset = set(pivots)
    free = [c for c in range(cols) if c not in pset]
    basis = np.zeros((cols, len(free)), dtype=np.int64)
    for k, f in enumerate(free):
        basis[f, k] = 1
        for i, c in enumerate(pivots):
            basis[c, k] = (-red[i, f]) % P
    return basis


def solve_coords(basis, vectors):
    """Coordinates gamma with basis * gamma = vectors (basis has independent columns)."""
    k = basis.shape[1]
    red, pivots = echelon(np.hstack([basis, vectors]))
    assert pivots[:k] == list(range(k)) and all(p < k for p in pivots), 'vectors not in the span'
    return red[:k, k:]


# ----------------------------------------------------------------------------- input

def to_mod(text, param):
    """Entry 'a', 'a/b', 'l', '-l', '1/l', '-1/l' modulo P."""
    text = str(text).strip()
    match = re.fullmatch(r'(-?)(\d+|l)(?:/(\d+|l))?', text)
    if not match:
        raise SystemExit('unsupported entry: %r' % text)
    sign, num, den = match.groups()
    val = (param if num == 'l' else int(num)) % P
    if den is not None:
        val = val * pow((param if den == 'l' else int(den)) % P, P - 2, P) % P
    return (-val) % P if sign else val


def load(path, param):
    """Returns (n, k, m, u, v, w): u[t] n x k, v[t] k x m, w[t] n x m (not transposed), modulo P."""
    text = open(path, encoding='utf-8').read()
    if text.lstrip().startswith('{'):
        data = json.loads(text)
        prods = data['products']
        conv = lambda mat: [[to_mod(x, param) for x in row] for row in mat]
        u = np.array([conv(pr['u']) for pr in prods], dtype=np.int64)
        v = np.array([conv(pr['v']) for pr in prods], dtype=np.int64)
        w = np.array([conv(pr['w']) for pr in prods], dtype=np.int64)
    else:
        line = [x for x in text.split('\n') if x.startswith('Tensor')]
        if len(line) != 1:
            raise SystemExit('no Tensor line in ' + path)
        mats = re.findall(r'Matrix\((\d+), (\d+), \[(\[.*?\])\]\)', line[0])
        if len(mats) % 3:
            raise SystemExit('matrices do not come in triples: ' + path)
        parsed = []
        for rows, cols, body in mats:
            entries = [[to_mod(x, param) for x in row.split(',')] for row in re.findall(r'\[([^\[\]]*)\]', body)]
            arr = np.array(entries, dtype=np.int64)
            assert arr.shape == (int(rows), int(cols)), 'shape mismatch in ' + path
            parsed.append(arr)
        u = np.array(parsed[0::3])
        v = np.array(parsed[1::3])
        w = np.array([x.T for x in parsed[2::3]])                 # the catalogue stores the transpose
    n, k = u.shape[1:]
    m = v.shape[2]
    assert v.shape[1] == k and w.shape[1:] == (n, m), 'inconsistent shapes in ' + path
    return n, k, m, u % P, v % P, w % P


def orientations(n, k, m, u, v, w):
    """All six formats obtained from the trace form tr(A B Z), Z = transposed output."""
    x, y, z = u, v, np.transpose(w, (0, 2, 1))                    # shapes (n,k), (k,m), (m,n)
    out = []
    for _ in range(3):
        out.append((x, y, z))
        out.append((np.transpose(z, (0, 2, 1)), np.transpose(y, (0, 2, 1)), np.transpose(x, (0, 2, 1))))
        x, y, z = y, z, x
    res = []
    seen = set()
    for x, y, z in out:
        fmt = (x.shape[1], x.shape[2], y.shape[2])
        if fmt in seen:
            continue
        seen.add(fmt)
        res.append((fmt[0], fmt[1], fmt[2], x, y, np.transpose(z, (0, 2, 1))))
    return res


def brent_ok(n, k, m, u, v, w):
    """All Brent equations modulo P."""
    r = u.shape[0]
    uf, vf, wf = u.reshape(r, n * k), v.reshape(r, k * m), w.reshape(r, n * m)
    for i in range(n):
        for j in range(k):
            got = modmat((vf * uf[:, [i * k + j]] % P).T, wf)     # km x nm
            want = np.zeros((k * m, n * m), dtype=np.int64)
            for c in range(m):
                want[j * m + c, i * m + c] = 1
            if not np.array_equal(got, want):
                return False
    return True


# ----------------------------------------------------------------------------- slice

def make_slice(n, k, m, u, v, w, rng):
    """Returns ax (r x n, column c = a(x_c), column 0 without zeros), b (r x (k-1)m), wmat (nm x r), z, basis."""
    r = u.shape[0]
    z = rng.integers(2, P, size=k - 1, dtype=np.int64)
    pvec = np.concatenate([[1], z]).reshape(k, 1)
    a = np.array([modmat(u[t], pvec)[:, 0] for t in range(r)], dtype=np.int64)          # r x n
    b = np.hstack([(v[:, j + 1, :] - (int(z[j]) * v[:, 0, :]) % P) % P for j in range(k - 1)])
    while True:
        basis = rng.integers(0, P, size=(n, n), dtype=np.int64)
        ax = modmat(a, basis.T)
        if rank(basis) == n and np.all(ax[:, 0]):
            break
    wmat = w.reshape(r, n * m).T.copy()
    return ax, b, wmat, z, basis


def analyse(n, k, m, u, v, w, seed):
    rng = np.random.default_rng(seed)
    r = u.shape[0]
    ax, b, wmat, z, basis = make_slice(n, k, m, u, v, w, rng)
    dim_u = (k - 1) * m
    e = r - (n + k) * m
    assert rank(wmat) == n * m, 'W is not surjective'
    assert rank(b) == dim_u and rank(ax) == n
    psi = [(ax[:, [c]] * b) % P for c in range(n)]                # psi[c]: r x dim_u, psi[0] spans J
    for c in range(n):
        assert not np.any(modmat(wmat, psi[c])), 'first family not in ker W'
    # mixed equations: W(a^j(x) . b(tau_i (x) y)) = delta_ij x (x) y  and  W(a(x) . bdot(y)) = x (x) y
    for j in range(k - 1):
        aj = modmat(u[:, :, j + 1], basis.T)                      # r x n, column c: alpha_t(x_c e_{j+2})
        for i in range(k - 1):
            got = modmat(wmat, (aj[:, [1 % n]] * b[:, i * m:(i + 1) * m]) % P)       # nm x m, for x = x_1
            want = np.zeros((n * m, m), dtype=np.int64)
            if i == j:
                for c in range(m):
                    want[np.arange(n) * m + c, c] = basis[1 % n]
            assert np.array_equal(got, want % P), 'mixed equation fails'
    bdot = v[:, 0, :]
    got = modmat(wmat, (ax[:, [0]] * bdot) % P)
    want = np.zeros((n * m, m), dtype=np.int64)
    for c in range(m):
        want[np.arange(n) * m + c, c] = basis[0]
    assert np.array_equal(got, want % P), 'equation for bdot fails'

    out = dict(r=r, e=e)
    zero = np.zeros((r, dim_u), dtype=np.int64)
    rho = rank(np.hstack([psi[0], psi[1]])) - dim_u if n >= 2 else 0
    l = rank(np.hstack(psi)) - dim_u
    blocks = []
    for i, j in itertools.combinations(range(1, n), 2):
        col = [zero] * (n - 1)
        col[i - 1] = psi[j]
        col[j - 1] = (-psi[i]) % P
        blocks.append(np.vstack(col))
    jdiag = [np.vstack([psi[0] if c == d else zero for c in range(n - 1)]) for d in range(n - 1)]
    h = rank(np.hstack(jdiag + blocks)) - (n - 1) * dim_u if blocks else 0
    out.update(rho=rho, l=l, h=h, lam=m + e - l)

    # common kernel D and return maps
    rows = []
    for i in range(1, n):
        rows.append(np.hstack([psi[i]] + [(-psi[0]) % P if d == i else zero for d in range(1, n)]))
    ker = nullspace(np.vstack(rows))
    s = ker.shape[1]
    dbas = ker[:dim_u]
    ret = [ker[dim_u * i: dim_u * (i + 1)] for i in range(1, n)]
    nker = nullspace(np.hstack([psi[1], (-psi[0]) % P]))[:dim_u]
    assert nker.shape[1] == dim_u - rho
    moved = [modmat(psi[i], nker) for i in range(2, n)]
    out['delta'] = rank(np.hstack([psi[0]] + moved)) - dim_u if moved else 0
    out['s'] = s
    out.update(kernel_data(n, dim_u, dbas, ret, rng))
    out['yD'] = rank(np.hstack([dbas[j * m:(j + 1) * m] for j in range(k - 1)])) if s else 0

    # dual gap bookkeeping
    kw = nullspace(wmat)                                          # r x (r - nm), basis of ker W
    dim_p = dim_u + l
    ap = rank(np.hstack([(ax[:, [c]] * psi[d]) % P for c in range(n) for d in range(c, n)]))
    ak = rank(np.hstack([(ax[:, [c]] * kw) % P for c in range(n)]))
    mmat = np.hstack(psi)                                         # columns (c, j, col)
    lker = nullspace(mmat)                                        # n dim_u x dim L
    assert lker.shape[1] == n * dim_u - dim_p
    comps = []
    for j in range(k - 1):
        idx = [c * dim_u + j * m + col for c in range(n) for col in range(m)]
        comps.append(lker[idx])
    sig = n * m - rank(np.hstack(comps)) if lker.shape[1] else n * m
    eta1 = (n - 1) * l - h - (ap - dim_p)
    eta2 = n * out['lam'] - (ak - ap)
    delta_gap = sig - (r - ak)
    ups = (n - 1) * e - h - m + sig
    out.update(sigR=sig, AK=ak, Delta=delta_gap, eta1=eta1, eta2=eta2, ups=ups,
               gap=dim_u + l - (k - 1) * sig)

    # one random tau in T
    if k >= 3:
        coef = rng.integers(1, P, size=k - 1, dtype=np.int64)
        btau = np.zeros((r, m), dtype=np.int64)
        for j in range(k - 1):
            btau = (btau + int(coef[j]) * b[:, j * m:(j + 1) * m]) % P
        ptau = [(ax[:, [c]] * btau) % P for c in range(n)]
        rho_tau = rank(np.hstack([psi[0], ptau[1]])) - dim_u
        l_tau = rank(np.hstack([psi[0]] + ptau[1:])) - dim_u
        zm = np.zeros((r, m), dtype=np.int64)
        s_tau = nullspace(np.vstack([np.hstack([ptau[i]] + [(-psi[0]) % P if d == i else zero for d in range(1, n)])
                                     for i in range(1, n)])).shape[1]
        s_line = nullspace(np.vstack([np.hstack([ptau[i]] + [(-ptau[0]) % P if d == i else zm for d in range(1, n)])
                                      for i in range(1, n)])).shape[1]
        l_line = rank(np.hstack(ptau)) - m
        out['tau'] = dict(rho=rho_tau, l=l_tau, s=s_tau, s_line=s_line, l_line=l_line)
    return out


def kernel_data(n, dim_u, dbas, ret, rng):
    """Return span, ranks of G_x, return chain and pair sums of the common kernel (as in kernel_ledger.py)."""
    s = dbas.shape[1]
    if s == 0:
        return dict(pstar=0, g=[], chain=[], pair=None)
    out = {}
    out['pstar'] = rank(np.hstack([dbas] + ret)) - s
    out['g'] = [rank(np.hstack([dbas, ret[i]])) - s for i in range(n - 1)]
    chain = []
    zs = np.zeros((dim_u, s), dtype=np.int64)
    sol = nullspace(np.vstack([np.hstack([ret[i]] + [(-dbas) % P if d == i else zs for d in range(n - 1)])
                               for i in range(n - 1)]))
    first = sol[:s]
    img = [sol[s * (i + 1): s * (i + 2)] for i in range(n - 1)]
    chain.append(first.shape[1])
    cur = first
    while 0 < cur.shape[1] < (s if len(chain) == 1 else chain[-2]):
        kk = cur.shape[1]
        gamma = solve_coords(first, cur)
        zk = np.zeros((s, kk), dtype=np.int64)
        sol = nullspace(np.vstack([np.hstack([modmat(img[i], gamma)] + [(-cur) % P if d == i else zk for d in range(n - 1)])
                                   for i in range(n - 1)]))
        cur = modmat(cur, sol[:kk])
        chain.append(cur.shape[1])
    out['chain'] = chain

    def image(c):
        return np.hstack([modmat(dbas, c)] + [modmat(ret[i], c) for i in range(n - 1)])
    if s >= 2:
        dims = []
        for _ in range(8):
            c1 = rng.integers(0, P, size=(s, 1), dtype=np.int64)
            c2 = rng.integers(0, P, size=(s, 1), dtype=np.int64)
            dims.append(rank(np.hstack([image(c1), image(c2)])))
        out['pair'] = (min(dims), max(dims))
    else:
        out['pair'] = None
    return out


def report(name, n, k, m, u, v, w, seeds):
    """Analyse one decomposition at the given seeds; returns the printed line and whether all checks hold."""
    assert brent_ok(n, k, m, u, v, w), 'not a decomposition'
    results = [analyse(n, k, m, u, v, w, seed) for seed in seeds]
    res = results[0]
    stable = all(x == res for x in results[1:])
    ok = (stable and res['Delta'] >= 0 and res['eta1'] >= 0 and res['eta2'] >= 0 and res['gap'] >= 0
          and res['lam'] >= 0 and res['ups'] == res['Delta'] + res['eta1'] + res['eta2'])
    line = ('%s <%d,%d,%d> r=%d e=%d | rho=%d l=%d h=%d delta=%d lam=%d | s=%d p*=%d g=%s chain=%s pair=%s yD=%d'
            ' | sigR=%d AK=%d Delta=%d eta1=%d eta2=%d ups=%d gap=%d'
            % (name, n, k, m, res['r'], res['e'], res['rho'], res['l'], res['h'], res['delta'], res['lam'],
               res['s'], res['pstar'], res['g'], res['chain'], res['pair'], res['yD'],
               res['sigR'], res['AK'], res['Delta'], res['eta1'], res['eta2'], res['ups'], res['gap']))
    if 'tau' in res:
        t = res['tau']
        line += ' | tau: rho=%d l=%d s=%d s_line=%d l_line=%d' % (t['rho'], t['l'], t['s'], t['s_line'], t['l_line'])
    line += ' | %s' % ('ok' if ok else ('UNSTABLE' if not stable else 'FAIL'))
    return line, ok


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('files', nargs='+')
    parser.add_argument('--seeds', default='1,2')
    parser.add_argument('--inner', type=int, default=3)
    parser.add_argument('--param', type=int, default=3, help='value of the symbol l in catalogue files')
    args = parser.parse_args()
    seeds = [int(x) for x in args.seeds.split(',')]
    all_ok = True
    for path in args.files:
        name = path.split('/')[-1]
        n0, k0, m0, u0, v0, w0 = load(path, args.param)
        if not brent_ok(n0, k0, m0, u0, v0, w0):
            print('%s: NOT a decomposition of <%d,%d,%d> modulo p' % (name, n0, k0, m0))
            all_ok = False
            continue
        for n, k, m, u, v, w in orientations(n0, k0, m0, u0, v0, w0):
            if k != args.inner:
                continue
            line, ok = report(name, n, k, m, u, v, w, seeds)
            all_ok &= ok
            print(line, flush=True)
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
