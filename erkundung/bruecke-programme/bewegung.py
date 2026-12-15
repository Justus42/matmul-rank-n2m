#!/usr/bin/env python3
"""Movement between cuts of a decomposition of <n,q,m> (inner dimension q = 2 or 3).

Outside the stages, unverified, no status.

Companion to erkundung/fable-bruecke-schnitte.md. Nothing is searched; the program
only measures given decompositions. All ranks are ranks modulo p = 2^31 - 1 at
random points; two seeds are run and must agree. A computation on examples, no proof.

Notation (report, section 2). A decomposition A B = sum_t alpha_t(A) beta_t(B) C_t
with u_t (n x q), v_t (q x m), w_t (n x m) gives, for an inner matrix Omega (q x q),

    Phi(Omega) : X (x) Y -> F^r,   row t of Phi(Omega) = u_t Omega v_t   (an n x m matrix),
    W Phi(Omega) = tr(Omega) id.

A cut is a rank-one nilpotent Omega = p v^T with p.v = 0.  Printed per orientation:

    e      = r - (n + q) m
    rhoR   = dim Row(Omega), the row space of Phi(Omega) for a generic cut
    b2     = dim(Row(Omega) + Row(Omega')) - rhoR for two generic cuts   (two-point movement)
    b2p    = the same for two cuts with the same p (q = 3 only, else '-')
    cR     = rhoR - dim of the intersection of Row(Omega) over many cuts   (dual core)
    L      = dim of the global trace syzygies, ker of Phi on sl(V)        (primal core)
    sigR   = dim S_p, S_p = {phi : phi (x) T^* inside the row space of the point cut}; for q = 2: rhoR
    t      = dim R_p - (q-1) sigR
    c      = sigR - dim of the intersection of S_p over many points
    c2     = sigR - dim(S_p meet S_p') for two generic points          (two-point version of c)
    d      = dim of the conductor V_p = (N : a(p (x) X)), N = row space of W
    Delta  = sigR - d                                   must be >= 0
    Nhi    = number of products whose left matrix u_t has rank >= 2 (moving coordinates)
    cls    = number of classes of proportional left matrices among them
    beta   = d - dim(V_p restricted to the static coordinates)   (moving part of the conductor)
    nu     = Nhi - rank of the minor tensors [p' -> L_t(p) ^ L_t(p')] (x) B_t over the moving products
    bst    = sigR - dim{phi : W^T phi is supported on the static coordinates}     (static deficit)
    bLR    = rhoR - dim of the sum of the tests supported on left-static and on right-static coordinates
    s      = dim of the common kernel D (Peng-Wu: z = dim Z)
    eps    = right minimal indices of the conductor pencil on a generic line of points,
             as index:count; '?' if not all of them are below the cap --maxdeg

Checks (the line ends with 'ok' if all hold):
    (U1)  n m - L <= rhoR + (q^2 - 2) b2
    (U2)  if n = q:  L <= m // q
    (K)   c2 <= c <= bst <= Delta + beta,   beta <= nu,   b2 <= (rhoR - sigR) + c2,   b2 <= cR <= bLR
    (PW)  if n >= 3:  d + s >= n (n m + (q-1) m) - (n-1) r   (Peng-Wu, Lemma 2, with H = P)
    (D0)  no minimal index 0 on a line when q = 2

Usage, from the repository root:
    python3 erkundung/bruecke-programme/bewegung.py [--inner 2,3] [--seeds 1,2] [--maxdeg 6]
            [--maxn 40] [--param 3] FILE [FILE ...]

FILE as in erkundung/innere-dimension-drei-programme/schnitt.py (JSON of verfahren/README.md
or an uncompressed "*_tensor.mpl" of https://fmm.univ-lille.fr; catalogue files are not part
of this repository). Needs numpy.
"""
import argparse
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'innere-dimension-drei-programme'))
from schnitt import P, modmat, rank, nullspace, load, orientations, brent_ok  # noqa: E402


def rnd(rng, *shape):
    return rng.integers(1, P, size=shape, dtype=np.int64)


def cut(rng, q):
    """Random p (q), and a basis of p^perp (q x (q-1)), entries modulo P."""
    while True:
        p = rnd(rng, q)
        tb = nullspace(p.reshape(1, q))                           # q x (q-1), p . tb = 0
        mix = rnd(rng, q - 1, q - 1)
        if rank(mix) == q - 1:
            return p, modmat(tb, mix)


def left(u, p):
    """r x n: column c is the coordinate vector a(p (x) e_c)."""
    r, n, q = u.shape
    return modmat(u.reshape(r * n, q), p.reshape(q, 1)).reshape(r, n)


def right(v, vec):
    """r x m: column c is the coordinate vector b(vec (x) e_c)."""
    r, q, m = v.shape
    return modmat(vec.reshape(1, q), np.transpose(v, (1, 0, 2)).reshape(q, r * m)).reshape(r, m)


def rows(a, b):
    """Rows a_t (x) b_t, r x nm."""
    r = a.shape[0]
    return (a[:, :, None] * b[:, None, :] % P).reshape(r, -1)


