# Search for block systems with dim C4 <= 6
# (A9, u_Omega = 7, characteristic 2, profile 10x(1,3) + 1x(1,4)).
#
# Setting (chatgpt-a9-typ3.md (T16)-(T23), opus-gegenlesung-a9-typ3.md section 4):
#   V = ker(tr : Gamma^2 F^3 (x) F^3 -> F), dim V = 17, coordinates: 6 symmetric
#   entries (00,11,22,12,02,01) times 3.  A block is X_P = P^2 (x) G_P with
#   P = (1, x, y), G_P inside (P^[2])^perp, dim G_P in {1, 2}.
#   A_n = sum_P n(P) pr_P,  W3(n) = alt(n) (x) n^[2],  F4(n) = A_n W3(n),
#   C4 = span of the 15 coefficient vectors of the quartic F4.
#
# Only the Python standard library is used.  Fixed seed.
# Call: python3 -I -B claudecode-c4-blocksysteme.py

import itertools, random, time, collections, sys

SEED = 20261208
random.seed(SEED)
T_START = time.time()

# ---------------------------------------------------------------- fields
POLYS = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011, 8: 0x11B}


class GF:
    """GF(2^k) with multiplication and inverse tables."""

    def __init__(self, k):
        self.k = k
        self.q = q = 1 << k
        poly = POLYS[k]

        def mulslow(a, b):
            r = 0
            while b:
                if b & 1:
                    r ^= a
                a <<= 1
                if a & q:
                    a ^= poly
                b >>= 1
            return r
        self.M = [[mulslow(a, b) for b in range(q)] for a in range(q)]
        self.I = [0] * q
        for a in range(1, q):
            self.I[a] = next(b for b in range(1, q) if self.M[a][b] == 1)

    def name(self, x):
        if self.k == 2:
            return ['0', '1', 'w', 'w2'][x]
        return str(x)


def rank(F, rows, ncol):
    M, I = F.M, F.I
    rows = [list(r) for r in rows]
    rk = 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        Mi = M[I[rows[rk][c]]]
        rows[rk] = [Mi[x] for x in rows[rk]]
        pr = rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                Mf = M[rows[i][c]]
                rows[i] = [x ^ Mf[y] for x, y in zip(rows[i], pr)]
        rk += 1
    return rk


def solve_multi(F, cols, rhs_list):
    """Solve sum_j x_j cols[j] = rhs for each rhs; None if cols are dependent."""
    M, I = F.M, F.I
    n, m = len(cols), len(cols[0])
    A = [[cols[j][i] for j in range(n)] + [rh[i] for rh in rhs_list] for i in range(m)]
    rk = 0
    for c in range(n):
        piv = next((i for i in range(rk, m) if A[i][c]), None)
        if piv is None:
            return None
        A[rk], A[piv] = A[piv], A[rk]
        Mi = M[I[A[rk][c]]]
        A[rk] = [Mi[x] for x in A[rk]]
        pr = A[rk]
        for i in range(m):
            if i != rk and A[i][c]:
                Mf = M[A[i][c]]
                A[i] = [x ^ Mf[y] for x, y in zip(A[i], pr)]
        rk += 1
    for i in range(rk, m):
        assert all(x == 0 for x in A[i][n:]), "rhs not in span"
    return [[A[i][n + t] for i in range(n)] for t in range(len(rhs_list))]


def dot(F, a, b):
    r = 0
    for x, y in zip(a, b):
        r ^= F.M[x][y]
    return r


def frob(F, v):
    return [F.M[x][x] for x in v]


def cross(F, u, v):
    M = F.M
    return [M[u[1]][v[2]] ^ M[u[2]][v[1]], M[u[2]][v[0]] ^ M[u[0]][v[2]],
            M[u[0]][v[1]] ^ M[u[1]][v[0]]]


def collinear(F, P, Q, R):
    return dot(F, P, cross(F, Q, R)) == 0


def perp(F, w):
    """basis of {h : w.h = 0}"""
    M, I = F.M, F.I
    i = next(k for k in range(3) if w[k])
    B = []
    for o in [k for k in range(3) if k != i]:
        h = [0, 0, 0]
        h[o] = 1
        h[i] = M[w[o]][I[w[i]]]
        B.append(h)
    return B


