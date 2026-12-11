#!/usr/bin/env python3
"""Extremal profile of the slope rows behind 63/13 (exact rational LP).

Call (from the repository root or anywhere):

    python3 -I -B erkundung/claudecode-extremalprofil.py

No third-party packages.  The LP rows are not copied: the script reads the
Python block of appendix A of erkundung/char2-allgemein/chatgpt-zweiv.md (the
GA model, also used by erkundung/char2-allgemein/claude/fable-zweiv-lp.py),
replaces its two import lines by exact stand-ins and calls its function
`model`.  RET-v is taken in the form of fable-zweiv-lp.py.  The LP itself is
solved by an exact simplex method over fractions.Fraction (Bland's rule), and
every primal and dual solution is checked exactly.

Normalisation m = 1.  Objective: minimise x, where x = 5r - 24m, so
r/m = (24 + x)/5.

Profile coordinates of the rank split (GA section 1.3 and 1.1):
    Delta_A = g + u + dO + q                (= 2u + ell0)
    |Omega| = rho_J + u + dO + q,  rho_J = 3m - dim S,  dim S = (9m + x)/5 - g
            = (6m - x)/5 + Delta_A
so r + |Omega| = 6m + Delta_A (rank-two terms counted twice).  |Omega| is the
number of rank-two terms ("ell" in the Konik frame); it is NOT the GA variable
`ell` = g + d + q - u.
"""
import hashlib
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ZV_PATH = os.path.join(HERE, 'char2-allgemein', 'chatgpt-zweiv.md')

# ---------------------------------------------------------------------------
# 1. Load the GA model from the source
# ---------------------------------------------------------------------------


def source_block():
    text = open(ZV_PATH, encoding='utf-8').read()
    start = text.index('## Anhang A.')
    a = text.index('```python', start) + len('```python')
    b = text.index('```', a)
    return text[a:b]


BLOCK = source_block()
_lines = BLOCK.split('\n')
assert _lines[1].startswith('from sympy import') and _lines[2].startswith('from scipy'), _lines[:3]
_exact = '\n'.join(_lines[3:])  # drop the two imports, keep everything else verbatim
NS = {'__name__': 'zv_model', 'Q': F, 'Matrix': None, 'ilcm': None, 'linprog': None}
exec(compile(_exact, 'chatgpt-zweiv.md:Anhang-A', 'exec'), NS)
V = NS['V']
NV = len(V)
IDX = {k: i for i, k in enumerate(V)}


def vec(**kw):
    assert set(kw) <= set(V), kw
    return [F(kw.get(k, 0)) for k in V]


# RET-v exactly as in fable-zweiv-lp.py (and opus-kette-63-13.md appendix A):
# dT <= N + 4v + qY + 4R - 2EE + 2nu,  N = n - B
RETV = dict(dT=1, n=-1, B=1, v=-4, qY=-1, R=-4, EE=2, nu=-2)

# Rows of the short certificate Z63 (opus-kette-63-13.md, section 4)
CERT_EQS = ['DIM1', 'DIM2', 'n=s+v', 'ell0', 'ell']
CERT_LES = ['EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'dO-d', 'q-g-d',
            'us+nu-d-q', 'DS-u-d-q', 'R-aS', 'N0', 'qY-ell0', 'L-n-5v', 'eO-EE', 'LPQ', 'RET-v']


class System:
    """eqs: list of (name, coeff list, rhs);  les: list of (name, coeff list, rhs) meaning a.z <= rhs."""

    def __init__(self, label, eqs, les):
        self.label, self.eqs, self.les = label, list(eqs), list(les)

    def plus(self, label, eqs=(), les=()):
        return System(label, self.eqs + list(eqs), self.les + list(les))


def ga_system(char, with_retv=True, restrict=None):
    E, A = NS['model'](char)
    eqs = [(n, list(r), F(b)) for n, r, b in E]
    les = [(n, list(r), F(b)) for n, r, b in A]
    if with_retv:
        les.append(('RET-v', vec(**RETV), F(0)))
    if restrict is not None:
        e_names, l_names = restrict
        eqs = [e for e in eqs if e[0] in e_names]
        les = [a for a in les if a[0] in l_names]
        assert {e[0] for e in eqs} == set(e_names) and {a[0] for a in les} == set(l_names)
    return eqs, les


