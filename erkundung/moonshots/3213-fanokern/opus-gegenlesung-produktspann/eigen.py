"""Own implementation (independent of fable-beweisarchitektur-m13/) of the
objects of the report: colours, path vectors, product span, rank one spaces,
frame ranks at a point over GF(2^8).

Conventions.  A term is (l1, l2, b0, b1): l1 = A e1, l2 = A e2 (3-bit ints),
b0, b1 = rows of B (m-bit ints).  Colours v1 = e1, v2 = e2, v3 = e1 + e2;
l_c = A v_c, rho_c = B^T J v_c with J the swap, so rho1 = b1, rho2 = b0,
rho3 = b0 ^ b1.  E = F2^3 (x) F2^m, bit i*m + k.  Path z = (z1, z2, z3)
packed as z1 | z2 << 3m | z3 << 6m.
"""
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


# ------------------------------------------------------------ GF(2) algebra
class Ech:
    """Incremental echelon form over GF(2) with optional tags (combinations)."""

    def __init__(self):
        self.rows = {}          # leading bit -> (vector, tag)

    def reduce(self, v, tag=0):
        while v:
            h = v.bit_length()
            if h not in self.rows:
                return v, tag
            rv, rt = self.rows[h]
            v ^= rv
            tag ^= rt
        return 0, tag

    def full_reduce(self, v):
        """Canonical representative modulo the span (all pivot bits cleared)."""
        for h in sorted(self.rows, reverse=True):
            if v >> (h - 1) & 1:
                v ^= self.rows[h][0]
        return v

    def add(self, v, tag=0):
        v, tag = self.reduce(v, tag)
        if v:
            self.rows[v.bit_length()] = (v, tag)
            return True
        return False

    def __len__(self):
        return len(self.rows)

    def contains(self, v):
        return self.reduce(v)[0] == 0


def rank2(vecs):
    e = Ech()
    for v in vecs:
        e.add(v)
    return len(e)


def tens(l, rho, m):
    out = 0
    for i in range(3):
        if l >> i & 1:
            out |= rho << (i * m)
    return out


def colours(t):
    l1, l2, b0, b1 = t
    return (l1, l2, l1 ^ l2), (b1, b0, b0 ^ b1)


def path(t, m):
    L, Rr = colours(t)
    w = 3 * m
    return tens(L[0], Rr[0], m) | tens(L[1], Rr[1], m) << w | tens(L[2], Rr[2], m) << 2 * w


def channel(z, c, m):
    w = 3 * m
    return (z >> (c * w)) & ((1 << w) - 1)


def product(t, m):
    """A (x) B as bit vector, index ((i*2+j)*2+k)*m + l."""
    l1, l2, b0, b1 = t
    cols = (l1, l2)
    rows = (b0, b1)
    out = 0
    for i in range(3):
        for j in range(2):
            if cols[j] >> i & 1:
                for k in range(2):
                    out |= rows[k] << (((i * 2 + j) * 2 + k) * m)
    return out


def tau(N, m):
    """tau_N for N in E (bit i*m+l): sum_j (e_i e_j^T) (x) (e_j e_l^T)."""
    out = 0
    for i in range(3):
        row = (N >> (i * m)) & ((1 << m) - 1)
        for j in range(2):
            out |= row << (((i * 2 + j) * 2 + j) * m)
    return out


def is_omega(t):
    return t[0] != 0 and t[1] != 0 and t[0] != t[1]


def y_class(t):
    """For a Y term (left rank one) the colour c (0,1,2) with l_c = 0."""
    L, _ = colours(t)
    for c in range(3):
        if L[c] == 0:
            return c
    return None


# ------------------------------------------------------------ loading
def _bits(row):
    return sum((int(x) & 1) << i for i, x in enumerate(row))


def load_json(name):
    d = json.loads((ROOT / name).read_text())
    m = d["m"]
    terms, outs = [], []
    for p in d["products"]:
        u = [[int(x) & 1 for x in row] for row in p["u"]]
        l1 = sum(u[i][0] << i for i in range(3))
        l2 = sum(u[i][1] << i for i in range(3))
        b0, b1 = _bits(p["v"][0]), _bits(p["v"][1])
        C = 0
        for i, row in enumerate(p["w"]):
            C |= _bits(row) << (i * m)
        terms.append((l1, l2, b0, b1))
        outs.append(C)
    return m, terms, outs