def directions(F, P):
    """all one-dimensional G_P inside (P^[2])^perp"""
    M = F.M
    B = perp(F, frob(F, P))
    out = []
    for c in [(1, 0)] + [(a, 1) for a in range(F.q)]:
        out.append([M[c[0]][B[0][t]] ^ M[c[1]][B[1][t]] for t in range(3)])
    return out


# ---------------------------------------------------------------- C4
SYM = [(0, 0), (1, 1), (2, 2), (1, 2), (0, 2), (0, 1)]
OFF = [(1, 2), (0, 2), (0, 1)]          # alt(n)_{OFF[l]} = n_l


def tens(F, S, h):
    return [F.M[S[ij]][h[k]] for ij in SYM for k in range(3)]


def sq(F, P):
    return {(i, j): F.M[P[i]][P[j]] for (i, j) in SYM}


def block_basis(F, blocks):
    cols, owner = [], []
    for bi, (P, G) in enumerate(blocks):
        for h in G:
            cols.append(tens(F, sq(F, P), h))
            owner.append(bi)
    return cols, owner


def Evec(l, k):
    v = [0] * 18
    v[SYM.index(OFF[l]) * 3 + k] = 1
    return v


EBASIS = [Evec(l, k) for l in range(3) for k in range(3)]
MONO4 = [e for e in itertools.product(range(5), repeat=3) if sum(e) == 4]
MIDX = {e: i for i, e in enumerate(MONO4)}


def c4_matrix(F, blocks, cb=None):
    """15 x 17 coefficient matrix of F4 in block coordinates (None if not direct).
    W3(n) = sum_{l,k} n_l n_k^2 E_{lk};  F4(n) = sum_m n_m A_m W3(n)."""
    cols, owner = cb if cb else block_basis(F, blocks)
    if len(cols) != 17:
        return None
    xs = solve_multi(F, cols, EBASIS)
    if xs is None:
        return None
    M = F.M
    coef = [[0] * 17 for _ in MONO4]
    for l in range(3):
        for k in range(3):
            x = xs[3 * l + k]
            for m in range(3):
                e = [0, 0, 0]
                e[m] += 1
                e[l] += 1
                e[k] += 2
                row = coef[MIDX[tuple(e)]]
                for j in range(17):
                    if x[j]:
                        row[j] ^= M[blocks[owner[j]][0][m]][x[j]]
    return coef


def c4_dim(F, blocks, cb=None):
    co = c4_matrix(F, blocks, cb)
    return None if co is None else rank(F, co, 17)


# ---------------------------------------------------------------- conditions
def U_L(F, n):
    """basis of U_L = Gamma^2(ker n) (x) n^[2]:  a^2, ab+ba (= alt(a x b)), b^2"""
    M = F.M
    a, b = perp(F, n)
    nu = frob(F, n)
    Saa = {(p, r): M[a[p]][a[r]] for (p, r) in SYM}
    Sbb = {(p, r): M[b[p]][b[r]] for (p, r) in SYM}
    Sab = {(p, r): (M[a[p]][b[r]] ^ M[a[r]][b[p]]) if p != r else 0 for (p, r) in SYM}
    return [tens(F, Saa, nu), tens(F, Sab, nu), tens(F, Sbb, nu)]


def marked(F, P, G, n):
    """P^2 (x) n^[2] in X_P"""
    nu = frob(F, n)
    if len(G) == 2:
        return True
    return cross(F, G[0], nu) == [0, 0, 0]


def defect_line(F, blocks, n, cb=None):
    """Necessary block conditions for a defective line with rho = 3 (C13, T10):
    no two-block on L, no marked point on L, regular (<= 5 blocks on L),
    U_L cap X_L = 0.  Returns (K, D+ rows in block coords) with
    K = support of the U_L components outside L = supp D+, D+ = A_n U_L."""
    cols, owner = cb if cb else block_basis(F, blocks)
    onL = [i for i, (P, G) in enumerate(blocks) if dot(F, n, P) == 0]
    for i in onL:
        P, G = blocks[i]
        if len(G) == 2:
            return None, "two-block on L"
        if marked(F, P, G, n):
            return None, "marked point on L"
    if len(onL) > 5:
        return None, "exceptional line"
    xs = solve_multi(F, cols, U_L(F, n))
    out = [[x[j] if owner[j] not in onL else 0 for j in range(17)] for x in xs]
    if rank(F, out, 17) != 3:
        return None, "U_L cap X_L != 0"
    Dp = [[F.M[dot(F, n, blocks[owner[j]][0])][x[j]] for j in range(17)] for x in out]
    K = sorted({owner[j] for x in out for j in range(17) if x[j]})
    return (K, Dp), "ok"