# ---------------------------------------------------------------------------
# 2. Exact simplex (two phases, Bland's rule)
# ---------------------------------------------------------------------------


class Infeasible(Exception):
    pass


class Unbounded(Exception):
    pass


def simplex_min(c, eqs, les, nvar):
    """Minimise c.z subject to eqs (a.z = b), les (a.z <= b), z >= 0.

    Returns (value, z, lam, y) with  c = sum lam_i a_i(eq) - sum y_j a_j(le) + w,
    w >= 0, y >= 0, value = sum lam_i b_i - sum y_j b_j  (checked exactly)."""
    rows = [(list(a), F(b), None) for _, a, b in eqs] + [(list(a), F(b), j) for j, (_, a, b) in enumerate(les)]
    m = len(rows)
    nle = len(les)
    ncol = nvar + nle + m  # z | slacks | artificials
    T = []
    sign = []
    for i, (a, b, sl) in enumerate(rows):
        r = a + [F(0)] * (nle + m) + [b]
        if sl is not None:
            r[nvar + sl] = F(1)
        s = 1
        if b < 0:
            r = [-t for t in r]
            s = -1
        r[nvar + nle + i] = F(1)
        T.append(r)
        sign.append(s)
    basis = [nvar + nle + i for i in range(m)]
    art0 = nvar + nle

    def pivot(pr, pc):
        prow = T[pr]
        p = prow[pc]
        if p != 1:
            prow = [t / p for t in prow]
            T[pr] = prow
        nz = [k for k, t in enumerate(prow) if t != 0]
        for r in range(m):
            if r != pr:
                f = T[r][pc]
                if f != 0:
                    tr = T[r]
                    for k in nz:
                        tr[k] -= f * prow[k]
        basis[pr] = pc

    def run(cost, allowed):
        # reduced costs computed on the fly: d_j = cost_j - cB . T[:,j]
        while True:
            cB = [cost[b] for b in basis]
            inb = set(basis)
            enter = None
            for j in allowed:
                if j in inb:
                    continue
                d = cost[j] - sum(cB[r] * T[r][j] for r in range(m) if T[r][j] != 0 and cB[r] != 0)
                if d < 0:
                    enter = j
                    break
            if enter is None:
                return
            best = None
            for r in range(m):
                a = T[r][enter]
                if a > 0:
                    ratio = T[r][-1] / a
                    key = (ratio, basis[r])
                    if best is None or key < best[0]:
                        best = (key, r)
            if best is None:
                raise Unbounded()
            pivot(best[1], enter)

    # phase I
    cost1 = [F(0)] * (nvar + nle) + [F(1)] * m
    run(cost1, range(nvar + nle))
    if sum(T[r][-1] for r in range(m) if basis[r] >= art0) != 0:
        raise Infeasible()
    for r in range(m):
        if basis[r] >= art0:
            for j in range(nvar + nle):
                if T[r][j] != 0:
                    pivot(r, j)
                    break
    # phase II
    cost2 = list(c) + [F(0)] * (nle + m)
    run(cost2, range(nvar + nle))
    z = [F(0)] * (nvar + nle)
    for r, b in enumerate(basis):
        if b < nvar + nle:
            z[b] = T[r][-1]
    zz = z[:nvar]
    # duals: pi = cB B^{-1}, B^{-1} = artificial columns
    cB = [cost2[b] for b in basis]
    pi = [sum(cB[r] * T[r][art0 + i] for r in range(m)) * sign[i] for i in range(m)]
    lam = pi[:len(eqs)]
    y = [-p for p in pi[len(eqs):]]
    # exact checks
    for _, a, b in eqs:
        assert sum(x * t for x, t in zip(a, zz)) == b
    for _, a, b in les:
        assert sum(x * t for x, t in zip(a, zz)) <= b
    assert all(t >= 0 for t in zz) and all(t >= 0 for t in y)
    w = list(c)
    for l, (_, a, _) in zip(lam, eqs):
        for k in range(nvar):
            w[k] -= l * a[k]
    for yy, (_, a, _) in zip(y, les):
        for k in range(nvar):
            w[k] += yy * a[k]
    assert all(t >= 0 for t in w), 'dual infeasible'
    val = sum(x * t for x, t in zip(c, zz))
    dval = sum(l * b for l, (_, _, b) in zip(lam, eqs)) - sum(yy * b for yy, (_, _, b) in zip(y, les))
    assert val == dval, (val, dval)
    return val, zz, lam, y, w