def load_txt(name):
    lines = [x for x in (ROOT / name).read_text().split("\n") if x.strip()]
    m = int(lines[0].split()[0])
    terms, outs = [], []
    for line in lines[1:]:
        a, b, c = line.split()
        l1 = sum(int(a[2 * i]) << i for i in range(3))
        l2 = sum(int(a[2 * i + 1]) << i for i in range(3))
        b0 = sum(int(b[k]) << k for k in range(m))
        b1 = sum(int(b[m + k]) << k for k in range(m))
        C = sum(int(c[i * m + k]) << (i * m + k) for i in range(3) for k in range(m))
        terms.append((l1, l2, b0, b1))
        outs.append(C)
    return m, terms, outs


def brent(m, terms, outs):
    """sum_t A_t[i][j] B_t[k][l] C_t = [j == k] e_{i,l}."""
    for i in range(3):
        for j in range(2):
            for k in range(2):
                for l in range(m):
                    acc = 0
                    for (l1, l2, b0, b1), C in zip(terms, outs):
                        a = ((l1, l2)[j] >> i) & 1
                        bb = ((b0, b1)[k] >> l) & 1
                        if a and bb:
                            acc ^= C
                    if acc != ((1 << (i * m + l)) if j == k else 0):
                        return False
    return True


# ------------------------------------------------------------ product span
LEFTS = [(l1, l2) for l1 in range(8) for l2 in range(8) if (l1, l2) != (0, 0)]


def rank_one_spaces(m, Vech):
    """For every left matrix: basis of {B : z(A,B) in V} (as (b0, b1))."""
    out = {}
    for l1, l2 in LEFTS:
        e = Ech()
        sols = []
        idx = 0
        gens = []
        for k in range(2):
            for x in range(m):
                b = [0, 0]
                b[k] = 1 << x
                gens.append((b[0], b[1]))
        for j, (b0, b1) in enumerate(gens):
            z = path((l1, l2, b0, b1), m)
            r = Vech.full_reduce(z)
            r, tag = e.reduce(r, 1 << j)
            if r:
                e.rows[r.bit_length()] = (r, tag)
            else:
                B0 = B1 = 0
                for jj in range(len(gens)):
                    if tag >> jj & 1:
                        B0 ^= gens[jj][0]
                        B1 ^= gens[jj][1]
                sols.append((B0, B1))
        if sols:
            out[(l1, l2)] = sols
    return out


def span_rank(m, spaces):
    e = Ech()
    for (l1, l2), sols in spaces.items():
        for b0, b1 in sols:
            e.add(product((l1, l2, b0, b1), m))
    return len(e)


def random_basis(m, spaces, rng, order=None, dimR=None):
    keys = list(spaces) if order is None else list(order)
    if order is None:
        rng.shuffle(keys)
    e, terms = Ech(), []
    for key in keys:
        sols = spaces[key]
        cand = []
        for _ in range(len(sols) + 2):
            B0 = B1 = 0
            for s in sols:
                if rng.getrandbits(1):
                    B0 ^= s[0]
                    B1 ^= s[1]
            cand.append((B0, B1))
        for b0, b1 in cand + sols:
            t = (key[0], key[1], b0, b1)
            if b0 | b1 and e.add(product(t, m)):
                terms.append(t)
    if dimR is not None:
        assert len(terms) == dimR
    return terms


def Vech_of(terms, m):
    e = Ech()
    for t in terms:
        e.add(path(t, m))
    return e


# ------------------------------------------------------------ GF(2^8), modulus 0x11B
EXP, LOG = [0] * 512, [0] * 256
_x = 1
for _i in range(255):
    EXP[_i] = _x
    LOG[_x] = _i
    # multiply by generator 3 in AES field
    _y = _x << 1
    if _y & 0x100:
        _y ^= 0x11B
    _x = _y ^ _x