def full_support_count(F, Dp, K, owner):
    """number of vectors in D+ (over F) with nonzero component on every block of K"""
    c = 0
    for co in itertools.product(range(F.q), repeat=3):
        v = [F.M[co[0]][Dp[0][j]] ^ F.M[co[1]][Dp[1][j]] ^ F.M[co[2]][Dp[2][j]] for j in range(17)]
        if all(any(v[j] for j in range(17) if owner[j] == P) for P in K):
            c += 1
    return c


def triangle_designs(F, blocks, limit=1, nodelimit=200000):
    """(S1), (S19): ten pairwise distinct non-collinear triples of block points and a
    distribution mu of the four places of the (1,4)-class (sum mu = 4, mu <= 1 at a
    one-block, mu <= 2 at a two-block, support with three non-collinear points) such
    that point P lies in exactly 2 dim G_P - mu_P triples."""
    pts = [P for P, G in blocks]
    cap = [2 * len(G) for P, G in blocks]
    n = len(pts)
    idx = list(range(n))
    nonc = {t: not collinear(F, *(pts[i] for i in t)) for t in itertools.combinations(idx, 3)}
    triples = [t for t in itertools.combinations(idx, 3) if nonc[t]]
    mus = set()
    for parts in [(1, 1, 1, 1), (2, 1, 1)]:
        for sup in itertools.combinations(idx, len(parts)):
            if not any(nonc[t] for t in itertools.combinations(sup, 3)):
                continue
            for perm in set(itertools.permutations(parts)):
                if any(m == 2 and cap[i] < 4 for i, m in zip(sup, perm)):
                    continue
                mu = [0] * n
                for i, m in zip(sup, perm):
                    mu[i] = m
                mus.add(tuple(mu))
    out = []
    nodes = [0]
    for mu in sorted(mus):
        deg = [cap[i] - mu[i] for i in idx]
        if sum(deg) != 30:
            continue
        sol = []

        def bt():
            nodes[0] += 1
            if nodes[0] > nodelimit:
                return False
            if len(sol) == 10:
                return all(d == 0 for d in deg)
            i = max(idx, key=lambda j: deg[j])
            if deg[i] == 0:
                return False
            for t in triples:
                if i in t and t not in sol and all(deg[j] > 0 for j in t):
                    for j in t:
                        deg[j] -= 1
                    sol.append(t)
                    if bt():
                        return True
                    sol.pop()
                    for j in t:
                        deg[j] += 1
            return False
        if bt():
            out.append((mu, list(sol)))
            if len(out) >= limit:
                break
    return out


def type3_assignment(blocks, mu, tri, K, onL):
    """(S18) with (T13) in Opus' version for exactly one defective line L:
    a Type-III place is a (two-block, triangle) incidence with mu_P <= 1.
    If P is in K, the triangle needs >= 2 points in K, and if exactly two, the
    third point lies on L and is a one-block.  Returns per triangle one admissible
    Type-III vertex (or None)."""
    cap = [2 * len(G) for P, G in blocks]
    choice = []
    for t in tri:
        c = None
        for P in t:
            if cap[P] == 4 and mu[P] <= 1:
                if P not in K:
                    c = P
                    break
                inK = [x for x in t if x in K]
                if len(inK) == 3 or (len(inK) == 2 and all(x in onL and cap[x] == 2 for x in t if x not in K)):
                    c = P
                    break
        choice.append(c)
    return choice


def cubic_rank(F, normals):
    mons = [e for e in itertools.product(range(4), repeat=3) if sum(e) == 3]
    rows = []
    for n in normals:
        r = []
        for e in mons:
            v = 1
            for x, k in zip(n, e):
                for _ in range(k):
                    v = F.M[v][x]
            r.append(v)
        rows.append(r)
    return rank(F, rows, 10) if rows else 0