def colspace_dim(mats):
    return rank(np.hstack(mats)) if mats else 0


def stable_sum(make, cap=14):
    """dim of the sum of the column spaces make() over repeated random draws, until it is stable twice."""
    acc, dims = [], []
    for _ in range(cap):
        acc.append(make())
        dims.append(rank(np.hstack(acc)))
        if len(dims) >= 3 and dims[-1] == dims[-2] == dims[-3]:
            break
    return dims[-1], dims


def min_indices(a0, a1, kw, d, maxdeg):
    """Right minimal indices of t -> (t . (a0_c + z a1_c) mod N)_c via counts of polynomial solutions."""
    r, n = a0.shape
    g0 = [(a0[:, [c]] * kw % P).T for c in range(n)]              # (r - nm) x r
    g1 = [(a1[:, [c]] * kw % P).T for c in range(n)]
    k = kw.shape[1]
    counts, prev, below = {}, 0, 0
    for a in range(maxdeg + 1):
        mat = np.zeros((n * (a + 2) * k, r * (a + 1)), dtype=np.int64)
        row = 0
        for c in range(n):
            for j in range(a + 2):
                if j <= a:
                    mat[row:row + k, j * r:(j + 1) * r] = g0[c]
                if j >= 1:
                    mat[row:row + k, (j - 1) * r:j * r] = g1[c]
                row += k
        sol = mat.shape[1] - rank(mat)                            # sum_i max(0, a + 1 - eps_i)
        upto = sol - prev                                         # number of indices <= a
        if upto - below:
            counts[a] = upto - below
        prev, below = sol, upto
        if below == d:
            return counts, True
    return counts, False


def analyse(n, q, m, u, v, w, seed, maxdeg):
    rng = np.random.default_rng(seed)
    r = u.shape[0]
    nm = n * m
    wmat = w.reshape(r, nm).T.copy()                              # nm x r
    assert rank(wmat) == nm, 'W is not surjective'
    kw = nullspace(wmat)                                          # r x (r - nm)
    out = dict(r=r, e=r - (n + q) * m)

    # rows of Phi on sl(V): primal core L
    sl = []
    for i in range(q):
        for j in range(q):
            if i != j:
                sl.append(rows(u[:, :, i], v[:, j, :]))
    for j in range(1, q):
        sl.append((rows(u[:, :, 0], v[:, 0, :]) - rows(u[:, :, j], v[:, j, :])) % P)
    out['L'] = nm - rank(np.vstack(sl))
    for mat in sl:
        assert not np.any(modmat(wmat, mat) % P), 'Phi(sl) not in ker W'

    def cutrow(p=None):
        if p is None:
            p, tb = cut(rng, q)
        else:
            tb = modmat(nullspace(p.reshape(1, q)), rnd(rng, q - 1, q - 1))
        return rows(left(u, p), right(v, tb[:, 0]))               # r x nm, generic v in p^perp

    r1 = cutrow()
    rho_r = rank(r1)
    out['rhoR'] = rho_r
    out['b2'] = rank(np.vstack([r1, cutrow()])) - rho_r
    if q >= 3:
        p0 = rnd(rng, q)
        ra, rb = cutrow(p0), cutrow(p0)
        out['b2p'] = rank(np.vstack([ra, rb])) - rank(ra)
    else:
        out['b2p'] = '-'
    # dual core: intersection of Row over many cuts = annihilator of the sum of the kernels
    ksum, _ = stable_sum(lambda: nullspace(cutrow()))
    out['cR'] = rho_r - (nm - ksum)

    # point cut: S_p, sigma_R, t
    def point(p, tb):
        a = left(u, p)
        bs = [right(v, tb[:, j]) for j in range(q - 1)]
        mmat = np.hstack([(a[:, [c]] * bj) % P for c in range(n) for bj in bs])  # columns (c, j, col)
        ker = nullspace(mmat)
        comps = []
        for j in range(q - 1):
            idx = [(c * (q - 1) + j) * m + col for c in range(n) for col in range(m)]
            comps.append(ker[idx])
        return a, bs, mmat, np.hstack(comps)                      # last: spans S_p^perp in X (x) Y

    p, tb = cut(rng, q)
    a, bs, mmat, sperp = point(p, tb)
    dim_r = rank(mmat)
    sig = nm - rank(sperp)
    out['sigR'] = sig
    out['t'] = dim_r - (q - 1) * sig
    ssum, _ = stable_sum(lambda: point(*cut(rng, q))[3])
    out['c'] = sig - (nm - ssum)
    out['c2'] = sig - (nm - rank(np.hstack([sperp, point(*cut(rng, q))[3]])))

    # conductor V_p = (sum_c a_c ker W)^perp
    ak = np.hstack([(a[:, [c]] * kw) % P for c in range(n)])
    vp = nullspace(ak.T)                                          # r x d
    d = vp.shape[1]
    out['d'] = d
    out['Delta'] = sig - d
    ranks = [rank(u[t]) for t in range(r)]
    hi = [t for t in range(r) if ranks[t] >= 2]
    out['Nhi'] = len(hi)
    classes = set()
    for t in hi:
        flat = u[t].reshape(-1)
        piv = int(np.nonzero(flat)[0][0])
        classes.add(tuple(int(x) for x in (flat * pow(int(flat[piv]), P - 2, P)) % P))
    out['cls'] = len(classes)
    out['beta'] = rank(vp[hi]) if hi and d else 0
    # minor tensors of the moving products at p
    if hi:
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        ii = np.array([x[0] for x in pairs])
        jj = np.array([x[1] for x in pairs])
        kap = []
        for t in hi:
            wed = np.concatenate([(a[t, ii] * u[t, jj, col] - a[t, jj] * u[t, ii, col]) % P for col in range(q)])
            kap.append((wed[:, None] * v[t].reshape(1, -1) % P).reshape(-1))
        out['nu'] = len(hi) - rank(np.array(kap))
    else:
        out['nu'] = 0
    # tests evaluated on static coordinates only
    hir = [t for t in range(r) if rank(v[t]) >= 2]
    both = sorted(set(hi) | set(hir))
    n_l = nm - (rank(wmat[:, hi]) if hi else 0)
    n_r = nm - (rank(wmat[:, hir]) if hir else 0)
    n_lr = nm - (rank(wmat[:, both]) if both else 0)
    out['bst'] = sig - n_l
    out['bLR'] = rho_r - (n_l + n_r - n_lr)

    # common kernel D
    while True:
        basis = rnd(rng, n, n)
        ax = modmat(a, basis.T)
        if rank(basis) == n and np.all(ax[:, 0]):
            break
    b = np.hstack(bs)
    dim_u = (q - 1) * m
    psi = [(ax[:, [c]] * b) % P for c in range(n)]
    zero = np.zeros((r, dim_u), dtype=np.int64)
    stack = [np.hstack([psi[i]] + [(-psi[0]) % P if dd == i else zero for dd in range(1, n)]) for i in range(1, n)]
    out['s'] = nullspace(np.vstack(stack)).shape[1] if n >= 2 else dim_u

    # minimal indices of the conductor pencil on a generic line through p
    if maxdeg >= 0 and d:
        p1 = rnd(rng, q)
        counts, complete = min_indices(a, left(u, p1), kw, d, maxdeg)
        out['eps'] = ','.join('%d:%d' % kv for kv in sorted(counts.items())) + ('' if complete else ',?')
        out['eps0'] = counts.get(0, 0)
    else:
        out['eps'] = '-'
        out['eps0'] = 0

    ok = out['Delta'] >= 0
    ok &= nm - out['L'] <= rho_r + (q * q - 2) * out['b2']                      # (U1)
    ok &= (n != q) or out['L'] <= m // q                                        # (U2)
    ok &= out['c'] <= out['bst'] <= out['Delta'] + out['beta']                  # (K)
    ok &= out['beta'] <= out['nu']
    ok &= out['c2'] <= out['c']
    ok &= out['b2'] <= (rho_r - sig) + out['c2']
    ok &= out['b2'] <= out['cR'] <= out['bLR']
    ok &= (n < 3) or d + out['s'] >= n * (nm + (q - 1) * m) - (n - 1) * r       # (PW), needs h = n >= 3
    ok &= (q != 2) or out['eps0'] == 0                                          # (D0)
    out['ok'] = bool(ok)
    return out