def solve(system, c):
    return simplex_min(c, system.eqs, system.les, NV)


# ---------------------------------------------------------------------------
# 3. Linear algebra helpers
# ---------------------------------------------------------------------------


def rref(rows, ncols):
    M = [list(r) for r in rows]
    piv = []
    r = 0
    for col in range(ncols):
        p = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][col]
        M[r] = [t / pv for t in M[r]]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(col)
        r += 1
    return M[:r], piv


def kernel(rows, ncols):
    R, piv = rref(rows, ncols)
    free = [j for j in range(ncols) if j not in piv]
    basis = []
    for f in free:
        v = [F(0)] * ncols
        v[f] = F(1)
        for i, p in enumerate(piv):
            v[p] = -R[i][f]
        basis.append(v)
    return basis


def rank(rows, ncols):
    return len(rref(rows, ncols)[1]) if rows else 0


# ---------------------------------------------------------------------------
# 4. Derived coordinates
# ---------------------------------------------------------------------------

DERIVED = {
    'r': (vec(x=F(1, 5)), F(24, 5)),
    'DeltaA': (vec(g=1, u=1, dO=1, q=1), F(0)),
    'Omega': (vec(x=F(-1, 5), g=1, u=1, dO=1, q=1), F(6, 5)),
    'r-Omega': (vec(x=F(2, 5), g=-1, u=-1, dO=-1, q=-1), F(18, 5)),
    'dY': (vec(d=1, dO=-1), F(0)),
    'N': (vec(n=1, B=-1), F(0)),
}


def dval(name, z):
    a, b = DERIVED[name]
    return sum(x * t for x, t in zip(a, z)) + b


def fmt(q):
    return str(q)


# ---------------------------------------------------------------------------
# 5. Optimal face
# ---------------------------------------------------------------------------


def optimal_face(system, c, val):
    """Implicit equalities of the optimal face and its dimension."""
    face = system.plus(system.label + '+opt', eqs=[('OPT', list(c), val)])
    cand = [('le', name, a, b) for name, a, b in system.les] + \
           [('nonneg', V[k], [F(-1) if i == k else F(0) for i in range(NV)], F(0)) for k in range(NV)]
    undecided = list(range(len(cand)))
    slack_ok = set()
    while undecided:
        # variables: z (NV) and t_k for k in undecided;  a_k z + t_k <= b_k, t_k <= 1
        K = len(undecided)
        nv = NV + K
        eqs = [(n, a + [F(0)] * K, b) for n, a, b in face.eqs]
        les = [(n, a + [F(0)] * K, b) for n, a, b in face.les]
        for j, k in enumerate(undecided):
            _, n, a, b = cand[k]
            t = [F(0)] * K
            t[j] = F(1)
            les.append(('slack:' + n, list(a) + t, b))
            t1 = [F(0)] * K
            t1[j] = F(1)
            les.append(('cap:' + n, [F(0)] * NV + t1, F(1)))
        cc = [F(0)] * NV + [F(-1)] * K
        v, z, *_ = simplex_min(cc, eqs, les, nv)
        if v == 0:
            break
        newly = [k for j, k in enumerate(undecided) if z[NV + j] > 0]
        slack_ok.update(newly)
        undecided = [k for k in undecided if k not in newly]
    implicit = [cand[k] for k in undecided]
    eq_rows = [a for _, a, _ in face.eqs] + [a for _, _, a, _ in implicit]
    dim = NV - rank(eq_rows, NV)
    return implicit, eq_rows, dim


