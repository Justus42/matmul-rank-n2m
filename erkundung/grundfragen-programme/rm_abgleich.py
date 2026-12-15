#!/usr/bin/env python3
"""Check the truncated polynomial model against the inputs of four texts in erkundung/n2n/.

Outside the stages, unverified, no status.

Companion to erkundung/n2n/opus-polynommodell-abgleich.md. The model is the one
of rm_model.py (erkundung/fable-grundfragen.md, section 3.6): N random points of
F_p^(n-1), p = 2^31 - 1, a(X) = polynomials of degree <= 1, b(Y) = polynomials of
degree <= D, x_0 a random direction with u = a(x_0) without zeros. There is no
output map W and no derivative family; the space ker W is replaced by the
ambient space, which only ever sees polynomials of degree <= D + 2.

The length is r = (n+2) m + e with e = e_min, the smallest e with
h <= l + (n-1) e (Yang's equation (1)), l <= m + e and e >= n - 3 (Yang's
Theorem 2). Every input that can be stated on the slice data is then checked in
its form for general e (the texts state most of them for e = 1 resp. e = 3).
Each line of the output has an identifier that matches the table in the report:

    BF-..  erkundung/n2n/chatgpt-n4-beweisfassung.md
    MN-..  erkundung/n2n/chatgpt-moonshot-n4-alle-m.md
    PV-..  erkundung/n2n/chatgpt-produktvariante.md
    M5-..  erkundung/n2n/chatgpt-moonshot-525.md   (only for n = 5)

Status words: ok (holds), FAIL (violated), vacuous (a hypothesis is false in the
model, so the statement says nothing), na (needs F_q or another object the
model does not have; a number is printed for information).

Usage:  python3 rm_abgleich.py [--seeds S1,S2] N:D [N:D ...]     e.g.  rm_abgleich.py 4:2 4:3
Exit code 0 if no check fails and both seeds give identical lines.
Needs numpy, kernel_ledger.py and rm_model.py in the same directory.
"""
import argparse
import itertools
import sys
from math import comb

import numpy as np

from kernel_ledger import P, echelon, modmat, nullspace, rank
from rm_model import evaluate, expected, monomials, upto


# ---------------------------------------------------------------- linear algebra modulo P

def mm(*mats):
    out = mats[0]
    for nxt in mats[1:]:
        out = modmat(out, nxt)
    return out


def hs(mats, rows):
    mats = [x for x in mats if x.shape[1] > 0]
    return np.hstack(mats) % P if mats else np.zeros((rows, 0), dtype=np.int64)


def vs(mats):
    return np.vstack(mats) % P


def rk(mat):
    return rank(mat) if mat.size else 0


def inv(mat):
    k = mat.shape[0]
    red, piv = echelon(np.hstack([mat % P, np.eye(k, dtype=np.int64)]))
    assert piv[:k] == list(range(k)), 'singular matrix'
    return red[:, k:]


def colbasis(mat):
    if mat.shape[1] == 0:
        return mat
    return mat[:, echelon(mat)[1]]


def quotient(sub, dim):
    """A matrix whose kernel is the column space of sub (rows: a basis of the annihilator)."""
    if sub.shape[1] == 0 or rk(sub) == 0:
        return np.eye(dim, dtype=np.int64)
    return nullspace(sub.T).T


def contained(a, b):
    if a.shape[1] == 0:
        return True
    return rk(hs([b, a], a.shape[0])) == rk(b)


def kernel(mat, cols):
    if mat.shape[0] == 0:
        return np.eye(cols, dtype=np.int64)
    return nullspace(mat)


def aug(maps):
    """Alternating augmentation of g_1..g_k: free entry c_ij (i < j) -> +g_j in component i, -g_i in component j."""
    k = len(maps)
    zero = np.zeros_like(maps[0])
    blocks = []
    for i, j in itertools.combinations(range(k), 2):
        col = [zero] * k
        col[i] = maps[j]
        col[j] = (-maps[i]) % P
        blocks.append(np.vstack(col))
    return np.hstack(blocks) % P