def all_lines(F):
    """normals of all lines that contain an affine point (line at infinity excluded)"""
    q = F.q
    L = [[1, x, y] for x in range(q) for y in range(q) if (x, y) != (0, 0)]
    L += [[0, 1, y] for y in range(q)] + [[0, 0, 1]]
    return L


def omega_completion(F, blocks, nL, Dp, cb):
    """Level 3 (second sort): lines with >= 3 marked block points (candidates for
    non-defective Omega lines, U_L subset X_L) and lines passing defect_line with the
    same D+.  Ten Omega lines need cubic rank 10 of their normals."""
    nondef, defc = [], []
    for n in all_lines(F):
        mk = sum(1 for P, G in blocks if dot(F, n, P) == 0 and marked(F, P, G, n))
        if mk >= 3:
            nondef.append(n)
        r, _ = defect_line(F, blocks, n, cb)
        if r and rank(F, Dp + r[1], 17) == 3:
            defc.append(n)
    return nondef, defc, cubic_rank(F, nondef + defc)


def analyse(F, blocks, nL, designs=40):
    """Level 1 + Level 2 check for a block system with given defective line nL."""
    cb = block_basis(F, blocks)
    pts = [P for P, G in blocks]
    r, why = defect_line(F, blocks, nL, cb)
    if not r:
        return None, why
    K, Dp = r
    if len(K) < 5 or all(collinear(F, *(pts[i] for i in t)) for t in itertools.combinations(K, 3)):
        return None, "K too small or collinear"
    fs = full_support_count(F, Dp, K, cb[1])
    if fs == 0:
        return None, "no full-support vector in D+ over F"
    onL = [i for i, P in enumerate(pts) if dot(F, nL, P) == 0]
    best = None
    for mu, tri in triangle_designs(F, blocks, limit=designs):
        ch = type3_assignment(blocks, mu, tri, K, onL)
        sc = (sum(1 for c in ch if c is not None), len({c for c in ch if c is not None}))
        if best is None or sc > best[0]:
            best = (sc, mu, tri, ch)
    if best is None:
        return None, "no triangle design"
    if best[0][0] < 5 or best[0][1] < 2:
        return None, "(S18) not satisfiable"
    return dict(K=K, Dp=Dp, fullsupp=fs, onL=onL, score=best[0], mu=best[1], tri=best[2], t3=best[3], cb=cb), "ok"


# ---------------------------------------------------------------- affine symmetry
def affine_group(F):
    q, M = F.q, F.M
    els = []
    for a, b, c, d in itertools.product(range(q), repeat=4):
        if M[a][d] ^ M[b][c] == 0:
            continue
        for t1, t2 in itertools.product(range(q), repeat=2):
            for fr in range(F.k):
                els.append(([[1, 0, 0], [t1, a, b], [t2, c, d]], fr))
    return els


def point_image(F, g, fr, P):
    P2 = list(P)
    for _ in range(fr):
        P2 = frob(F, P2)
    return tuple(dot(F, g[i], P2) for i in range(3))


def log(*a):
    print(*a)
    sys.stdout.flush()


def fmt_vec(F, v):
    return '(' + ','.join(F.name(x) for x in v) + ')'


# ================================================================= main
log("seed", SEED)

# ---- S0: GF(2)
F2 = GF(1)
log("\n== S0: GF(2) ==")
log("affine points:", F2.q ** 2, "; a block system needs 17 - b >= 9 points, so GF(2) has no case")

# ---- S1: GF(4) random block systems without line conditions
F = GF(2)
M = F.M
AFF = [(1, x, y) for x in range(4) for y in range(4)]
log("\n== S1: GF(4), random block systems, no line condition ==")
t0 = time.time()
cnt = collections.Counter()
for it in range(40000):
    b = 3 + it % 6                       # b = 3..8 two-blocks
    n1 = 17 - 2 * b
    pts = random.sample(AFF, b + n1)
    bl = [(P, perp(F, frob(F, list(P)))) for P in pts[:b]]
    bl += [(P, [random.choice(directions(F, list(P)))]) for P in pts[b:]]
    cnt[(b, c4_dim(F, bl))] += 1