def projected_dim(eq_rows, coords):
    K = kernel(eq_rows, NV)
    rows = []
    for name in coords:
        if name in IDX:
            a = vec(**{name: 1})
        else:
            a = DERIVED[name][0]
        rows.append([sum(x * t for x, t in zip(a, kv)) for kv in K])
    return rank(rows, len(K)) if K else 0


def coord_range(system, c, val, name):
    face = system.plus('face', eqs=[('OPT', list(c), val)])
    if name in IDX:
        a, b0 = vec(**{name: 1}), F(0)
    else:
        a, b0 = DERIVED[name]
    lo = solve(face, a)[0] + b0
    try:
        hi = -solve(face, [-t for t in a])[0] + b0
    except Unbounded:
        hi = None
    return lo, hi


# ---------------------------------------------------------------------------
# 6. Reports
# ---------------------------------------------------------------------------

PROFILE = ['r', 'Omega', 'DeltaA', 'r-Omega', 'x', 'g', 'u', 'dO', 'dY', 'q', 'd', 'ell', 'ell0', 'e', 'h',
           'v', 'n', 's', 't', 'B', 'N', 'R', 'EE', 'eps', 'sig', 'nu', 'dT', 'kap', 'us', 'DS', 'aS',
           'L', 'qY', 'eO', 'eta', 'tl', 'p', 'aU']


def getc(name, z):
    return z[IDX[name]] if name in IDX else dval(name, z)


def print_primal(z):
    print('primal (m=1):', ', '.join('%s=%s' % (k, fmt(getc(k, z))) for k in PROFILE))


def print_dual(system, lam, y, w):
    from math import lcm
    allq = [t for t in list(lam) + list(y) + list(w) if t != 0]
    D = 1
    for t in allq:
        D = lcm(D, t.denominator)
    print('dual denominator', D)
    print('  eq  ', {n: int(l * D) for l, (n, _, _) in zip(lam, system.eqs) if l})
    print('  le  ', {n: int(t * D) for t, (n, _, _) in zip(y, system.les) if t})
    print('  rest', {V[k]: int(t * D) for k, t in enumerate(w) if t})


def tight(system, z):
    return [n for n, a, b in system.les if sum(x * t for x, t in zip(a, z)) == b]


def analyse(system, full=True, ranges=True, sens=True):
    t0 = time.time()
    c = vec(x=1)
    val, z, lam, y, w = solve(system, c)
    print('=== %s' % system.label)
    print('rows: %d equations, %d inequalities' % (len(system.eqs), len(system.les)))
    print('optimum x/m = %s, r/m = %s = %.6f' % (val, (24 + val) / 5, float((24 + val) / 5)))
    print_primal(z)
    print('tight:', tight(system, z))
    print_dual(system, lam, y, w)
    res = dict(val=val, z=z, lam=lam, y=y)
    if not full:
        print('(%.1fs)' % (time.time() - t0))
        return res
    implicit, eq_rows, dim = optimal_face(system, c, val)
    print('implicit equalities of the optimal face:', [n for kind, n, _, _ in implicit if kind == 'le'])
    print('coordinates fixed to 0 on the optimal face:', [n for kind, n, _, _ in implicit if kind == 'nonneg'])
    print('dimension of the optimal face (all %d LP variables): %d' % (NV, dim))
    for label, coords in (('(r, |Omega|, DeltaA)', ['r', 'Omega', 'DeltaA']),
                          ('(g, u, dO, q, d, e, h, v)', ['g', 'u', 'dO', 'q', 'd', 'e', 'h', 'v']),
                          ('(g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT)',
                           ['g', 'u', 'dO', 'q', 'd', 'e', 'h', 'v', 'n', 's', 'B', 'R', 'nu', 'dT'])):
        print('  dimension of its projection to %s: %d' % (label, projected_dim(eq_rows, coords)))
    res['dim'] = dim
    if ranges:
        print('ranges on the optimal face (min .. max):')
        out = []
        for k in PROFILE:
            lo, hi = coord_range(system, c, val, k)
            out.append('%s=%s..%s' % (k, fmt(lo), 'inf' if hi is None else fmt(hi)))
        print('  ' + ', '.join(out))
    if sens:
        print('sensitivity: tighten one row  a.z <= b  to  a.z <= b - eps (m=1); dr/deps = (dx/deps)/5')
        print('  %-14s %-10s %-12s %-12s %-12s' % ('row', 'dual y', 'dx/deps', 'dr/deps', 'check eps'))
        rows = []
        for i, (n, a, b) in enumerate(system.les):
            if sum(p * q for p, q in zip(a, z)) != b:
                continue
            ders = []
            for eps in (F(1, 10 ** 4), F(1, 10 ** 5)):
                les = list(system.les)
                les[i] = (n, a, b - eps)
                try:
                    v2 = simplex_min(c, system.eqs, les, NV)[0]
                    ders.append((v2 - val) / eps)
                except Infeasible:
                    ders.append(None)
            ok = ders[0] == ders[1]
            rows.append((n, y[i], ders[1], ok))
        rows.sort(key=lambda r: (-(r[2] if r[2] is not None else F(10 ** 9)), r[0]))
        for n, yy, d, ok in rows:
            print('  %-14s %-10s %-12s %-12s %-12s' % (n, fmt(yy), 'infeas' if d is None else fmt(d),
                                                       '-' if d is None else fmt(d / 5), 'stable' if ok else 'UNSTABLE'))
    print('(%.1fs)' % (time.time() - t0))
    return res