def ceil_div(a, b):
    return -(-a // b)


# ---------------------------------------------------------------- the model

def build(n, deg, seed):
    rng = np.random.default_rng(seed)
    v = n - 1
    m = upto(v, deg)
    npts = upto(v, deg + 2) + 5
    pts = rng.integers(0, P, size=(npts, v), dtype=np.int64)
    b = evaluate(pts, monomials(v, deg))
    lin = evaluate(pts, monomials(v, 1))
    while True:
        basis = rng.integers(0, P, size=(n, n), dtype=np.int64)
        ax = modmat(lin, basis)
        if rank(basis) == n and np.all(ax[:, 0]):
            break
    unisolvent = rank(evaluate(pts, monomials(v, deg + 2))) == upto(v, deg + 2)
    return rng, m, ax, b, unisolvent


def analyse(n, deg, seed):
    rng, m, ax, b, unisolvent = build(n, deg, seed)
    npts = ax.shape[0]
    lines = []

    def chk(ident, cond, text, status=None):
        if status is None:
            status = 'ok' if cond else 'FAIL'
        lines.append((ident, status, text))

    def rvec(k, cols=1):
        return rng.integers(0, P, size=(k, cols), dtype=np.int64)

    u = ax[:, 0]
    uinv = np.array([pow(int(x), P - 2, P) for x in u], dtype=np.int64)
    psi = [(ax[:, [c]] * b) % P for c in range(n)]                  # Psi(x_c, .) : Y -> F^N
    aj = quotient(psi[0], npts)                                     # kernel J = Psi(x_0, Y)
    F = [mm(aj, psi[c]) for c in range(n)]                          # F_c : Y -> Q
    side = list(range(1, n))

    def comb_x(c):
        """F_x, Psi_x and a(x) for x = sum c_i x_i."""
        fx = sum((int(c[i]) * F[i]) % P for i in range(n)) % P
        px = sum((int(c[i]) * psi[i]) % P for i in range(n)) % P
        return fx, px, mm(ax, c.reshape(n, 1))[:, 0]

    rho = rk(F[1])
    l = rk(hs([F[i] for i in side], F[1].shape[0]))
    h = rk(aug([F[i] for i in side]))
    dbas = kernel(vs([F[i] for i in side]), m)                      # D
    s = dbas.shape[1]
    k = m - s
    nker = kernel(F[1], m)                                          # N = ker F_1
    delta = rk(hs([mm(F[i], nker) for i in side[1:]], F[1].shape[0]))
    kappa = nker.shape[1] - s
    emin = max(ceil_div(h - l, n - 1), l - m, n - 3)
    e = emin
    tau = 3 * rho - l if n == 4 else None

    # U = Y / D with a section
    if s:
        piu = quotient(dbas, m)
        piv = echelon(piu)[1]
        sel = np.zeros((m, k), dtype=np.int64)
        for col, p in enumerate(piv):
            sel[p, col] = 1
        sigma = mm(sel, inv(piu[:, piv]))
    else:
        piu = np.eye(m, dtype=np.int64)
        sigma = np.eye(m, dtype=np.int64)
    f = [mm(F[c], sigma) for c in range(n)]                         # f_c : U -> Q
    rows_q = F[1].shape[0]
    assert all(np.array_equal(F[c], mm(f[c], piu)) for c in range(n))
    ai = quotient(colbasis(f[1]), rows_q)                           # modulo I = im f_1
    fbar = [mm(ai, f[i]) for i in side[1:]]                         # bar f_2, ..., bar f_{n-1}
    q = rk(hs(fbar, ai.shape[0]))
    mker = kernel(vs(fbar), k)                                      # M
    t = k - mker.shape[1]
    j = k - rho                                                     # dim N_U

    # return maps: R_c = L0 Psi_c, valid on D
    piv0 = echelon(psi[0].T)[1]
    l0 = np.zeros((m, npts), dtype=np.int64)
    l0[:, piv0] = inv(psi[0][piv0, :])
    R = [mm(l0, psi[c]) for c in range(n)]
    G = [mm(piu, R[i], dbas) for i in side] if s else []
    pstar = rk(hs(G, k)) if s else 0
    ustar = colbasis(hs(G, k)) if s else np.zeros((k, 0), dtype=np.int64)

    exp = expected(n, deg)
    head = ('n=%d D=%d: m=%d e=%d r=%d | rho=%d l=%d h=%d delta=%d s=%d k=%d j=%d kappa=%d q=%d t=%d p*=%d%s'
            % (n, deg, m, e, (n + 2) * m + e, rho, l, h, delta, s, k, j, kappa, q, t, pstar,
               ' tau=%d' % tau if tau is not None else ''))

    # ------------------------------------------------ model set-up
    chk('MOD-1', unisolvent, 'points unisolvent for degree <= D+2 (products are faithful)')
    chk('MOD-2', all(rk(x) == m for x in psi) and rk(b) == m, 'b injective, Psi(x_c, .) injective for the basis')
    chk('MOD-3', m == exp['m'] and s == exp['s'] and rho == exp['rho'] and l == exp['l'] and h == exp['h']
        and delta == 0, 'formulas of fable-grundfragen 3.6 for m, s, rho, l, h, delta')
    chk('MOD-4', m + l <= 2 * m + e, 'ker W stand-in: dim P_{D+1} = m + l <= 2m + e = dim ker W  (%d <= %d)' % (m + l, 2 * m + e))

    # ------------------------------------------------ Beweisfassung
    chk('BF-1', e >= n - 3, "Yang Satz 2: e >= n - 3  (e = %d)" % e)
    chk('BF-2', bool(np.all(ax)) and bool(np.all(b.any(axis=1))), 'no zero term: all a_j(x_c), b_j nonzero, u without zeros')
    ok = True
    for _ in range(6):
        cx, cy = rvec(n)[:, 0], rvec(m)
        fx, px, axv = comb_x(cx)
        ok &= rk(px) == m and rk((ax * mm(b, cy)) % P) == n
    chk('BF-4', ok, '(SN) on random pure tensors: y -> Psi(x,y) and x -> Psi(x,y) injective')
    chk('BF-8', h <= l + (n - 1) * e, "Yang (1): h <= l + (n-1)e  (%d <= %d)" % (h, l + (n - 1) * e))
    maxr = max(rk(comb_x(rvec(n)[:, 0])[0]) for _ in range(6))
    chk('BF-9', n - 1 <= rho <= l <= m + e and maxr == rho, 'n-1 <= rho <= l <= m+e, rho = max rank  (%d,%d,%d,%d)' % (rho, l, m + e, maxr))
    ok_c = True
    if s:
        for a_ in side:
            for b_ in side:
                ok_c &= np.array_equal(mm(f[a_], G[b_ - 1]), mm(f[b_], G[a_ - 1]))
    if n == 4:
        chk('BF-11', h >= 2 * rho + delta + t, '(S_t): h >= 2 rho + delta + t  (%d >= %d)' % (h, 2 * rho + delta + t))
        chk('BF-12', 2 * h >= 3 * rho + l + 2 * delta, '(S): 2h >= 3 rho + l + 2 delta')
        chk('BF-13', 3 * rho + 2 * delta <= l + 6 * e <= m + 7 * e and m - rho - 2 * delta <= s <= m - rho,
            '(Zahl) for general e: 3rho+2delta <= l+6e <= m+7e, m-rho-2delta <= s <= m-rho')
    # (S_y), injectivity of E_y, A.b(D) in B, (Gdim)
    if s:
        ok_ret = all(np.array_equal(mm(psi[0], R[c], dbas), mm(psi[c], dbas)) for c in range(n))
        ok_sy, ok_inj = True, True
        for _ in range(4):
            yv = mm(dbas, rvec(s))
            mu = (mm(b, yv)[:, 0] * uinv) % P
            for c in range(n):
                ok_sy &= np.array_equal(mm(b, R[c], yv)[:, 0], (mu * ax[:, c]) % P)
            ok_inj &= rk(hs([mm(R[c], yv) for c in range(n)], m)) == n and np.array_equal(mm(R[0], yv), yv)
        chk('BF-14', ok_ret and ok_sy and ok_inj, '(S_y): b(E_y x) = mu_y . a(x), E_y x_0 = y, E_y injective')
        abd = hs([((ax[:, c] * uinv) % P)[:, None] * mm(b, dbas) % P for c in range(n)], npts)
        dim_abd = rk(abd)
        chk('BF-14b', contained(abd, b), 'A . b(D) is contained in B')
        # (QS)
        nq = comb(n + 1, 2)
        ok_qs = True
        for _ in range(4):
            yv = mm(dbas, rvec(s))
            mu = (mm(b, yv)[:, 0] * uinv) % P
            quad = hs([((mu * ax[:, i1]) % P * ax[:, i2] % P)[:, None] for i1, i2 in
                       itertools.combinations_with_replacement(range(n), 2)], npts)
            ok_qs &= rk(quad) == nq
        chk('BF-16', ok_qs, '(QS): Sym^2 X -> F^r, xx\' -> mu_y . a(x) . a(x\') injective (rank %d) for random y in D' % nq)
        chk('BF-17', ok_c, '(C): f_i G_j = f_j G_i for all side directions')
        chk('BF-18', dim_abd - s == pstar, '(Gdim): dim U_* = dim(A . b(D)) - s  (%d = %d - %d)' % (pstar, dim_abd, s))
        g1_in_m = contained(G[0], mker)
        chk('BF-19a', g1_in_m, 'G_1(D) is contained in M')
        if n == 4:
            disj = rk(hs(fbar, ai.shape[0])) == rk(fbar[0]) + rk(fbar[1])
            samek = contained(kernel(fbar[0], k), kernel(fbar[1], k)) and contained(kernel(fbar[1], k), kernel(fbar[0], k))
            if disj and samek:
                chk('BF-19b', contained(G[1], mker) and contained(G[2], mker), 'disjoint images, equal kernels => G_2(D), G_3(D) in M')
            else:
                chk('BF-19b', True, 'disjoint images and equal kernels of bar f_2, bar f_3: %s, %s' % (disj, samek), 'vacuous')

        def image(yv):
            return hs([mm(R[c], yv) for c in range(n)], m)
        inter, sums = [], []
        pairs = [(rvec(s), rvec(s)) for _ in range(8)]
        for i1, i2 in itertools.islice(itertools.combinations(range(s), 2), 30):
            c1 = np.zeros((s, 1), dtype=np.int64); c1[i1] = 1
            c2 = np.zeros((s, 1), dtype=np.int64); c2[i2] = 1
            pairs.append((c1, c2))
        if s >= 2:
            for c1, c2 in pairs:
                i1, i2 = image(mm(dbas, c1)), image(mm(dbas, c2))
                tot = rk(hs([i1, i2], m))
                sums.append(tot)
                inter.append(rk(i1) + rk(i2) - tot)
            chk('BF-20', max(inter) <= 1, '(I1): dim(E_y\'(X) cap E_y\'\'(X)) <= 1  (seen %d..%d)' % (min(inter), max(inter)))
            chk('BF-21', min(sums) >= 2 * n - 1, '(P7): dim(A . b(D\')) >= %d  (seen %d..%d)' % (2 * n - 1, min(sums), max(sums)))
            chk('BF-22', dim_abd >= s + 2 * n - 3, '(P_s): dim(A . b(D)) >= s + %d  (%d >= %d)' % (2 * n - 3, dim_abd, s + 2 * n - 3))
            chk('BF-23', s <= m - (2 * n - 3), '(K5): s <= m - %d' % (2 * n - 3))
            if n == 4 and s == m - 5:
                chk('BF-23b', pstar == k == 5, '(Gspan): s = m-5 => U_* = U, dim U = 5')
            elif n == 4 and s == m - 6:
                chk('BF-23b', k == 6 and pstar >= 5, '(G6): s = m-6 => dim U = 6, dim U_* >= 5  (p* = %d)' % pstar)
            elif n == 4:
                chk('BF-23b', True, '(Gspan)/(G6): s not in {m-5, m-6}', 'vacuous')
        # D_0 and (HK), (Qshort)
        d0c = kernel(vs(G), s)
        d = d0c.shape[1]
        d0 = mm(dbas, d0c)
        if n == 4:
            htil = aug(f[1:])
            gam = vs([G[2], (-G[1]) % P, G[0]])
            chk('BF-24', rk(htil) == h and not mm(htil, gam).any() and rk(gam) == s - d and s - d <= 3 * k - h,
                '(HK): Gamma(D) in ker H~, rank Gamma = s - d, s - d <= 3 dim U - h  (%d <= %d)' % (s - d, 3 * k - h))
        if d > 0:
            v0 = hs([(((ax[:, i1] * uinv) % P * ax[:, i2] % P * uinv % P)[:, None] * mm(b, d0)) % P
                     for i1, i2 in itertools.combinations_with_replacement(range(n), 2)], npts)
            dv0 = rk(v0)
            chk('BF-25', dv0 >= d - 1 + nq and contained(v0, abd) and d - 1 + nq <= m,
                '(Qshort): dim V_0 >= d + %d, V_0 in A.b(D) in B, d + %d <= m  (d=%d, dim V_0=%d, m=%d)'
                % (nq - 1, nq - 1, d, dv0, m))
        else:
            chk('BF-25', True, '(Qshort): d = 0', 'vacuous')
        if s == 1:
            yv = dbas
            mu = (mm(b, yv)[:, 0] * uinv) % P
            quad = hs([((mu * ax[:, i1]) % P * ax[:, i2] % P)[:, None] for i1, i2 in
                       itertools.combinations_with_replacement(range(n), 2)], npts)
            cap = rk(quad) + m - rk(hs([quad, psi[0]], npts))
            lhs = rk(hs([mm(f[i], ustar) for i in side], rows_q))
            chk('BF-26', lhs == nq - cap and lhs >= nq - m and nq + m - cap <= 2 * m + e and pstar == n - 1,
                '(Qmin): dim sum f_i(U_*) = %d - dim(Q_y cap J) >= %d - m, Q_y + J inside ker W  (%d = %d - %d)'
                % (nq, nq, lhs, nq, cap))
        else:
            chk('BF-26', True, '(Qmin): s != 1', 'vacuous')
    else:
        chk('BF-14', True, 's = 0', 'vacuous')
    # pencil: (MP), (Def), (BS), delta
    if j == 0:
        crk = [rk(x) for x in fbar]
        eps = [rho - c for c in crk]
        e_r = sum(crk) - q
        chk('BF-27', True, '(MP), (MPmix): N_U = 0, the blocks B_i, Z_i are empty', 'vacuous')
        chk('BF-28', (n - 2) * rho - delta - q == sum(eps) + e_r and q <= 2 * rho - delta and l <= 3 * rho - delta
            if n == 4 else (n - 2) * rho - delta - q == sum(eps) + e_r,
            '(Def)/(BS): %d rho - delta - q = sum eps_i + e_T + e_R  (%d = %d + 0 + %d)'
            % (n - 2, (n - 2) * rho - delta - q, sum(eps), e_r))
    else:
        chk('BF-27', False, 'N_U != 0: pencil blocks not implemented', 'FAIL')
    chk('BF-34', delta <= 1, '(D1): delta <= 1  (delta = %d)' % delta)
    if n == 4:
        chk('BF-29', 2 * q <= 3 * t + (k - pstar) and q >= rho + delta + t - 3 * e,
            '(SS/SS6) for general codim: 2q <= 3t + codim U_*, q >= rho+delta+t-3e  (%d <= %d, %d >= %d)'
            % (2 * q, 3 * t + k - pstar, q, rho + delta + t - 3 * e))
        chk('BF-30', True, '(Tline), (Inv), basis change of 4.3: need delta = 1', 'vacuous')
        disjr = rk(hs(fbar, ai.shape[0])) == rk(fbar[0]) + rk(fbar[1])
        samek = contained(kernel(fbar[0], k), kernel(fbar[1], k)) and contained(kernel(fbar[1], k), kernel(fbar[0], k))
        chk('BF-33', True, '(SI) hypotheses: ker C_2 = ker C_3: %s, R_2 cap R_3 = 0: %s, h = 2rho+delta+t: %s'
            % (samek, disjr, h == 2 * rho + delta + t), 'vacuous' if not (samek and disjr and h == 2 * rho + delta + t) else 'ok')

    # ------------------------------------------------ Moonshot n = 4
    if n == 4 and m < 10:
        chk('MN-0', True, 'Moonshot n = 4 is stated for m >= 10; m = %d' % m, 'vacuous')
    if n == 4 and s and m >= 10:
        chk('MN-3', h <= l + 3 * e and 3 <= rho <= l <= m + e and 3 * rho + 2 * delta <= m + 7 * e and 0 <= j <= 2 * delta,
            '(Z) for general e: h <= l+3e, 3 <= rho <= l <= m+e, 3rho+2delta <= m+7e, 0 <= j <= 2 delta')
        chk('MN-5', s >= 2 and 3 * s >= 2 * m - 7 * e - 4 * delta, 's >= 2 and 3s >= 2m - 7e - 4 delta  (s = %d)' % s)
        chk('MN-7', pstar >= 5, '(P5): dim U_* >= 5  (p* = %d)' % pstar)
        chk('MN-8', t <= rho, 't <= rho')
        chk('MN-9', q >= rho + delta + t - 3 * e, '(Qlo) for general e: q >= rho + delta + t - 3e')
        chk('MN-10', 2 * q <= 3 * t + k - pstar and t >= 2 * rho + 2 * delta - k + pstar - 6 * e and 2 * q <= 3 * t + k - 5,
            'Lemma 1: 2q <= 3t + k - p*, t >= 2rho+2delta-k+p*-6e; (SSk) 2q <= 3t + k - 5')
        # section 3: every maximal rank direction
        ok_ker, ok_inv, ok_var, ok_l1, gx_ranks, mx_dims = True, True, True, True, [], []
        maxrank = []
        for _ in range(5):
            cx = rvec(n)[:, 0]
            fx, px, axv = comb_x(cx)
            if rk(fx) != rho:
                continue
            maxrank.append(cx)
            kx = kernel(fx, m)
            ok_ker &= kx.shape[1] == s and contained(dbas, kx)
            cw = [rvec(n)[:, 0] for _ in range(2)]
            fw = [comb_x(c)[0] for c in cw]
            if rk(np.vstack([np.eye(1, n, 0, dtype=np.int64), cx[None], cw[0][None], cw[1][None]])) < n:
                continue
            ok_inv &= rk(hs([fx] + fw, rows_q)) == l and rk(aug([fx] + fw)) == h
            fxu = mm(fx, sigma)
            fwu = [mm(x, sigma) for x in fw]
            aix = quotient(colbasis(fxu), rows_q)
            fwbar = [mm(aix, x) for x in fwu]
            mx = kernel(vs(fwbar), k)
            tx = k - mx.shape[1]
            qx = rk(hs(fwbar, aix.shape[0]))
            rx = sum((int(cx[c]) * R[c]) % P for c in range(n)) % P
            gx = mm(piu, rx, dbas)
            gx_ranks.append(rk(gx))
            mx_dims.append(mx.shape[1])
            ok_var &= contained(gx, mx) and rk(gx) <= mx.shape[1] and rk(gx) <= 6 * e - pstar
            ok_l1 &= qx == q and 2 * qx <= 3 * tx + k - pstar
        chk('MN-12', ok_ker and len(maxrank) >= 3, 'delta = 0: ker F_x = D for every maximal rank x tested (%d)' % len(maxrank))
        chk('MN-13', ok_inv, 'l, h unchanged for other completions (x, w_2, w_3)')
        chk('MN-14', ok_var and ok_l1, '(Var) for general e: G_x(D) in M_x, rk G_x <= dim M_x, rk G_x <= 6e - p*  (rk G_x %s, dim M_x %s, 6e-p* = %d)'
            % (sorted(set(gx_ranks)), sorted(set(mx_dims)), 6 * e - pstar))
        if len(maxrank) >= 3:
            gs = [mm(piu, sum((int(c[i]) * R[i]) % P for i in range(n)) % P, dbas) for c in maxrank[:3]]
            chk('MN-15', rk(hs(gs, k)) == pstar, 'U_* = sum of G_x(D) over three maximal rank directions')
        chk('MN-16', True, 'Lemma 2 (Line), (Sat), section 4: need delta = 1', 'vacuous')

    # ------------------------------------------------ Produktvariante
    starrhs2 = 2 * (n - 3) * rho + 2 * delta + (n - 5) * (l - rho)
    chk('PV-4', 2 * (h - l) >= starrhs2, '(4) star estimate: h - l >= (n-3)rho + delta + (n-5)(l-rho)/2  (%d >= %s)'
        % (h - l, starrhs2 / 2))
    chk('PV-3', (n - 1) * e >= h - l, '(3) = Yang (1)')
    ok9 = True
    for _ in range(4):
        fx = comb_x(rvec(n)[:, 0])[0]
        ok9 &= m - kernel(fx, m).shape[1] == rk(fx) <= rho
    chk('PV-9', ok9, '(9): codim_J {j : T_x j in J} = rk F_x <= rho')
    if n >= 5:
        uu = (n - 1) * e - (h - l)
        ww2 = 2 * (h - l) - starrhs2
        chk('PV-5', (n - 1) * e >= (n - 3) * rho and uu >= 0 and ww2 >= 0,
            '(5): (n-1)e >= (n-3)rho  (%d >= %d), balance terms u = %d, w = %s' % ((n - 1) * e, (n - 3) * rho, uu, ww2 / 2))
    chk('PV-10', True, '(10) m <= (q^2+q) rho needs F_q; for q = 2: %d <= %d' % (m, 6 * rho), 'na')
    if n == 4:
        chk('PV-11', tau >= 0 and 2 * (h - l) >= tau + 2 * delta and 3 * e >= h - l and tau + 2 * delta <= 6 * e,
            '(11): tau = 3rho - l = %d >= 0, 3e >= h - l >= tau/2 + delta, tau + 2delta <= 6e' % tau)
        chk('PV-12', s == m - rho - kappa and kappa <= 2 * delta and tau + kappa <= 6 * e,
            '(12): d = m - rho - kappa, kappa <= 2 delta, tau + kappa <= 6e  (kappa = %d)' % kappa)
        chk('PV-18', kappa <= tau, 'section 2.5: kappa <= tau')
        chk('PV-17', 2 * m <= e + tau + 3 * s + 3 * kappa, '(17): 2m <= e + tau + 3d + 3kappa  (%d <= %d)' % (2 * m, e + tau + 3 * s + 3 * kappa))
        if s:
            ok13, ok14, codims, caps = True, True, [], []
            for _ in range(5):
                cx, cw = rvec(n)[:, 0], rvec(n)[:, 0]
                fx, _, _ = comb_x(cx)
                fw, _, _ = comb_x(cw)
                rx = sum((int(cx[c]) * R[c]) % P for c in range(n)) % P
                rw = sum((int(cw[c]) * R[c]) % P for c in range(n)) % P
                ok13 &= np.array_equal(mm(fw, rx, dbas), mm(fx, rw, dbas))
                if rk(fw) == rho:
                    cap = rk(fx) + rk(fw) - rk(hs([fx, fw], rows_q))
                    cod = rk(mm(piu, rx, dbas))
                    caps.append(cap)
                    codims.append(cod)
                    ok14 &= cap <= tau and cod <= tau + kappa
            chk('PV-13', ok13, '(13): F_w(E_x y) = F_x(E_w y)')
            chk('PV-14', ok14 and codims, '(14), (15): dim(I_u cap I_w) <= tau, codim_D{y : E_u y in D} <= tau + kappa  (caps %s, codims %s)'
                % (sorted(set(caps)), sorted(set(codims))))
        chk('PV-16', True, '(16) d <= (q^2+q-1)(tau+kappa) needs F_q; for q = 2: %d <= %d' % (s, 5 * (tau + kappa)), 'na')

    # ------------------------------------------------ Moonshot 525 (n = 5)
    if n == 5:
        nq = comb(n + 1, 2)
        chk('M5-1', h - l <= (n - 1) * e and 2 * (h - l) >= starrhs2,
            'budget h - l <= 4e = %d, star h - l >= 2 rho + delta = %d  (h - l = %d)' % (4 * e, 2 * rho + delta, h - l))
        chk('M5-2', s == 0 or nq <= 2 * m + e, 'group Q: s >= 1 => %d independent weighted quadrics in ker W, %d <= 2m + e = %d'
            % (nq, nq, 2 * m + e))
        star = []
        zero = np.zeros_like(f[1])
        for jj in range(2, n):
            col = [zero] * (n - 1)
            col[0] = f[jj]
            col[jj - 1] = (-f[1]) % P
            star.append(np.vstack(col))
        dsh = rk(np.hstack(star))
        hc = aug(fbar)
        t5 = rk(hc)
        ex = h - l - (n - 3) * rho - delta
        kap5 = max(rk(sum((int(c) * x) % P for c, x in zip(rvec(n - 2)[:, 0], fbar)) % P) for _ in range(5))
        chk('M5-3', dsh == (n - 2) * rho + delta, 'dim S_H = 3 rho + delta = %d' % dsh)
        chk('M5-4', h >= (n - 2) * rho + delta + t5 and 0 <= ex <= (n - 1) * e - (n - 3) * rho - delta and t5 <= q + ex,
            '(S3) for general e: h >= 3rho + delta + t, 0 <= e\' <= 4e - 2rho - delta, t <= q + e\'  (t = %d, e\' = %d)' % (t5, ex))
        chk('M5-5', t5 >= ceil_div(3 * kap5 + q, 2) and ceil_div(q, 3) <= kap5 <= (q + 2 * ex) // 3,
            '(HC), (Kappa): t >= ceil((3kappa+q)/2), ceil(q/3) <= kappa <= floor((q+2e\')/3)  (kappa = %d, q = %d)' % (kap5, q))
        chk('M5-6', True, '(MP3), (MPmix3), (Omega), (Tann): N = 0 in U = Y/D, the blocks B_i are empty', 'vacuous')
        chk('M5-7', True, 'T groups: need D = 0 and dim N = 1; model has s = %d' % s, 'vacuous')
    return head, lines


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('cases', nargs='+', help='N:D with n = N and degree D')
    parser.add_argument('--seeds', default='1,2')
    args = parser.parse_args()
    seeds = [int(x) for x in args.seeds.split(',')]
    all_ok = True
    for case in args.cases:
        n, deg = (int(x) for x in case.split(':'))
        results = [analyse(n, deg, seed) for seed in seeds]
        head, lines = results[0]
        stable = all(x == results[0] for x in results[1:])
        all_ok &= stable
        print(head + ('' if stable else ' | UNSTABLE between seeds'))
        for ident, status, text in lines:
            all_ok &= status != 'FAIL'
            print('  %-7s %-7s %s' % (ident, status, text))
        print(flush=True)
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
