"""Number tests of the <4,2,m> tool block (register, addendum 16.12.2026) in a form for <n,2,m>,
applied to the open states of <5,2,5> at length 38 and to the A10 profile of <3,2,10> at length 49.
Inventory only, no proofs.  Every test is a necessary condition taken from a report; the report
(opus-werkzeuge-n2m-allgemein.md, section 3) names the source and says whether the form is
literal (W), adapted (A) or derived here (hergeleitet).

Pencil frame <n,2,m> at length r = (n+2)m + e:
  dim K = 2m + e, dim Q = m + e, l <= m + e, lambda = m + e - l,
  dim R_z = m + l, dim L(syzygy) = (n-1)m - l, upsilon = (n-1)e + l - h = Delta + eta1 + eta2.

Parts:
  1. selfcheck: at n = 4 the general formulas reproduce the Delta = 0 tests of
     opus-vorsortierung-4m-m6-m7/vorsortierung.py (read only) on the residues m = 6..9.
  2. <5,2,5>: the 27 states (24 for char != 2) of opus-gegenlesung-525-rest-tv.md section 5,
     per state and per kappa branch.
  3. A10: translation of the profile (v,g,d,e,h*,n,s) of the A family into (rho,l,h,delta,s,Delta),
     check against A10 and B10, then the same tests.

Run in this folder:  python3 -I werkzeuge_n.py > ausgabe.txt
"""
import os
import sys
from math import comb

here = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True


# ---------------------------------------------------------------- general number tests

def frame(n, m, r):
    e = r - (n + 2) * m
    return dict(n=n, m=m, r=r, e=e, dimK=2 * m + e, dimQ=m + e)


def ups(F, l, h):
    return (F['n'] - 1) * F['e'] + l - h


def lam(F, l):
    return F['m'] + F['e'] - l


def root_interval(F, P):
    """Delta = 0 (R constant): STR (n >= 3, dim L > 0): (n-1)m - l < (n-1)d,
    SV: d <= rho - delta, WS2/WS3: d >= (n-1)(m - rho) + [j > 0].  Returns (lo, hi, lo_str)."""
    n, m = F['n'], F['m']
    rho, l, h, delta, s = P
    j = m - s - rho
    gL = (n - 1) * m - l
    lo_str = gL // (n - 1) + 1 if gL > 0 else 0          # strict: (n-1)d > gL
    lo_ws = (n - 1) * (m - rho) + (1 if j > 0 else 0)
    return max(lo_str, lo_ws), rho - delta, lo_str


def delta0_tests(F, P):
    """tags of the failing Delta = 0 tests (empty list = state survives)."""
    n, m = F['n'], F['m']
    rho, l, h, delta, s = P
    tags = []
    lo, hi, lo_str = root_interval(F, P)
    if lo_str > hi:
        tags.append(f'STR((n-1)m-l={(n-1)*m-l} < {n-1}d <= {(n-1)*hi})')
    elif lo > hi:
        tags.append(f'WS(d in [{lo},{hi}])')
    if n * s > m:
        tags.append(f'FR(ns={n*s} > m)')
    if s >= 1 and comb(n + 1, 2) * s > m + l:
        tags.append(f'Q{comb(n+1,2)*s}(m+l={m+l})')
    return tags


def az_test(F, P):
    """Astra §4.1 count lemma on P = R constant, H = Y (vorsortierung 'AZ', n-general):
    dim P_{v,x} = l - rho; 0 => g <= d, 1 => g <= 2d, g = (n-1)m - l, d <= rho - delta."""
    n, m = F['n'], F['m']
    rho, l, h, delta, s = P
    g = (n - 1) * m - l
    if l - rho == 0 and g > rho - delta:
        return f'AZ0(g={g} > d)'
    if l - rho == 1 and g > 2 * (rho - delta):
        return f'AZ1(g={g} > 2d)'
    return None


def cdim(F, h):
    """CDIM: dim C = (n-1)m + h (n-free)."""
    return (F['n'] - 1) * F['m'] + h