def envelope(system, xcap=F(1)):
    """Lower envelope x_min(DeltaA) on DeltaA in [min, max with x <= xcap]; returns breakpoints."""
    D = DERIVED['DeltaA'][0]
    c = vec(x=1)
    capped = system.plus(system.label + '+cap', les=[('x<=cap', vec(x=1), xcap)])

    def at(delta):
        s = capped.plus('fix', eqs=[('DeltaA=', D, delta)])
        return solve(s, c)[0]

    dmin = solve(capped, D)[0]
    dmax = -solve(capped, [-t for t in D])[0]
    pts = {dmin: at(dmin), dmax: at(dmax)}

    def refine(a, b):
        fa, fb = pts[a], pts[b]
        if a == b:
            return
        slope = (fb - fa) / (b - a)
        s = capped.plus('strip', les=[('Dlo', [-t for t in D], -a), ('Dhi', D, b)])
        cc = [ci - slope * di for ci, di in zip(c, D)]
        v, z, *_ = solve(s, cc)
        if v < fa - slope * a:
            dc = sum(p * q for p, q in zip(D, z))
            pts[dc] = at(dc)
            refine(a, dc)
            refine(dc, b)

    refine(dmin, dmax)
    return sorted(pts.items())


def print_envelope(system):
    print('--- lower envelope of r over DeltaA (x <= m, i.e. r <= 5m) for %s' % system.label)
    pts = envelope(system)
    print('  %-10s %-10s %-10s %-10s %-10s' % ('DeltaA', 'x_min', 'r_min', 'Omega_max', '(Omega_max-1)/DeltaA'))
    for d, xv in pts:
        r = (24 + xv) / 5
        om = 6 + d - r
        print('  %-10s %-10s %-10s %-10s %-10s' % (d, xv, r, om, '-' if d == 0 else (om - 1) / d))
    for (d1, x1), (d2, x2) in zip(pts, pts[1:]):
        sl = (x2 - x1) / (d2 - d1)
        print('  on [%s, %s]: r_min = %s + (%s)*DeltaA' % (d1, d2, (24 + x1 - sl * d1) / 5, sl / 5))
    # check of the reading  r >= 5 - DeltaA/6  (cap |Omega| <= m + 7/6 DeltaA)
    worst = min((24 + xv) / 5 - (5 - d / 6) for d, xv in pts)
    print('  min over breakpoints of r_min - (5 - DeltaA/6) =', worst)
    return pts