for _i in range(255, 512):
    EXP[_i] = EXP[_i - 255]


def gm(a, b):
    return EXP[LOG[a] + LOG[b]] if a and b else 0


def ginv(a):
    return EXP[255 - LOG[a]]


def grank_null(rows, ncol):
    """(rank, nullspace basis) of a matrix over GF(256)."""
    rows = [list(r) for r in rows]
    piv, rk = [], 0
    for col in range(ncol):
        p = next((i for i in range(rk, len(rows)) if rows[i][col]), None)
        if p is None:
            continue
        rows[rk], rows[p] = rows[p], rows[rk]
        f = ginv(rows[rk][col])
        rows[rk] = [gm(f, x) for x in rows[rk]]
        pr = rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][col]:
                g = rows[i][col]
                rows[i] = [a ^ gm(g, b) for a, b in zip(rows[i], pr)]
        piv.append(col)
        rk += 1
    free = [c for c in range(ncol) if c not in piv]
    null = []
    for fc in free:
        x = [0] * ncol
        x[fc] = 1
        for i, pc in enumerate(piv):
            x[pc] = rows[i][fc]
        null.append(x)
    return rk, null


def grank(rows, ncol):
    return grank_null(rows, ncol)[0]


def vec(bitsint, n):
    return [(bitsint >> k) & 1 for k in range(n)]


# ------------------------------------------------------------ frame ranks
def random_point(rng):
    while True:
        u0, u1 = rng.randrange(1, 256), rng.randrange(1, 256)
        if u0 != u1:
            return u0, u1


def random_outer(rng):
    while True:
        G = [[rng.randrange(256) for _ in range(3)] for _ in range(3)]
        if grank(G, 3) == 3:
            return G


def left_at(t, u, G):
    l1, l2, _, _ = t
    l = [gm(u[0], l1 >> i & 1) ^ gm(u[1], l2 >> i & 1) for i in range(3)]
    if G is None:
        return l
    return [gm(G[i][0], l[0]) ^ gm(G[i][1], l[1]) ^ gm(G[i][2], l[2]) for i in range(3)]


def right_at(t, u, m):
    _, _, b0, b1 = t
    # rho_v = u0 rho1 + u1 rho2 = u0 b1 + u1 b0
    return [gm(u[0], b1 >> k & 1) ^ gm(u[1], b0 >> k & 1) for k in range(m)]


def h_equations(Ms, m, order):
    """Linear equations in the unknowns of H (order 1) or W (order 2).

    Ms: list of 3 x m matrices M (tensors l (x) rho, or any spanning set).
    order 1: unknowns y0, y1, y2;  <M, e_i y0 - e_0 y_i> = 0 (i = 1, 2).
    order 2: plus y_ij (i, j = 1, 2):  <M, e_j y_i - e_0 y_ij> = 0.
    """
    nb = 3 if order == 1 else 7
    eqs = []
    idx = {(): 0, (1,): 1, (2,): 2, (1, 1): 3, (1, 2): 4, (2, 1): 5, (2, 2): 6}
    for M in Ms:
        for i in (1, 2):
            row = [0] * (nb * m)
            for k in range(m):
                row[idx[()] * m + k] ^= M[i][k]
                row[idx[(i,)] * m + k] ^= M[0][k]
            eqs.append(row)
        if order == 2:
            for i in (1, 2):
                for j in (1, 2):
                    row = [0] * (nb * m)
                    for k in range(m):
                        row[idx[(i,)] * m + k] ^= M[j][k]
                        row[idx[(i, j)] * m + k] ^= M[0][k]
                    eqs.append(row)
    return eqs, nb * m


def h_equations_minors(Ms, m):
    """Coordinate free form of H: phi = (y0,y1,y2) with phi(rho) parallel to l,
    i.e. all three 2x2 minors l_i phi_j(rho) - l_j phi_i(rho) vanish."""
    eqs = []
    for M in Ms:
        for i, j in ((0, 1), (0, 2), (1, 2)):
            row = [0] * (3 * m)
            for k in range(m):
                row[j * m + k] ^= M[i][k]
                row[i * m + k] ^= M[j][k]
            eqs.append(row)
    return eqs, 3 * m