for b in range(3, 9):
    log("b=%d" % b, {str(d): cnt[(bb, d)] for (bb, d) in sorted(cnt, key=lambda x: (x[0], x[1] or 0)) if bb == b})
log("time %.1f s" % (time.time() - t0))

# ---- S2: GF(4), defective line L: y = 0 fixed, exhaustive for b = 8, 7
log("\n== S2: GF(4), defect line L = {y = 0}, two-blocks off L, one-blocks on L unmarked ==")
nL = [0, 0, 1]
onLpts = [P for P in AFF if dot(F, nL, P) == 0]
offLpts = [P for P in AFF if P not in onLpts]
G = affine_group(F)
stab = [(g, fr) for g, fr in G if all(point_image(F, g, fr, P) in onLpts for P in onLpts)]
perms = [{P: point_image(F, g, fr, P) for P in AFF} for g, fr in stab]
log("AGammaL(2,4):", len(G), " stabiliser of L:", len(stab))


def orbit_reps(b):
    seen, reps = set(), []
    for S in itertools.combinations(offLpts, b):
        if frozenset(S) in seen:
            continue
        reps.append(S)
        for p in perms:
            seen.add(frozenset(p[P] for P in S))
    return reps


def dirs_L(P):
    return [h for h in directions(F, list(P)) if not (P in onLpts and marked(F, P, [h], nL))]


hits = []
t0 = time.time()
for b in (8, 7):
    reps = orbit_reps(b)
    n1 = 17 - 2 * b
    c = collections.Counter()
    for S in reps:
        rest = [P for P in AFF if P not in S]
        for pos in itertools.combinations(rest, n1):
            for ch in itertools.product(*[dirs_L(P) for P in pos]):
                bl = [(P, perp(F, frob(F, list(P)))) for P in S] + [(P, [h]) for P, h in zip(pos, ch)]
                d = c4_dim(F, bl)
                c[d] += 1
                if d is not None and d <= 6:
                    hits.append((b, bl))
    log("b=%d: orbit representatives of two-block sets: %d; cases: %d; dim C4 distribution:" % (b, len(reps), sum(c.values())),
        {str(k): v for k, v in sorted(c.items(), key=lambda x: x[0] or 0)})
log("time %.1f s" % (time.time() - t0))
log("analysis of the hits with dim C4 <= 6:")
good = []
for b, bl in hits:
    res, why = analyse(F, bl, nL)
    if res:
        good.append((b, bl, res))
        log("  b=%d dim=%d level-2 ok: |K|=%d, full-support vectors in D+ = %d, Type-III triangles/blocks = %s" %
            (b, c4_dim(F, bl), len(res['K']), res['fullsupp'], res['score']))
    else:
        log("  b=%d fails: %s" % (b, why))

# ---- S3: GF(4), same defect line, random sampling for b = 6 .. 1
log("\n== S3: GF(4), defect line y = 0, random sampling b = 6..1 ==")
t0 = time.time()
for b in (6, 5, 4, 3, 2, 1):
    n1 = 17 - 2 * b
    c = collections.Counter()
    lv2 = 0
    for it in range(12000):
        S = random.sample(offLpts, b)
        rest = [P for P in AFF if P not in S]
        if len(rest) < n1:
            break
        pos = random.sample(rest, n1)
        bl = [(P, perp(F, frob(F, list(P)))) for P in S] + [(P, [random.choice(dirs_L(P))]) for P in pos]
        d = c4_dim(F, bl)
        c[d] += 1
        if d is not None and d <= 6:
            res, why = analyse(F, bl, nL, designs=10)
            if res:
                lv2 += 1
    log("b=%d: samples %d, dim C4:" % (b, sum(c.values())), {str(k): v for k, v in sorted(c.items(), key=lambda x: x[0] or 0)},
        " level-2 ok among dim<=6:", lv2)
log("time %.1f s" % (time.time() - t0))