# ---------------------------------------------------------------------------
# 7. Hypothetical rows (from AG = antigravity-rangschranke.md, PR #555, as translated in GA)
# ---------------------------------------------------------------------------
# Constant terms use m = 1.  dY = d - dO.
HYP = {
    # GA 1.5, AG 2.1 (A1), odd:  3m + 2v + 19dY + 19e + 6h + 2nu <= 10x + 5dO
    'A1': ('le', vec(v=2, d=19, dO=-24, e=19, h=6, nu=2, x=-10), F(-3)),
    # GA 1.6, AG 2.1, odd, stratum dO = 1, affine term +6 dropped (homogeneous limit):
    #   3m + 17dY + 17e + 4h + 2nu <= 9x
    'S17': ('le', vec(d=17, dO=-17, e=17, h=4, nu=2, x=-9), F(-3)),
    # GA 1.6, AG 2.1, stratum dO = 1:  t_lambda <= v + h*
    'Stl': ('le', vec(tl=1, v=-1, h=-1), F(0)),
    # stratum dO = 1 resp. dO = o(m), normalised: dO = 0
    'dO=0': ('eq', vec(dO=1), F(0)),
    # GA 1.5/1.6, AG A4: dO = 0  =>  t_all = 0, and t_lambda <= t_all
    'A4': ('eq', vec(tl=1), F(0)),
}


def with_hyp(system, names):
    eqs, les = [], []
    for n in names:
        kind, a, b = HYP[n]
        (eqs if kind == 'eq' else les).append(('H:' + n, a, b))
    return system.plus(system.label + ' + ' + ' + '.join(names), eqs=eqs, les=les)


HYP_RUNS = [
    ['A1'], ['S17'], ['Stl'], ['dO=0'], ['A4'],
    ['dO=0', 'A1'],
    ['dO=0', 'S17', 'Stl'],
    ['dO=0', 'A4', 'A1'],
    ['dO=0', 'A4', 'A1', 'S17', 'Stl'],
    ['A1', 'S17', 'Stl'],
]


def main():
    print('python', sys.version.split()[0])
    print('source block sha256', hashlib.sha256(BLOCK.encode('utf-8')).hexdigest())
    print('variables', ' '.join(V))
    E, A = ga_system('all')
    full = System('FULL = GA all + RET-v', E, A)
    E, A = ga_system('all', restrict=(CERT_EQS, CERT_LES))
    cert = System('CERT = certificate rows of Z63 + RET-v', E, A)
    E, A = ga_system('all', with_retv=False)
    ga = System('GA all (control, no RET-v)', E, A)
    E, A = ga_system('odd', with_retv=False)
    odd = System('GA odd (control)', E, A)

    print('\n##### 0. Controls')
    analyse(ga, full=False)
    analyse(odd, full=False)

    print('\n##### 1. Main system')
    analyse(full)
    print_envelope(full)

    print('\n##### 2. Certificate system')
    analyse(cert)
    print_envelope(cert)

    print('\n##### 3. Hypothetical rows (AG via GA), on FULL and on GA odd')
    for base in (full, odd):
        for names in HYP_RUNS:
            s = with_hyp(base, names)
            try:
                analyse(s, full=True, ranges=False, sens=False)
            except Infeasible:
                print('=== %s: infeasible' % s.label)

    print('\n##### 4. Test of the reading |Omega| <= m + c*DeltaA (hypothesis, not a source row)')
    om, om0 = DERIVED['Omega']
    D = DERIVED['DeltaA'][0]
    for base in (full, cert):
        for cc in (F(1), F(7, 6), F(6, 5), F(5, 4), F(13, 10), F(4, 3), F(3, 2)):
            # (6 - x)/5 + DeltaA <= 1 + c*DeltaA
            a = [p - cc * q for p, q in zip(om, D)]
            s = base.plus(base.label + ' + cap c=%s' % cc, les=[('cap', a, 1 - om0)])
            val, z, *_ = solve(s, vec(x=1))
            print('%-50s r/m = %-12s DeltaA = %-8s |Omega| = %s' % (s.label, (24 + val) / 5,
                                                                    dval('DeltaA', z), dval('Omega', z)))


if __name__ == '__main__':
    main()
