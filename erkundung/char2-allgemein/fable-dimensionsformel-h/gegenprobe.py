# Außerhalb der Stufen, ungeprüft, kein Status.
"""Cross-check of the H-level identity and bounds of fable-dimensionsformel-h.md
on real decompositions of <3,2,m> from the repository.

Frame as in ../opus-kubik-fq/gegenprobe_f3.py: u' = M u G, v' = G^{-1} v,
w' = M^{-T} w with random M in GL3, G in GL2 over the working field, first
column normalised to a0 = 1.  Working field by ring of the file:
  Z, Z[1/2], Z[1/6] -> F_65521;  GF(3) -> GF(3^9);  GF(2) -> GF(2^14).
Files over F2(t) are skipped.

Per run: Brent before and after the frame change, DIM1, DIM2, and
  ID   : s - w = 2v - v0 + g_H - h2s
  DIMH : 5(s - w) = 5v - 2(m - x) - 5d - 5e - 5h* - 5h2s + 5g_H
  MAC  : Macaulay growth of hf = (r-m, m-n, n-s, s-w, ...)
  DIR  : hf(k+1) - hf(k) <= D_{k+1}(l) <= D_k(l), two random directions
  GAM  : 5 D_1(l) = 5 gamma_l - 2(m - x) - 5d - 5e,  gamma_l = dim S/(J + a_l J)

Usage: python3 gegenprobe.py SEED FILE [FILE...]
"""
import sys, json, random
from fractions import Fraction
import numpy as np
from kette import GF, Chain, report

_FIELDS = {}


def field_for(ring):
    key = 'gf3' if ring == 'GF(3)' else 'gf2' if ring == 'GF(2)' else 'p' if ring in ('Z', 'Z[1/2]', 'Z[1/6]') else None
    if key is None: return None
    if key not in _FIELDS:
        _FIELDS[key] = GF(3, 9) if key == 'gf3' else GF(2, 14) if key == 'gf2' else GF(65521, 1)
    return _FIELDS[key]


def load(path, p):
    d = json.load(open(path))
    m = d['format'][2] if 'format' in d else d['m']
    terms = d.get('summanden') or d.get('products')

    def red(x):
        fr = Fraction(str(x)); b = fr.denominator % p
        assert b != 0
        return (fr.numerator % p) * pow(b, p - 2, p) % p
    T = [tuple(np.array([[red(x) for x in row] for row in t[k]], dtype=np.int64) for k in 'uvw') for t in terms]
    return d.get('ring'), m, T


def brent_ok(F, m, U, V, Wt):
    for a in range(6):
        i, j = divmod(a, 2)
        Pm = F.matmul(F.mul(U[:, a:a + 1], V).T, Wt)
        want = np.zeros((2 * m, 3 * m), dtype=np.int64)
        for l in range(m): want[j * m + l, i * m + l] = 1
        if not np.array_equal(Pm, want): return False
    return True


def analyse(path, seed):
    ring = json.load(open(path)).get('ring')
    F = field_for(ring)
    name = path.split('/')[-1]
    if F is None:
        return dict(datei=name, uebersprungen='Ring %s' % ring)
    rng = random.Random(seed)
    _, m, T = load(path, F.p); r = len(T)
    U0 = np.array([u.reshape(6) for u, v, w in T]); V0 = np.array([v.reshape(2 * m) for u, v, w in T])
    W0 = np.array([w.reshape(3 * m) for u, v, w in T])
    assert brent_ok(F, m, U0, V0, W0), 'input is not a decomposition over the working field'

    def randinv(n):
        while True:
            A = np.array([[rng.randrange(F.N) for _ in range(n)] for _ in range(n)], dtype=np.int64)
            if F.rank(A) == n: return A
    while True:
        M = randinv(3); G = randinv(2)
        us = [F.matmul(F.matmul(M, u), G) for u, v, w in T]
        if all(u[0, 0] != 0 for u in us): break
    Mi = F.inverse(M); Gi = F.inverse(G)
    vs = [F.matmul(Gi, v) for u, v, w in T]
    ws = [F.matmul(Mi.T, w) for u, v, w in T]
    lam = np.array([u[0, 0] for u in us])
    us = [F.mul(u, F.inv(l)) for u, l in zip(us, lam)]
    ws = [F.mul(w, l) for w, l in zip(ws, lam)]
    U = np.array([u.reshape(6) for u in us]); V = np.array([v.reshape(2 * m) for v in vs])
    Wt = np.array([w.reshape(3 * m) for w in ws])
    assert brent_ok(F, m, U, V, Wt), 'frame is not a decomposition'
    a = [U[:, 2 * i] for i in range(3)]
    assert np.all(a[0] == 1)

    Jb = F.span(V[:, m:].T)
    ch = Chain(F, a[1], a[2], Jb, depth=5)
    Kp = F.nullspace(Wt.T, r)
    S = ch.P1(ch.J[0]); C = ch.P1(Kp)
    assert F.rank(np.vstack([Kp, S])) == len(Kp)
    d_ = ch.dims(); n, s, w = d_[1], d_[2], d_[3]
    k, dS, dC = len(Kp), len(S), len(C)
    assert d_[0] == m and k == r - 3 * m
    g = k - dS; rho = 3 * m - dS; d = dC - k - rho
    e = 3 * k - 3 * m + n - dC; hs = rho - 3 * n + s; v = n - s
    x = 5 * r - 24 * m
    res = dict(datei=name, koerper='GF(%d^%d)' % (F.p, F.k), seed=seed, m=m, x=x, n=n, s=s, w=w,
               g=g, d=d, e=e, hstar=hs,
               DIM1=(x == v + g + 2 * d + 2 * e + hs),
               DIM2=(5 * s == 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * hs))
    rep = report(ch, rng)
    res.update(rep)
    res['DIMH'] = (5 * (s - w) == 5 * v - 2 * (m - x) - 5 * d - 5 * e - 5 * hs - 5 * rep['h2s'] + 5 * rep['g_H'])
    gam_ok = True; gams = []
    for _ in range(2):
        l = (rng.randrange(1, F.N), rng.randrange(1, F.N))
        lv = F.add(F.mul(l[0], a[1]), F.mul(l[1], a[2]))
        gam = dS - len(ch.span(Jb, ch.mult(lv, Jb)))
        gams.append(gam)
        gam_ok &= (5 * ch.D(1, l) == 5 * gam - 2 * (m - x) - 5 * d - 5 * e)
    res['gamma_l'] = gams; res['GAM'] = gam_ok
    res['neue_schranke'] = 's-w = %d <= v + floor(v/3) = %d' % (s - w, v + v // 3)
    res['alle_wahr'] = all(res[k_] for k_ in ('DIM1', 'DIM2', 'ID', 'DIMH', 'MAC', 'DIR', 'GAM'))
    return res


if __name__ == '__main__':
    seed = int(sys.argv[1])
    for p in sys.argv[2:]:
        print(json.dumps(analyse(p, seed), ensure_ascii=False)); sys.stdout.flush()