# ---- S4: GF(8), GF(16) structured families
log("\n== S4: GF(8), GF(16), structured families (random within family) ==")
t0 = time.time()
for k in (3, 4):
    Fk = GF(k)
    q = Fk.q
    A = [(1, x, y) for x in range(q) for y in range(q)]
    frobc = [(1, x, Fk.M[x][x]) for x in range(q)]
    fams = collections.OrderedDict()
    for fam in ['few lines (2)', 'few lines (3)', 'concurrent lines (3, through origin)', 'Frobenius curve y=x^2',
                'Frobenius curve + line', 'one-blocks with G_P = coordinate perp basis vector',
                'many one-blocks (b<=3)', 'subfield-free random']:
        c = collections.Counter()
        for it in range(500):
            b = random.choice([0, 1, 2, 3]) if fam.startswith('many') else random.choice([4, 5, 6, 7, 8])
            N = 17 - b
            if fam == 'few lines (2)' or fam == 'few lines (3)':
                ls = [[random.randrange(q) for _ in range(3)] for _ in range(2 if '2' in fam else 3)]
                pool = [P for P in A if any(dot(Fk, l, P) == 0 for l in ls)]
            elif fam.startswith('concurrent'):
                ls = [[0, 1, random.randrange(q)] for _ in range(3)]
                pool = [P for P in A if any(dot(Fk, l, P) == 0 for l in ls)]
            elif fam == 'Frobenius curve y=x^2':
                pool = frobc
            elif fam == 'Frobenius curve + line':
                l = [random.randrange(q) for _ in range(3)]
                pool = list(set(frobc + [P for P in A if dot(Fk, l, P) == 0]))
            else:
                pool = A
            if len(pool) < N:
                c['too few points'] += 1
                continue
            pts = random.sample(pool, N)
            bl = [(P, perp(Fk, frob(Fk, list(P)))) for P in pts[:b]]
            for P in pts[b:]:
                if fam.startswith('one-blocks'):
                    bl.append((P, [random.choice(perp(Fk, frob(Fk, list(P))))]))
                else:
                    bl.append((P, [random.choice(directions(Fk, list(P)))]))
            c[c4_dim(Fk, bl)] += 1
        log("GF(%d) %-48s" % (q, fam), {str(kk): v for kk, v in sorted(c.items(), key=lambda x: str(x[0]))})
log("time %.1f s" % (time.time() - t0))

# ---- S5: the counterexample
log("\n== S5: counterexample (first level-2 hit of S2) ==")
b, CE, res = good[0]
cb = res['cb']
pts = [P for P, G in CE]
log("field GF(4) = GF(2)[w]/(w^2+w+1), w2 = w^2 = w+1;  two-blocks:", b, " one-blocks:", 17 - 2 * b)
for i, (P, Gs) in enumerate(CE):
    log("  block %d: P = %s  dim %d  G_P = <%s>%s" % (i, fmt_vec(F, P), len(Gs), ', '.join(fmt_vec(F, h) for h in Gs),
        "  on L" if i in res['onL'] else ""))
co = c4_matrix(F, CE)
log("direct sum:", co is not None, "; sum dim G_P =", sum(len(Gs) for _, Gs in CE),
    "; G_P perp P^[2]:", all(dot(F, frob(F, list(P)), h) == 0 for P, Gs in CE for h in Gs))
log("dim C4 =", rank(F, co, 17))
log("defect line L: normal", fmt_vec(F, nL), " blocks on L:", res['onL'], " K =", res['K'],
    " |K| =", len(res['K']), " dim D+ =", rank(F, res['Dp'], 17),
    " full-support vectors in D+ over GF(4):", res['fullsupp'])
log("4-class distribution mu:", res['mu'])
log("triangles (block indices) and chosen Type-III vertex:")
for t, c in zip(res['tri'], res['t3']):
    log("   ", t, "Type III at", c)
deg = collections.Counter(i for t in res['tri'] for i in t)
log("check degrees 2 dim G_P - mu_P:", all(deg[i] == 2 * len(CE[i][1]) - res['mu'][i] for i in range(len(CE))),
    "; triangles non-collinear:", all(not collinear(F, *(pts[i] for i in t)) for t in res['tri']),
    "; pairwise distinct:", len(set(res['tri'])) == 10)