def c_full(F, s):
    """dimension of ker(X (x) Sym^2 X (x) D -> Sym^3 X (x) D) (C40 at n = 4, s = 2)."""
    n = F['n']
    return (n * comb(n + 1, 2) - comb(n + 2, 3)) * s


def klein_rank(n):
    """lower bound for rk BEXT: a subspace of Lambda^2 k^n without nonzero decomposable vector has
    dimension <= C(n-2, 2) (codimension of Gr(2,n) in P(Lambda^2)), so rk >= C(n,2) - C(n-2,2) = 2n-3."""
    return comb(n, 2) - comb(n - 2, 2)


def row_budget(F, l):
    """SC/ROW at Delta = 0: n_S >= 2(m + l), n_M >= (n-1)m - l, excess = lambda."""
    m, n, r = F['m'], F['n'], F['r']
    nS, nM = 2 * (m + l), (n - 1) * m - l
    return nS, nM, r - nS - nM


def hh_bound(F):
    """HH (hull): (m - d) + (n-1)(m - rho+) <= m with d <= rho+  =>  rho+ >= ceil((n-1)m/n)."""
    n, m = F['n'], F['m']
    return -(-(n - 1) * m // n)


def spec_t(F, P, t):
    """SPEC-t, n-general: l - rho <= (n-2)t; gap = (n-2)t - (l - rho); gap 0 = equality case
    W (x) K subset R for W = Z1^perp in Gr(n-2, X*), K in Gr(t, Y*)."""
    n = F['n']
    rho, l = P[0], P[1]
    return (n - 2) * t - (l - rho)


def zf_test(F, P, t, Delta):
    """derived here (report §3.3): SPEC-t equality with t = 1, R constant (Delta = 0), n >= 5 (two generic
    (n-2)-spaces W meet).  Fibre argument => X* (x) beta in R, beta constant; on H = beta^perp:
    P = R|_{X(x)H}, P_{v,x} = 0, classes g = (n-1)m - l (L in X (x) H), d <= m - 1.
    Astra §4.1 (kernel 0): g <= d.  Returns a tag if the state branch falls, else None/reason."""
    n, m = F['n'], F['m']
    rho, l = P[0], P[1]
    if Delta != 0:
        return None, 'R not constant'
    if 2 * (n - 2) <= n:
        return None, 'n <= 4: two generic W do not meet'
    if t != 1:
        return None, f't={t}'
    if spec_t(F, P, t) != 0:
        return None, 'no SPEC-t equality'
    g = (n - 1) * m - l
    d_max = m - t
    if g > d_max:
        return f'ZF(g={g} > d<={d_max})', ''
    return None, f'ZF passes (g={g} <= {d_max})'


# ---------------------------------------------------------------- part 1: selfcheck at n = 4

def selfcheck():
    sys.path.insert(0, os.path.join(here, '..', 'opus-vorsortierung-4m-m6-m7'))
    sys.path.insert(1, os.path.join(here, '..', 'opus-restlisten-4m-klein-programme'))
    sys.path.insert(2, os.path.join(here, '..', 'opus-gegenlesung-familie-4m-programme'))
    import vorsortierung as VS  # noqa: E402  (read only)
    bad, cnt = [], 0
    for m in (6, 7, 8, 9):
        F = frame(4, m, 6 * m + 2)
        _, rows = VS.RL.residue(m)
        for row in rows:
            P = row['P']
            old = sorted(x.split('(')[0] for x in VS.delta0(m, P, adapted=False))
            new = sorted(x.split('(')[0] for x in delta0_tests(F, P) if not x.startswith('FR'))
            old_az = [x for x in VS.delta0(m, P, adapted=True) if x.startswith('AZ')]
            new_az = az_test(F, P)
            cnt += 1
            if old != new or bool(old_az) != bool(new_az):
                bad.append((m, P, old, new, old_az, new_az))
            assert ups(F, P[1], P[2]) == P[1] + 6 - P[2]
    print(f'selfcheck n = 4, m = 6..9: {cnt} profiles, Delta = 0 tests (STR, WS, Q, AZ) '
          f'identical with vorsortierung.py: {not bad}')
    for b in bad:
        print('   differs:', b)
    assert klein_rank(4) == 5 and c_full(frame(4, 9, 56), 2) == 40 and cdim(frame(4, 9, 56), 17) == 44
    print('selfcheck n = 4: Klein rank 5, C40 = 40, CDIM(m=9,h=17) = 3m + h = 44: True')
    print()


# ---------------------------------------------------------------- part 2: <5,2,5>

# states (ID, group, (rho, l, h, delta), Delta, gamma list, (eta1, eta2), char, branches)
# from opus-gegenlesung-525-rest-tv.md §5; branches = list of (kappa, t_H, c-condition).
# s = 0 everywhere (D = 0).
S525 = [
    (10, 'T2', (4, 4, 14, 2), 2, [0, 1], (0, 0), 'any', [(0, None, '')]),
    (21, 'T1', (4, 5, 15, 1), 2, [0, 1, 2], (0, 0), 'char2', [(1, None, 'c=2, (INS)')]),
    (52, 'T2', (4, 7, 17, 2), 2, [0, 1, 2], (0, 0), 'any', [(1, None, '')]),
    (63, 'T1', (4, 8, 18, 1), 2, [0, 1, 2], (0, 0), 'any', [(2, None, 'c=2')]),
    (71, 'V', (5, 5, 15, 0), 2, [0, 1, 2], (0, 0), 'any', [(0, 0, 'c=0')]),
    (75, 'V', (5, 6, 17, 0), 1, [0], (0, 0), 'any', [(1, 2, 'c=0, dim R+=13')]),
    (78, 'V', (5, 7, 18, 0), 1, [0, 1], (0, 0), 'any', [(1, 3, 'c=0')]),
    (80, 'V', (5, 8, 18, 0), 0, [0], (2, 0), 'any', [(1, 3, 'c<=2, STATIC38')]),
    (80, 'V', (5, 8, 18, 0), 1, [0, 1], (1, 0), 'any', [(1, 3, 'c<=1')]),
    (80, 'V', (5, 8, 18, 0), 2, [0, 1, 2], (0, 0), 'any', [(1, 3, 'c=0')]),
    (81, 'V', (5, 8, 19, 0), 0, [0], (1, 0), 'any', [(1, 3, 'c<=2, STATIC38')]),
    (81, 'V', (5, 8, 19, 0), 1, [0, 1], (0, 0), 'any', [(1, 3, 'c<=1')]),
    (82, 'V', (5, 8, 20, 0), 0, [0], (0, 0), 'any', [(1, 3, 'c<=2, STATIC38'), (2, 5, 'c=0')]),
]


def t_spec(rho, l, kappa, tH):
    """t = codim of the common kernel of the projected stars f_i mod im f_1 (i = 2..n-1).
    q = l - rho.  q = 0: t = 0.  kappa = 1, q >= 2: common row (rank-one lemma), t = 1.
    q = 1 with a common row: t = 1 (V: t_H = 2 forces a common row, since two independent rows give
    t_H = 3; T at ID 21: common row from rest-t §3.1).  kappa = 2: only t >= 2 is known (returns 2 as
    lower bound, flagged)."""
    q = l - rho
    if q == 0:
        return 0, 'exact'
    if kappa == 1:
        return 1, 'exact (common row)'
    return max(kappa, -(-q // 3)), 'lower bound'


def classify525(ID, Delta, gap, t, exact, fell):
    """(a)/(b)/(c) for an open branch; see report §2.2."""
    if fell:
        return 'falls'
    if gap == 0 and t == 1 and exact.startswith('exact') and Delta >= 1:
        return 'b'
    return 'c'


def part525():
    F = frame(5, 5, 38)
    print('================ <5,2,5>, length 38: n = 5, m = 5, e = 3, dim K = 13, dim Q = 8')
    print(f'HH bound rho+ >= {hh_bound(F)};  Klein rank (n = 5) >= {klein_rank(5)};'
          f'  C-full kernel per D-dimension = {c_full(F, 1)}')
    tot = {'any': [0, 0], 'char2': [0, 0]}
    classes = {}
    for ID, grp, (rho, l, h, delta), Delta, gammas, eta, chars, branches in S525:
        s = 0
        P = (rho, l, h, delta, s)
        u = ups(F, l, h)
        assert u == 12 + l - h and Delta + sum(eta) == u, (ID, u)
        j = F['m'] - s - rho
        line = (f'ID {ID:2d} {grp:2s} (rho,l,h,delta,s)={P} j={j} ups={u} lambda={lam(F, l)} '
                f'Delta={Delta} gamma={gammas} eta={eta} [{chars}]')
        print(line)
        # literal tests independent of branch
        lit = []
        if Delta == 0:
            lit = delta0_tests(F, P)
            lo, hi, _ = root_interval(F, P)
            print(f'    Delta=0: STR/SV/WS give d in [{lo},{hi}]; tests failing: {lit or "none"};'
                  f' AZ: {az_test(F, P) or "no effect (l-rho=" + str(l - rho) + ")"};'
                  f' ROW n_S,n_M,excess = {row_budget(F, l)}')
        else:
            print(f'    Delta={Delta}: s = 0, so NV, ZL, VZ, S43, SUP, RP-B, FR-constant, Q, TR, '
                  f'Q20-hull, eigenvalue, Astra §2.1/§5 have no premise; HH: rho = {rho} >= '
                  f'{hh_bound(F)} (no effect)')
        bres = []
        for kappa, tH, cond in branches:
            t, exact = t_spec(rho, l, kappa, tH)
            gap = spec_t(F, P, t)
            zf, why = zf_test(F, P, t, Delta) if exact.startswith('exact') else (None, 'kappa=2')
            cls = classify525(ID, Delta, gap, t, exact, zf is not None)
            bres.append(cls)
            print(f'    branch kappa={kappa} t_H={tH} {cond}: SPEC-t t={t} ({exact}), '
                  f'gap (n-2)t-(l-rho) = {gap}; ZF: {zf or why} -> {cls}')
        # a state falls if all branches fall; else worst class of the open branches
        open_cls = [c for c in bres if c != 'falls']
        verdict = 'falls' if not open_cls else max(open_cls)
        nst = len(gammas)
        for ch in ('any', 'char2'):
            if chars == 'any' or ch == 'char2':
                tot[ch][0] += nst
                if verdict == 'falls':
                    tot[ch][1] += nst
        classes.setdefault((chars, verdict), []).extend((ID, Delta, g) for g in gammas)
        print(f'    -> states ({nst}): {verdict}'
              + ('  [82: only the kappa = 1 branch falls]' if ID == 82 else ''))
    print()
    print(f'states, char != 2: {tot["any"][0]}, falling: {tot["any"][1]}, open: {tot["any"][0]-tot["any"][1]}')
    print(f'states, char  = 2: {tot["char2"][0]}, falling: {tot["char2"][1]}, '
          f'open: {tot["char2"][0]-tot["char2"][1]}')
    for key in sorted(classes):
        L = classes[key]
        print(f'  [{key[0]}] {key[1]}: {len(L)} states: '
              + ', '.join(f'{i}/D{d}g{g}' for i, d, g in L))
    print()


# ---------------------------------------------------------------- part 3: A10

def translate_A(m, r, prof):
    """A-family frame (chatgpt-restprofile-9-11.md §0) -> pencil frame <3,2,m>.
    J = b(Y) (dim m), A = span(1,a1,a2) = q_X, H = D (return kernel), W = D_1, S = AJ = P,
    C = A K, K' = K.  Hence s = n_A, l = dim S - m = m + e - g (g = lambda), Delta = d,
    h = m - s (n = 3: one Koszul edge, stacked stars injective on U = Y/D),
    dim J^3_0 = 2m - l = dim L(syzygy), h* = (2m - l) - (3 n_A - s_A)."""
    v, g, d, eA, hstar, nA, sA = prof
    F = frame(3, m, r)
    l = m + F['e'] - g
    s = nA
    h = m - s
    Delta = d
    u = ups(F, l, h)
    hstar_pencil = (2 * m - l) - (3 * nA - sA)
    x = 5 * r - 24 * m
    checks = dict(v=(v == nA - sA), hstar=(hstar_pencil == hstar), x=(x == v + g + 2 * d + 2 * eA + hstar),
                  ups_ge_Delta=(u >= Delta), dimS=(m + l == r - 3 * m - g),
                  dimC=(r - (m + l) + Delta == 3 * m + g + d))
    return F, dict(l=l, s=s, h=h, Delta=Delta, ups=u, lam=lam(F, l)), checks


def partA():
    print('================ A family, <3,2,10>, length 49: n = 3, m = 10, e = -1, dim K = 19, dim Q = 9')
    for name, prof in (('A10', (3, 0, 0, 0, 2, 3, 0)), ('B10', (3, 0, 1, 0, 0, 4, 1))):
        F, T, ch = translate_A(10, 49, prof)
        print(f'{name} (v,g,d,e,h*,n,s)={prof} -> l={T["l"]}, s={T["s"]}, h={T["h"]}, Delta={T["Delta"]}, '
              f'upsilon={T["ups"]}, lambda={T["lam"]};  consistency {ch}')
        assert all(ch.values()), (name, ch)
    F, T, _ = translate_A(10, 49, (3, 0, 0, 0, 2, 3, 0))
    m, n, l, s, h = 10, 3, T['l'], T['s'], T['h']
    print('A10: Delta = 0, so R_z is constant (point classes, n-free).  Star rank rho: L = f1(U) + f2(U)'
          ' gives 2 rho >= l; delta = m - s - rho (f2 injective on ker f1).')
    for rho in range(-(-l // 2), m - s + 1):
        delta = m - s - rho
        P = (rho, l, h, delta, s)
        tags = delta0_tests(F, P)
        lo, hi, _ = root_interval(F, P)
        t = l - rho                       # n = 3: t = rk of the projected second star = l - rho
        print(f'    rho={rho}: P={P}, j={m-s-rho}; STR/SV/WS: d in [{lo},{hi}]; failing: {tags or "none"}'
              f'; SPEC-t: W 1-dim, t={t}, gap={spec_t(F, P, t)} (always 0 at n = 3); '
              f'AZ: {az_test(F, P) or "no effect"}')
    rho = 7
    P = (rho, l, h, 0, s)
    print(f'A10 surviving rho = 7, j = delta = 0:')
    print(f'    FR: n s = {n*s} <= m = {m}; Y_* = E(X(x)D) has dim {n*s} (A frame: dim HP1 = 9)')
    print(f'    Q (Sym^2 X (x) D): {comb(n+1,2)*s} <= m + l = {m+l} (A frame: L = dim HP2 = 18 at 2 != 0);'
          f' not full (gap {m+l-comb(n+1,2)*s}), so the C40/BEXT boundary case does not arise')
    print(f'    Lambda^2 X (x) D in syzygy: {comb(n,2)*s} <= {(n-1)*m-l}; h* = {(n-1)*m-l-comb(n,2)*s}')
    print(f'    CDIM: dim C = (n-1)m + h = {cdim(F, h)};  ker(X(x)Sym2X(x)D -> Sym3X(x)D) = {c_full(F, s)};'
          f'  external commutations needed: {cdim(F, h) - c_full(F, s)} = dim Lambda^2 X = {comb(n,2)}'
          f'  (Klein analogue at n = 3: every bivector decomposable, rank {klein_rank(3)})')
    print(f'    ROW: n_S, n_M, excess = {row_budget(F, l)}  (A frame: |Y| = 38, |Omega| = 11)')
    print(f'    AZ: l - rho = {l-rho}: no effect;  ZF: n = 3, generic W are lines and do not meet: '
          f'{zf_test(F, P, l - rho, 0)[1]}')
    print()


if __name__ == '__main__':
    selfcheck()
    part525()
    partA()
