# Außerhalb der Stufen, ungeprüft, kein Status.
"""Checks for the Moore forms G_ij(X) = X_i^q X_j - X_i X_j^q.

(a) Identity G_ij(alpha + tau*beta) = (tau - tau^q) (alpha_i beta_j - alpha_j beta_i)
    for ALL alpha, beta in F_q^3 and several tau in an extension, tau not in F_q.
(b) Dimension of the space of forms of degree D in X0, X1, X2 over F_q that
    vanish on all points of P^2(F_q), D = 1 .. q+2.  Shows that q+1 is the
    least degree (the beta = 0 specialisation of any identity of type (a)
    forces vanishing on all F_q-points).

Usage: python3 moore.py
"""
import itertools, random
import numpy as np
from gf import GF

PAIRS = ((1, 2), (2, 0), (0, 1))


def check_identity(p, e, K, ntau=6, seed=1):
    q = p ** e
    F = GF(p, K)
    allel = np.arange(F.N)
    sub = allel[F.pw(allel, q) == allel]          # F_q inside F
    assert len(sub) == q
    vecs = np.array(list(itertools.product(sub, repeat=3)), dtype=np.int64)   # q^3 x 3
    A = np.repeat(vecs, len(vecs), axis=0); B = np.tile(vecs, (len(vecs), 1))
    rng = random.Random(seed)
    outside = [int(x) for x in allel if x not in set(sub.tolist())]
    taus = rng.sample(outside, ntau)
    bad = 0
    for tau in taus:
        V = F.add(A, F.mul(tau, B))
        fac = F.sub(tau, F.pw(tau, q))
        for i, j in PAIRS:
            lhs = F.sub(F.mul(F.pw(V[:, i], q), V[:, j]), F.mul(V[:, i], F.pw(V[:, j], q)))
            minor = F.sub(F.mul(A[:, i], B[:, j]), F.mul(A[:, j], B[:, i]))
            rhs = F.mul(fac, minor)
            bad += int(np.count_nonzero(lhs != rhs))
    return dict(q=q, Erweiterung='GF(%d^%d)' % (p, K), Paare=len(A), tau=len(taus),
                Abweichungen=bad)


def vanishing_dims(p, e):
    q = p ** e
    F = GF(p, e)
    pts = []
    for v in itertools.product(range(F.N), repeat=3):
        v = list(v)
        nz = [c for c in v if c]
        if not nz: continue
        first = next(c for c in v if c)
        if first != 1: continue          # normalised representative
        pts.append(v)
    assert len(pts) == q * q + q + 1
    pts = np.array(pts, dtype=np.int64)
    out = []
    for D in range(1, q + 3):
        mons = [(a, b, D - a - b) for a in range(D + 1) for b in range(D + 1 - a)]
        Mx = np.zeros((len(pts), len(mons)), dtype=np.int64)
        for c, (a, b, cc) in enumerate(mons):
            Mx[:, c] = F.mul(F.mul(F.pw(pts[:, 0], a), F.pw(pts[:, 1], b)), F.pw(pts[:, 2], cc))
        out.append((D, len(mons) - F.rank(Mx)))
    return dict(q=q, Punkte=len(pts), dim_verschwindend=out)


if __name__ == '__main__':
    print('(a) Identitaet G_ij(alpha+tau beta) = (tau - tau^q) * Minor_ij')
    for p, e, K in [(2, 1, 8), (3, 1, 6), (2, 2, 6), (5, 1, 4)]:
        print('   ', check_identity(p, e, K))
    print('(b) Formen vom Grad D, die auf ganz P^2(F_q) verschwinden')
    for p, e in [(2, 1), (3, 1), (2, 2), (5, 1)]:
        print('   ', vanishing_dims(p, e))
