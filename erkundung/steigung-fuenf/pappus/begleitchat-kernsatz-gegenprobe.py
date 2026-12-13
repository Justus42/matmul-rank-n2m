"""Begleitchat counter-check of claude/fable-kernsatz.md (Satz F, Satz B, Satz A).
Builds the net kernel of section 5.1 for given atoms and pairing over GF(p) (p prime) or GF(4),
computes e, l, D, rk R, rk Psi, x, then constructs the algorithm via Satz A and checks it on all
pairs of matrix units. Optionally writes a JSON certificate in the repo format (prime fields only).
Usage: python3 -I kernsatz_gegenprobe.py KERN FIELD [b t] [out.json]
KERN in {SS, F27, F40, F108}; FIELD = prime p or 'gf4'. Standard library only."""
import sys, json, itertools

# ---------- fields ----------
class PF:
    def __init__(s, p): s.p = p; s.name = 'GF(%d)' % p
    def add(s, a, b): return (a + b) % s.p
    def sub(s, a, b): return (a - b) % s.p
    def mul(s, a, b): return (a * b) % s.p
    def neg(s, a): return (-a) % s.p
    def inv(s, a): assert a % s.p; return pow(a, s.p - 2, s.p)
    def el(s, n): return n % s.p
class GF4:  # elements 0,1,2=w,3=w+1 ; w^2 = w+1
    name = 'GF(4)'
    def add(s, a, b): return a ^ b
    sub = add
    def neg(s, a): return a
    def mul(s, a, b):
        r = 0
        for i in range(2):
            if (b >> i) & 1: r ^= a << i
        if r & 4: r ^= 0b111
        return r
    def inv(s, a):
        assert a
        return next(x for x in range(1, 4) if s.mul(a, x) == 1)
    def el(s, n): return n & 1