COLS = ['r', 'e', 'rhoR', 'b2', 'b2p', 'cR', 'bLR', 'L', 'sigR', 't', 'c', 'c2', 'bst', 'd', 'Delta', 'Nhi', 'cls', 'beta', 'nu', 's', 'eps']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--inner', default='2,3')
    ap.add_argument('--seeds', default='1,2')
    ap.add_argument('--maxdeg', type=int, default=6)
    ap.add_argument('--maxn', type=int, default=40)
    ap.add_argument('--param', type=int, default=3)
    ap.add_argument('files', nargs='+')
    args = ap.parse_args()
    inner = [int(x) for x in args.inner.split(',')]
    seeds = [int(x) for x in args.seeds.split(',')]
    good = True
    print('file n q m | ' + ' '.join(COLS))
    for path in args.files:
        n0, k0, m0, u0, v0, w0 = load(path, args.param)
        assert brent_ok(n0, k0, m0, u0, v0, w0), 'not a decomposition: ' + path
        for n, q, m, u, v, w in orientations(n0, k0, m0, u0, v0, w0):
            if q not in inner or n > args.maxn or n < 2 or m < 2:
                continue
            res = [analyse(n, q, m, u, v, w, s, args.maxdeg) for s in seeds]
            same = all(x == res[0] for x in res)
            flag = 'ok' if (same and res[0]['ok']) else ('SEEDS DIFFER' if not same else 'CHECK FAILS')
            good &= flag == 'ok'
            print('%s %d %d %d | %s | %s' % (os.path.basename(path), n, q, m,
                                              ' '.join(str(res[0][c]) for c in COLS), flag), flush=True)
            if not same:
                for x in res[1:]:
                    print('    other seed: ' + ' '.join(str(x[c]) for c in COLS))
    sys.exit(0 if good else 1)


if __name__ == '__main__':
    main()