log("(S18) Type-III triangles / distinct Type-III two-blocks:", res['score'])
# independent check over GF(16): value span of F4(n) at random n
F16 = GF(4)
wq = next(x for x in range(2, 16) if F16.M[x][x] ^ x ^ 1 == 0)
emb = {0: 0, 1: 1, 2: wq, 3: wq ^ 1}
CE16 = [(tuple(emb[x] for x in P), [[emb[x] for x in h] for h in Gs]) for P, Gs in CE]
cb16 = block_basis(F16, CE16)


def W3(Fx, n):
    S = {(0, 0): 0, (1, 1): 0, (2, 2): 0, (1, 2): n[0], (0, 2): n[1], (0, 1): n[2]}
    return tens(Fx, S, frob(Fx, n))


ns = [[random.randrange(16) for _ in range(3)] for _ in range(300)]
ns = [n for n in ns if any(n)]
xs = solve_multi(F16, cb16[0], [W3(F16, n) for n in ns])
vals = [[F16.M[dot(F16, n, CE16[cb16[1][j]][0])][x[j]] for j in range(17)] for n, x in zip(ns, xs)]
log("GF(16): dim C4 (coefficients) =", c4_dim(F16, CE16), "; rank of", len(vals), "values F4(n) =", rank(F16, vals, 17))


def pi0_full(Fx, cbx, v):
    full = [0] * 18
    for j in range(17):
        if v[j]:
            for t in range(18):
                full[t] ^= Fx.M[v[j]][cbx[0][j][t]]
    out = [0] * 9
    for t, (i, j) in enumerate(SYM):
        for k in range(3):
            x = full[t * 3 + k]
            if x and i == 0:
                out[j * 3 + k] ^= x
            if x and j == 0 and i != j:
                out[i * 3 + k] ^= x
    return out


log("pi0 F4(n) = 0 at all samples:", all(pi0_full(F16, cb16, v) == [0] * 9 for v in vals),
    "; pi0 D+ = 0:", all(pi0_full(F, cb, v) == [0] * 9 for v in res['Dp']))
log("7x7 minors: rank 6 < 7, so all 7x7 minors of the 15x17 coefficient matrix vanish")
nondef, defc, cr = omega_completion(F, CE, nL, res['Dp'], cb)
log("level 3 over GF(4): lines with >= 3 marked blocks:", len(nondef), "; defect lines with the same D+:", len(defc),
    "; cubic rank of all their normals:", cr, "(ten Omega lines need 10)")
nL16 = [emb[x] for x in nL]
r16, _ = defect_line(F16, CE16, nL16, cb16)
nondef16, defc16, cr16 = omega_completion(F16, CE16, nL16, r16[1], cb16)
log("level 3 over GF(16): lines with >= 3 marked blocks:", len(nondef16), "; defect lines with the same D+:", len(defc16),
    "; cubic rank:", cr16)

# ---- S6: locus in one-point families over GF(16)
log("\n== S6: locus dim C4 <= 6 when one block of the counterexample moves (over GF(16)) ==")
t0 = time.time()
sub = set(emb.values())
for i, (P, Gs) in enumerate(CE16):
    c = collections.Counter()
    low = []
    if len(Gs) == 2:
        for x, y in itertools.product(range(16), repeat=2):
            Q = (1, x, y)
            if Q != P and Q in [p for p, _ in CE16]:
                continue
            bl = CE16[:i] + [(Q, perp(F16, frob(F16, list(Q))))] + CE16[i + 1:]
            d = c4_dim(F16, bl)
            c[d] += 1
            if d is not None and d <= 6:
                low.append((x, y))
        log("  two-block %d moves over AG(2,16):" % i, {str(k): v for k, v in sorted(c.items(), key=lambda x: x[0] or 0)},
            "; positions with dim<=6:", len(low), "(original position:", (P[1], P[2]) in low, ")")
    else:
        lowd = 0
        for h in directions(F16, list(P)):
            d = c4_dim(F16, CE16[:i] + [(P, [h])] + CE16[i + 1:])
            c[d] += 1
        log("  one-block %d, all 17 directions G_P:" % i, {str(k): v for k, v in sorted(c.items(), key=lambda x: x[0] or 0)})
log("time %.1f s" % (time.time() - t0))
log("\ntotal time %.1f s" % (time.time() - T_START))