def frame_at(m, terms, u, G):
    """dim S, dim C, n, s, plus checks, at the point u with outer basis G."""
    r = len(terms)
    w = 3 * m
    Ve = Vech_of(terms, m)
    dimV = len(Ve)
    # coordinates of z(t) in a GF(2) basis of V
    heads = sorted(Ve.rows)
    basis = [Ve.rows[h][0] for h in heads]
    be = Ech()
    for i, b in enumerate(basis):
        be.add(b, 1 << i)
    coords = []
    for t in terms:
        rr, tag = be.reduce(path(t, m))
        assert rr == 0
        coords.append([tag >> i & 1 for i in range(dimV)])
    lv = [left_at(t, u, G) for t in terms]
    rv = [right_at(t, u, m) for t in terms]
    Ms = [[[gm(l[i], x) for x in rho] for i in range(3)] for l, rho in zip(lv, rv)]
    ev_rows = [sum(M, []) for M in Ms]
    dimS = grank(ev_rows, 3 * m)
    # evaluation of V via the colour weights (Satz I, part g)
    lam = [gm(u[0], u[0] ^ u[1]), gm(u[1], u[0] ^ u[1]), gm(u[0], u[1])]
    evV = []
    for b in basis:
        row = [0] * w
        for c in range(3):
            zc = channel(b, c, m)
            for k in range(w):
                if zc >> k & 1:
                    row[k] ^= lam[c]
        evV.append(row)
    # with outer basis G the evaluation is (G (x) 1) applied; rank unchanged
    dimS_V, _ = grank_null(evV, w) if evV else (0, [])
    crow = [[gm(l[i], x) for i in range(3) for x in co] for l, co in zip(lv, coords)]
    dimC = grank(crow, 3 * dimV)
    eq1, nc1 = h_equations(Ms, m, 1)
    n = nc1 - grank(eq1, nc1)
    eqm, ncm = h_equations_minors(Ms, m)
    n_minors = ncm - grank(eqm, ncm)
    eq2, nc2 = h_equations(Ms, m, 2)
    s = nc2 - grank(eq2, nc2)
    # V-only: replace the tensors by a basis of the image of evaluation
    # (computed from V alone: evV, transformed by G)
    rk, _ = grank_null(evV, w)
    ev_img = []
    for row in evV:
        M = [row[i * m:(i + 1) * m] for i in range(3)]
        if G is not None:
            M = [[gm(G[i][0], M[0][k]) ^ gm(G[i][1], M[1][k]) ^ gm(G[i][2], M[2][k])
                  for k in range(m)] for i in range(3)]
        ev_img.append(M)
    eqv, ncv = h_equations(ev_img, m, 1)
    n_V = ncv - grank(eqv, ncv)
    eqv2, ncv2 = h_equations(ev_img, m, 2)
    s_V = ncv2 - grank(eqv2, ncv2)
    l0_nonzero = all(l[0] for l in lv)
    return dict(dimV=dimV, dimS=dimS, dimS_V=dimS_V, dimC=dimC, n=n,
                n_minors=n_minors, n_V=n_V, s=s, s_V=s_V, l0=l0_nonzero)


def profile(m, terms, seed=0, points=3):
    rng = random.Random(seed)
    best = None
    raw = []
    for _ in range(points):
        u = random_point(rng)
        G = random_outer(rng)
        f = frame_at(m, terms, u, G)
        raw.append(f)
        key = (f["dimS"], f["dimC"], -f["n"], -f["s"])
        if best is None or key > best[0]:
            best = (key, f)
    f = best[1]
    r = len(terms)
    g = f["dimV"] - f["dimS"]
    d = f["dimC"] - 3 * m - g
    rhoJ = 3 * m - f["dimS"]
    hs = rhoJ - 3 * f["n"] + f["s"]
    v = f["n"] - f["s"]
    x = 5 * r - 24 * m
    e2 = x - v - g - 2 * d - hs
    return dict(v=v, g=g, d=d, e=e2 / 2, hs=hs, n=f["n"], s=f["s"], dpe=d + e2 / 2,
                raw=raw)
