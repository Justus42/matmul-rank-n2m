# Außerhalb der Stufen, ungeprüft, kein Status.
"""Cross-check of the point-pair lemma of fable-dimensionsformel-h.md (§8) on
real decompositions of <3,2,m> with left factors over F_p, p = 2 or 3.

Frame as in gegenprobe.py, over GF(p^K), with tau = G10/G00 outside F_p.
xh = M^{-1} a are the left coordinates in which the original left factors are
F_p-rational.  For a rational point e of P^2(F_p) with a basis l, l' of the
linear forms through e:

  G_e      = l^p l' - l l'^p            (product of the p+1 rational lines through e)
  K_e(X)   = {(h, h') in X^2 : l' h = l h'}
  psi_e    = l^(p-1) l' h - l l'^(p-1) h'     (= G_e * h / l away from e)

Checked per run:
  MOORE : G_e(xh) = const_e * <e, alpha x beta> / lam^(p+1) at every place, zero on Y
  OMEGA : psi_e(K_e(J)) vanishes on Y
  INJ   : psi_e + psi_e' is injective on K_e(J) x K_e'(J) for all pairs e != e'
  BUDGET: dim( (psi_e K_e(J) + psi_e' K_e'(J)) ∩ S ) <= u_S for all pairs
  LEVEL : X = J_{p-1} (H for p = 2, W for p = 3):  psi_e(K_e(X)) inside S, and
          dim K_e(X) + dim K_e'(X) <= u_S,  dim K_e(X) >= 2 dim J_{p-1} - dim J_{p-2}

Usage: python3 punktepaar.py P SEED FILE [FILE...]
"""
import sys, json, random, itertools
import numpy as np
from kette import GF, Chain
from gegenprobe import load, brent_ok

_F = {}