def rank_and_null(F, M, ncols):
    """row-reduce copy of M; return rank and basis of right null space {z: M z = 0}"""
    A = [r[:] for r in M]; piv = []; r = 0
    for c in range(ncols):
        pr = next((i for i in range(r, len(A)) if A[i][c]), None)
        if pr is None: continue
        A[r], A[pr] = A[pr], A[r]
        iv = F.inv(A[r][c]); A[r] = [F.mul(iv, x) for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c]:
                f = A[i][c]; A[i] = [F.sub(x, F.mul(f, y)) for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
        if r == len(A): break
    free = [c for c in range(ncols) if c not in piv]
    null = []
    for fc in free:
        z = [0] * ncols; z[fc] = 1
        for i, pc in enumerate(piv): z[pc] = F.neg(A[i][fc])
        null.append(z)
    return r, null

def rank(F, M, ncols): return rank_and_null(F, M, ncols)[0] if M else 0

# ---------- net and realization (fable-kernsatz §5.1, §5.3) ----------
PTS = [X + str(i) for X in 'ABC' for i in (1, 2, 3)]
def line_pts(i, k):
    j = (k - i + 1 - 1) % 3 + 1
    return ('A%d' % i, 'B%d' % j, 'C%d' % k)
LINES = {'%d%d' % (i, k): line_pts(i, k) for i in (1, 2, 3) for k in (1, 2, 3)}

def realization(F, b, t):
    e = F.el
    P = {'A1': (1, 0, 0), 'A2': (0, 0, 1), 'A3': (b, F.add(b, F.mul(t, F.sub(b, 1))), t),
         'B1': (0, 1, 0), 'B2': (b, 1, F.neg(1)), 'B3': (1, 1, t),
         'C1': (1, 1, 0), 'C2': (0, 1, F.neg(1)), 'C3': (b, 1, t)}
    N = {'11': (0, 0, 1), '12': (0, 1, 1), '13': (0, t, F.neg(1)), '21': (1, F.neg(1), 0), '22': (1, 0, 0),
         '23': (1, F.neg(b), 0), '31': (1, F.neg(1), F.sub(b, 1)), '32': (F.sub(F.neg(1), t), 1, 1), '33': (t, 0, F.neg(b))}
    P = {k: tuple(e(x) if isinstance(x, int) and x in (0, 1) else x for x in v) for k, v in P.items()}
    dot = lambda u, v: F.add(F.add(F.mul(u[0], v[0]), F.mul(u[1], v[1])), F.mul(u[2], v[2]))
    for k, pts in LINES.items():
        for x in PTS:
            assert (dot(N[k], P[x]) == 0) == (x in pts), ('not faithful', k, x)
    return P, N

def cross(F, u, v):
    return (F.sub(F.mul(u[1], v[2]), F.mul(u[2], v[1])), F.sub(F.mul(u[2], v[0]), F.mul(u[0], v[2])),
            F.sub(F.mul(u[0], v[1]), F.mul(u[1], v[0])))

# ---------- atoms ----------
def triangle(Z):  # Z = (a,b,c)
    pure = [k for k, pts in LINES.items() if not set(pts) & set(Z)]
    red = {}
    for X, p in zip('ABC', Z):
        cand = [k for k, pts in LINES.items() if p in pts and not (set(pts) - {p}) & set(Z)]
        assert len(cand) == 1; red[X] = (cand[0], p)
    return {'pure': pure, 'red': red}
def pointatom(x, s):
    assert x in LINES[s]
    pure = [k for k, pts in LINES.items() if x not in pts]
    return {'pure': pure, 'red': {x[0]: (s, x)}}

def kern_def(name):
    if name == 'SS':
        A = {'x': pointatom('A1', '12'), 'y': pointatom('A2', '21')}
        pairs = [('A', 'x', 'y')]
    elif name == 'F27':
        A = {'e0': triangle(('A2', 'B1', 'C3')), 'eA': pointatom('A1', '12'), 'eB': pointatom('B3', '32'), 'eC': pointatom('C1', '31')}
        pairs = [('A', 'e0', 'eA'), ('B', 'e0', 'eB'), ('C', 'e0', 'eC')]
    elif name == 'F40':
        A = {'e0': triangle(('A2', 'B1', 'C3')), 'e1': triangle(('A1', 'B1', 'C3')), 'e2': pointatom('B3', '32'),
             'e3': pointatom('B2', '31'), 'e4': pointatom('C1', '31'), 'e5': pointatom('C2', '32')}
        pairs = [('A', 'e0', 'e1'), ('B', 'e0', 'e2'), ('C', 'e0', 'e4'), ('B', 'e1', 'e3'), ('C', 'e1', 'e5')]
    elif name == 'F108':
        tris = [Z for Z in itertools.product(['A1', 'A2', 'A3'], ['B1', 'B2', 'B3'], ['C1', 'C2', 'C3'])
                if tuple(Z) not in LINES.values()]
        assert len(tris) == 18
        A = {'T' + ''.join(Z): triangle(Z) for Z in tris}
        pairs = []
        for X, ix in zip('ABC', range(3)):
            seen = set()
            for Z in tris:
                if Z in seen: continue
                others = [W for W in tris if W != Z and all(W[q] == Z[q] for q in range(3) if q != ix)]
                assert len(others) == 1; W = others[0]; seen |= {Z, W}
                pairs.append((X, 'T' + ''.join(Z), 'T' + ''.join(W)))
    return A, pairs

def build(name, F, b, t):
    P, N = realization(F, b, t)
    atoms, pairs = kern_def(name)
    names = sorted(atoms); n = len(names); idx = {v: i for i, v in enumerate(names)}
    unit = lambda *vs: [1 if i in [idx[v] for v in vs] else 0 for i in range(n)]
    terms = []  # (corners dict X->(vec, mark), weight)
    for v in names:
        for k in atoms[v]['pure']:
            terms.append(({X: (P[p], p) for X, p in zip('ABC', LINES[k])}, unit(v), k))
    used = set()
    for pi, (X, v, w) in enumerate(pairs):
        s, _ = atoms[v]['red'][X]; s2, _ = atoms[w]['red'][X]
        # pairing conditions (fable-kernsatz §5.1)
        assert not set(LINES[s]) & set(LINES[s2]), ('not disjoint', pi)
        assert s in atoms[w]['pure'] and s2 in atoms[v]['pure'], ('partner not pure', pi)
        used |= {(v, X), (w, X)}
        z = cross(F, N[s], N[s2]); mk = 'pair%d' % pi
        for line in (s, s2):
            c = {Y: (P[p], p) for Y, p in zip('ABC', LINES[line])}
            c[X] = (z, mk)
            terms.append((c, unit(v, w), line))
    assert used == {(v, X) for v in names for X in atoms[v]['red']}, 'pairing incomplete'
    # frames: g ~ A, h ~ B, g+h ~ C
    T = []
    for c, a, line in terms:
        pA, pB, pC = c['A'][0], c['B'][0], c['C'][0]
        # solve l1*pA + l2*pB = pC
        sol = None
        for l1 in range(1) : pass
        M = [[pA[r], pB[r], pC[r]] for r in range(3)]
        rk, null = rank_and_null(F, M, 3)
        assert rk == 2
        z = null[0]  # z0 pA + z1 pB + z2 pC = 0
        assert z[2] and z[0] and z[1]
        iv = F.inv(F.neg(z[2]))
        l1, l2 = F.mul(z[0], iv), F.mul(z[1], iv)
        g = tuple(F.mul(l1, x) for x in pA); h = tuple(F.mul(l2, x) for x in pB)
        T.append({'g': g, 'h': h, 'a': a, 'marks': {X: c[X][1] for X in 'ABC'}, 'line': line})
    return T, n

def analyse(T, n, F):
    l = len(T)
    stars = {}
    for ti, tm in enumerate(T):
        for k, X in enumerate('ABC'):
            stars.setdefault((k, tm['marks'][X]), []).append(ti)
    D = sum(rank(F, [T[t]['a'] for t in c], n) for c in stars.values())
    e = rank(F, [tm['a'] for tm in T], n)
    R = []
    for (k, _), c in stars.items():
        for i in range(n):
            row = [0] * (2 * l)
            for t in c:
                a = T[t]['a'][i]
                if not a: continue
                if k == 0: row[2 * t + 1] = a
                elif k == 1: row[2 * t] = F.neg(a)
                else: row[2 * t] = a; row[2 * t + 1] = F.neg(a)
            R.append(row)
    eta = [cross(F, tm['g'], tm['h']) for tm in T]
    Psi = [[F.mul(row[col], eta[col // 2][j]) for col in range(2 * l)] for row in R for j in range(3)]
    rR, null = rank_and_null(F, R, 2 * l)
    rPsi = rank(F, Psi, 2 * l)
    x = 3 * rR - D - rPsi
    return dict(l=l, e=e, D=D, rkR=rR, rkPsi=rPsi, x=x, m=2 * l - rR), null

def satzA(T, F, null):
    l = len(T); m = len(null)
    rho = [[null[r][2 * t] for r in range(m)] for t in range(l)]
    s_ = [[null[r][2 * t + 1] for r in range(m)] for t in range(l)]
    outer = lambda a, b: [F.mul(x, y) for x in a for y in b]  # vec of 3xm
    gph = lambda t: tuple(F.add(x, y) for x, y in zip(T[t]['g'], T[t]['h']))
    rms = lambda t: [F.sub(x, y) for x, y in zip(rho[t], s_[t])]
    Wk = [[(T[t]['g'], s_[t]) for t in range(l)], [(T[t]['h'], rho[t]) for t in range(l)], [(gph(t), rms(t)) for t in range(l)]]
    basis = [outer(T[t]['g'], rho[t]) for t in range(l)]
    Xj = []  # (a, b, color, vec)
    for k in range(3):
        for (a, bb) in Wk[k]:
            v = outer(a, bb)
            if rank(F, basis + [v], 3 * m) > len(basis):
                basis.append(v); Xj.append((a, bb, k))
    nP = len(basis) - l
    for r in range(3):
        for cidx in range(m):
            a = [1 if q == r else 0 for q in range(3)]; bb = [1 if q == cidx else 0 for q in range(m)]
            v = outer(a, bb)
            if rank(F, basis + [v], 3 * m) > len(basis):
                basis.append(v); Xj.append((a, bb, 2))
    assert len(basis) == 3 * m, 'not a basis'
    # coefficients c^k_{tj}: express W^k_t in X_j of colour k among the first nP
    def solve(vecs, target):
        M = [[vecs[j][r] for j in range(len(vecs))] + [target[r]] for r in range(len(target))]
        rk, nl = rank_and_null(F, M, len(vecs) + 1)
        sol = next(z for z in nl if z[-1] == 1)
        return [F.neg(x) for x in sol[:-1]]
    coeff = {}  # (t, j) -> c
    for k in range(3):
        js = [j for j in range(nP) if Xj[j][2] == k]
        for t in range(l):
            a, bb = Wk[k][t]
            c = solve([basis[l + j] for j in js], outer(a, bb))
            for j, cv in zip(js, c):
                if cv: coeff[(t, j)] = cv
    # dual basis: rows of inverse-transpose
    N3 = 3 * m
    M = [basis[i][:] + [1 if q == i else 0 for q in range(N3)] for i in range(N3)]
    # invert basis matrix B (rows = basis vecs): find Bstar with B * Bstar^T = I
    A = [row[:] for row in M]
    for c in range(N3):
        pr = next(i for i in range(c, N3) if A[i][c])
        A[c], A[pr] = A[pr], A[c]
        iv = F.inv(A[c][c]); A[c] = [F.mul(iv, x) for x in A[c]]
        for i in range(N3):
            if i != c and A[i][c]:
                f = A[i][c]; A[i] = [F.sub(x, F.mul(f, y)) for x, y in zip(A[i], A[c])]
    Binv = [row[N3:] for row in A]  # B^{-1}
    dual = [[Binv[r][i] for r in range(N3)] for i in range(N3)]  # columns of B^{-1}
    UV = {0: (((1, 0), (1, 1)), ((F.neg(1), 1), (0, 1))), 1: (((1, F.neg(1)), (1, 0)), ((0, 1), (1, 1))), 2: (((1, 0), (1, 0)), ((0, 1), (0, 1)))}
    eps = [1, F.neg(1), 1]
    prods = []
    mat = lambda vec: [vec[r * m:(r + 1) * m] for r in range(3)]
    for t in range(l):
        U = [[T[t]['g'][r], T[t]['h'][r]] for r in range(3)]
        V = [rho[t], s_[t]]
        prods.append((U, V, mat(dual[t])))
    for j, (a, bb, k) in enumerate(Xj):
        (u1, v1), (u2, v2) = UV[k]
        for (u, v, isTau) in ((u1, v1, False), (u2, v2, True)):
            U = [[F.mul(a[r], u[0]), F.mul(a[r], u[1])] for r in range(3)]
            V = [[F.mul(v[0], x) for x in bb], [F.mul(v[1], x) for x in bb]]
            w = dual[l + j][:]
            if isTau:
                for t in range(l):
                    cv = coeff.get((t, j))
                    if cv:
                        f = F.mul(eps[k], cv)
                        w = [F.add(x, F.mul(f, y)) for x, y in zip(w, dual[t])]
            prods.append((U, V, mat(w)))
    return prods, m

def check(F, prods, m):
    bad = 0
    for i, c in itertools.product(range(3), range(2)):
        for d, j in itertools.product(range(2), range(m)):
            Z = [[0] * m for _ in range(3)]
            for U, V, W in prods:
                f = F.mul(U[i][c], V[d][j])
                if f:
                    for x in range(3):
                        for y in range(m): Z[x][y] = F.add(Z[x][y], F.mul(f, W[x][y]))
            want = [[1 if (x == i and y == j and c == d) else 0 for y in range(m)] for x in range(3)]
            bad += Z != want
    return bad

if __name__ == '__main__':
    name, fld = sys.argv[1], sys.argv[2]
    F = GF4() if fld == 'gf4' else PF(int(fld))
    b, t = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else ((2, 2) if fld == 'gf4' else (2, 2 if int(fld) > 3 else 1))
    T, n = build(name, F, b, t)
    info, null = analyse(T, n, F)
    print(name, F.name, 'b,t =', b, t, info, '2l+3e-2D =', 2 * info['l'] + 3 * info['e'] - 2 * info['D'])
    prods, m = satzA(T, F, null)
    bad = check(F, prods, m)
    print('  algorithm: m =', m, 'r =', len(prods), '5m-r =', 5 * m - len(prods), 'unit-pair failures:', bad)
    if len(sys.argv) > 5 and fld != 'gf4':
        out = {'format_version': 1, 'id': '3x2x%d-r%d-gf%s-kernsatz' % (m, len(prods), fld), 'n': 3, 'k': 2, 'm': m,
               'rank': len(prods), 'ring': 'GF(%s)' % fld, 'products': [{'u': U, 'v': V, 'w': W} for U, V, W in prods]}
        json.dump(out, open(sys.argv[5], 'w'))