def analyse(path, p, seed):
    if p not in _F: _F[p] = GF(2, 14) if p == 2 else GF(3, 9)
    F = _F[p]
    rng = random.Random(seed)
    ring, m, T = load(path, p); r = len(T)
    name = path.split('/')[-1]
    U0 = np.array([u.reshape(6) for u, v, w in T]); V0 = np.array([v.reshape(2 * m) for u, v, w in T])
    W0 = np.array([w.reshape(3 * m) for u, v, w in T])
    assert brent_ok(F, m, U0, V0, W0), 'not a decomposition over F_p'

    def randinv(n):
        while True:
            A = np.array([[rng.randrange(F.N) for _ in range(n)] for _ in range(n)], dtype=np.int64)
            if F.rank(A) == n: return A
    while True:
        M = randinv(3); G = randinv(2)
        us = [F.matmul(F.matmul(M, u), G) for u, v, w in T]
        if G[0, 0] == 0 or not all(u[0, 0] != 0 for u in us): continue
        tau = int(F.mul(G[1, 0], F.inv(G[0, 0])))
        if int(F.pw(tau, p)) != tau: break
    Mi = F.inverse(M); Gi = F.inverse(G)
    vs = [F.matmul(Gi, v) for u, v, w in T]
    ws = [F.matmul(Mi.T, w) for u, v, w in T]
    lam = np.array([u[0, 0] for u in us])
    us = [F.mul(u, F.inv(l)) for u, l in zip(us, lam)]
    ws = [F.mul(w, l) for w, l in zip(ws, lam)]
    U = np.array([u.reshape(6) for u in us]); V = np.array([v.reshape(2 * m) for v in vs])
    Wt = np.array([w.reshape(3 * m) for w in ws])
    assert brent_ok(F, m, U, V, Wt)
    a = [U[:, 2 * i] for i in range(3)]; b = [U[:, 2 * i + 1] for i in range(3)]
    c = [F.sub(b[i], F.mul(a[i], b[0])) for i in range(3)]
    Y = [t for t in range(r) if not (c[1][t] or c[2][t])]
    nrm = np.array([[(int(T[t][0][(i + 1) % 3, 0]) * int(T[t][0][(i + 2) % 3, 1])
                      - int(T[t][0][(i + 2) % 3, 0]) * int(T[t][0][(i + 1) % 3, 1])) % p for i in range(3)]
                    for t in range(r)])
    assert all((not nrm[t].any()) == (t in Y) for t in range(r))
    xh = F.matmul(Mi, np.array(a))                     # 3 x r

    Jb = F.span(V[:, m:].T)
    ch = Chain(F, a[1], a[2], Jb, depth=4)
    Kp = F.nullspace(Wt.T, r)
    S = ch.P1(ch.J[0]); C = ch.P1(Kp)
    dims = ch.dims(); n = dims[1]
    g = len(Kp) - len(S); d = len(C) - len(Kp) - (3 * m - len(S))
    uS = len(F.nullspace(S[:, Y].T, len(S))) if Y else len(S)

    pts = []
    for e in itertools.product(range(p), repeat=3):
        if any(e) and next(x for x in e if x) == 1: pts.append(e)

    def form(l):
        out = np.zeros(r, dtype=np.int64)
        for i in range(3):
            if l[i]: out = F.add(out, F.mul(l[i], xh[i]))
        return out

    def pairs(X, l1, l2):
        """K_e(X) as coefficient rows (c, c') with l2*(cX) = l1*(c'X)."""
        if len(X) == 0: return np.zeros((0, 0), dtype=np.int64)
        A_ = np.vstack([ch.mult(l2, X), F.neg(ch.mult(l1, X))])   # (2 dim X) x r
        return F.nullspace(A_.T, 2 * len(X))

    def psi(X, co, l1, l2):
        if len(co) == 0: return np.zeros((0, r), dtype=np.int64)
        k = len(X)
        h = F.matmul(co[:, :k], X); h2 = F.matmul(co[:, k:], X)
        A_ = F.mul(F.pw(l1, p - 1), l2); B_ = F.mul(l1, F.pw(l2, p - 1))
        return F.sub(F.mul(A_[None, :], h), F.mul(B_[None, :], h2))

    moore = True; omega = True; data = {}
    X = ch.J[p - 1]                                      # H for p = 2, W for p = 3
    level_in_S = True
    lamp = F.inv(F.pw(lam, p + 1))
    for e in pts:
        basis = [l for l in pts if sum(x * y for x, y in zip(l, e)) % p == 0][:2]
        l1, l2 = form(basis[0]), form(basis[1])
        Ge = F.sub(F.mul(F.pw(l1, p), l2), F.mul(l1, F.pw(l2, p)))
        dots = (nrm @ np.array(e)) % p
        const = None
        for t in range(r):
            if dots[t] == 0:
                moore &= (int(Ge[t]) == 0)
            else:
                q_ = int(F.mul(Ge[t], F.inv(F.mul(int(dots[t]), lamp[t]))))
                const = q_ if const is None else const
                moore &= (q_ == const)
        coJ = pairs(Jb, l1, l2); imJ = psi(Jb, coJ, l1, l2)
        omega &= (len(imJ) == 0 or not np.any(imJ[:, Y]))
        coX = pairs(X, l1, l2); imX = psi(X, coX, l1, l2)
        level_in_S &= (len(imX) == 0 or F.rank(np.vstack([S, imX])) == len(S))
        data[e] = (len(coJ), imJ, len(coX))
    inj = True; budget = True; lvl = True; maxcut = 0
    for e, e2 in itertools.combinations(pts, 2):
        kJ = data[e][0] + data[e2][0]
        both = [B for B in (data[e][1], data[e2][1]) if len(B)]
        rk = F.rank(np.vstack(both)) if both else 0
        inj &= (rk == kJ)
        if both:
            sp = F.span(*both)
            cut = len(sp) + len(S) - F.rank(np.vstack([sp, S]))
        else:
            cut = 0
        maxcut = max(maxcut, cut)
        budget &= (cut <= uS)
        lvl &= (data[e][2] + data[e2][2] <= uS)
    low = 2 * dims[p - 1] - dims[p - 2]
    res = dict(datei=name, p=p, seed=seed, m=m, r=r, Y=len(Y), kette=dims, g=g, d=d, u_S=uS,
               punkte=len(pts), dim_K_J=sorted(v_[0] for v_ in data.values()),
               dim_K_stufe=sorted(v_[2] for v_ in data.values()),
               untere_schranke_stufe=low,
               MOORE=bool(moore), OMEGA=bool(omega), INJ=bool(inj), BUDGET=bool(budget),
               max_schnitt_mit_S=maxcut, STUFE_in_S=bool(level_in_S), STUFE_budget=bool(lvl),
               STUFE_unten=all(v_[2] >= low for v_ in data.values()))
    res['alle_wahr'] = all(res[k_] for k_ in ('MOORE', 'OMEGA', 'INJ', 'BUDGET', 'STUFE_in_S', 'STUFE_budget', 'STUFE_unten'))
    return res


if __name__ == '__main__':
    p = int(sys.argv[1]); seed = int(sys.argv[2])
    for f in sys.argv[3:]:
        print(json.dumps(analyse(f, p, seed), ensure_ascii=False)); sys.stdout.flush()
