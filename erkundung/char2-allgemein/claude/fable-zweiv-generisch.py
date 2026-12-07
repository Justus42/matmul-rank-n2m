# Exact polynomial-coefficient linear algebra for the diagonal kernel in
# characteristic 2, at a shear value z in GF(2^k).
#
# Call:  python3 -I -B fable-zweiv-generisch.py [block]
#   block in {check, copyy, alts, polyd, zwei, kette, all}; default: all
#
# The models (FullS/CopyY, AltS, PolyD) and the tests (raw Brent solvability,
# H, W, E, diagonal kernel, D_K, ker F_K) follow the code in
# erkundung/char2-allgemein/chatgpt-zweiv.md (appendix B, C) and
# chatgpt-zweiv-2.md (appendix A.1, A.2). New here:
#   * coefficients in GF(2^k) by restriction of scalars to GF(2), so that the
#     shear value z can be an element outside GF(2) (k = 1: z in {0, 1});
#   * the chain J_1 = H, J_2 = W, J_3, J_4;
#   * h* = rho_J - 3n + s, E_0, T = E cap W, T_0 = E_0 cap W;
#   * the square-return space P, the twisted Koszul map Delta2 on P^3 and the
#     naked diagonal relations;
#   * inputs of H and W with all coordinates in GF(2) ("constant inputs");
#   * intersections of the input spaces at two different shear values;
#   * a chained multi-layer family (model_chain) and its Brent-violating
#     relations.
# Only the Python standard library is used. All ranks are exact.
import sys
import time
from itertools import product
from math import comb

MODPOLY = {1: None, 2: (1, 0), 3: (1, 0), 4: (1, 0), 5: (2, 0), 6: (1, 0), 7: (1, 0), 8: (4, 3, 1, 0)}


def mon3(d):
    return [(i, j, d - i - j) for i in range(d + 1) for j in range(d - i + 1)]


def xors(items):
    r = 0
    for x in items:
        r ^= x
    return r


def bits(x):
    while x:
        y = x & -x
        yield y.bit_length() - 1
        x ^= y


def elim(cols):
    """Gaussian elimination over GF(2); returns pivot dict and kernel combos."""
    basis = {}
    ker = []
    for i, c in enumerate(cols):
        b = 1 << i
        while c:
            k = c.bit_length() - 1
            if k not in basis:
                basis[k] = (c, b)
                break
            v, u = basis[k]
            c ^= v
            b ^= u
        if not c:
            ker.append(b)
    return basis, ker


def apply(cols, b):
    return xors(cols[i] for i in bits(b))


def coords(cols):
    basis, _ = elim(cols)

    def f(v):
        b = 0
        while v:
            k = v.bit_length() - 1
            if k not in basis:
                return None
            x, y = basis[k]
            v ^= x
            b ^= y
        return b
    return f


def residue(vectors):
    """Projection modulo the span of the given vectors (normal form)."""
    bb, _ = elim(vectors)

    def proj(x):
        r = 0
        while x:
            k = x.bit_length() - 1
            if k in bb:
                x ^= bb[k][0]
            else:
                r ^= 1 << k
                x ^= 1 << k
        return r
    return proj


def rank(vectors):
    return len(elim(vectors)[0])


class Ring:
    """Polynomials with coefficients in GF(2^k); bit index = monomial * k + e."""

    def __init__(self, k):
        self.k = k
        self.ind = {}
        self.mon = []
        self.cache = {}

    def mid(self, e):
        i = self.ind.get(e)
        if i is None:
            i = self.ind[e] = len(self.mon)
            self.mon.append(e)
        return i

    def bit(self, e):
        return 1 << (self.mid(e) * self.k)

    def mulmon(self, p, fun, key):
        """Multiply every monomial by a model-specific monomial map fun(mon) -> list of mons."""
        k = self.k
        r = 0
        cache = self.cache
        while p:
            y = p & -p
            idx = y.bit_length() - 1
            p ^= y
            mi, e = divmod(idx, k)
            ck = (key, mi)
            tg = cache.get(ck)
            if tg is None:
                tg = cache[ck] = [self.mid(t) for t in fun(self.mon[mi])]
            for t in tg:
                r ^= 1 << (t * k + e)
        return r

    def part(self, p, tag):
        """tag 0: Omega part; tag 1: Y part (all monomials with tag >= 1)."""
        k = self.k
        r = 0
        q = p
        while q:
            y = q & -q
            idx = y.bit_length() - 1
            q ^= y
            if (self.mon[idx // k][0] == 0) == (tag == 0):
                r ^= y
        return r

    def mulz(self, p):
        """Multiply by the generator z of GF(2^k) (k >= 2)."""
        k = self.k
        r = 0
        red = MODPOLY[k]
        while p:
            y = p & -p
            idx = y.bit_length() - 1
            p ^= y
            mi, e = divmod(idx, k)
            if e + 1 < k:
                r ^= 1 << (idx + 1)
            else:
                for t in red:
                    r ^= 1 << (mi * k + t)
        return r

    def mulc(self, p, c):
        """Multiply by the field element c (int, bit e = coefficient of z^e)."""
        r = 0
        q = p
        e = 0
        while c >> e:
            if (c >> e) & 1:
                r ^= q
            e += 1
            if c >> e:
                q = self.mulz(q)
        return r


# ---------------------------------------------------------------- models
# A model provides columns q[j], p[j] (polynomials with GF(2) coefficients),
# Omega monomials (0, A0, A1, A2, B0, B1, B2) and Y monomials (1, ...), and the
# maps alpha(mon, i) (left rank-one vector on Y) and raw(mon, i, l) (raw left
# form alpha_i * w_l on Y).

def om_mul(slot):
    def f(mon):
        if mon[0] != 0:
            return []
        e = list(mon)
        e[1 + slot] += 1
        return [tuple(e)]
    return f


class Model:
    def __init__(self, name, k):
        self.name = name
        self.ring = Ring(k)
        self.q = []
        self.p = []

    def om(self, e, inds=()):
        e = list(e)
        for i in inds:
            e[i] += 1
        return self.ring.bit((0, *e))


def model_fulls(d, k, copy_y):
    """FullS(d) (Omega only) or CopyY(d): chatgpt-zweiv.md, appendix B/C."""
    M = Model(('CopyY' if copy_y else 'FullS') + '(%d)' % d, k)
    R = M.ring

    def mon6(d):
        for b in range(d + 1):
            for ma in mon3(d - b):
                for mb in mon3(b):
                    yield (*ma, *mb)
    for mo in mon6(d):
        mo = tuple(2 * i for i in mo)
        for i in range(3):
            M.q.append(M.om(mo, [i]))
            M.p.append(M.om(mo, [i + 3]))
    for mo in mon6(d - 1):
        mo = tuple(2 * i for i in mo)
        co = [0] * 4
        for b in product(range(2), repeat=3):
            co[sum(b)] ^= M.om(mo, [i + 3 * b[i] for i in range(3)])
        M.q.extend([co[0], co[2]])
        M.p.extend([co[1], co[3]])
    if copy_y:
        def cp(f):
            return xors(R.bit((1, *R.mon[i // R.k][1:], 0, 0)) for i in bits(f))
        M.q = [qj ^ cp(qj ^ pj) for qj, pj in zip(M.q, M.p)]

    def alpha(i):
        def f(mon):
            if mon[0] == 0:
                return []
            out = []
            for j in (i, i + 3):
                e = list(mon)
                e[1 + j] += 1
                out.append(tuple(e))
            return out
        return f

    def raw(i, l):
        def f(mon):
            if mon[0] == 0:
                return []
            out = []
            for j in (i, i + 3):
                e = list(mon)
                e[1 + j] += 1
                e[7 + l] += 1
                out.append(tuple(e))
            return out
        return f
    M.alpha, M.raw = alpha, raw
    return M


def model_alts(a, b, k):
    """AltS(a, b): chatgpt-zweiv-2.md, appendix A.2."""
    M = Model('AltS(%d,%d)' % (a, b), k)
    R = M.ring

    def mons(a, b):
        return list(product(mon3(a), mon3(b)))

    def omega(ma, mb, inds=()):
        return M.om([2 * i for i in (*ma, *mb)], inds)

    def y(ma, mb, which, inds=(), kk=0):
        e = ([2 * i for i in ma] + list(mb)) if which == 0 else ([2 * i for i in mb] + list(ma))
        e = e + [0] * 6
        for i in [*inds, 8 + 2 * which + kk]:
            e[i] += 1
        return R.bit((1, *e))
    for which, deg in enumerate([(a + 1, b), (a, b + 1)]):
        for ma, mb in mons(*deg):
            for i in range(3):
                M.q.append(omega(ma, mb, [i]) ^ y(ma, mb, which, [i], 0))
                M.p.append(omega(ma, mb, [3 + i]) ^ y(ma, mb, which, [i], 1))
    for ma, mb in mons(a, b):
        co = [0] * 4
        for flags in product(range(2), repeat=3):
            co[sum(flags)] ^= omega(ma, mb, [i + 3 * f for i, f in enumerate(flags)])
        for which in range(2):
            M.q.append(co[2 * which] ^ y(ma, mb, which, [0, 1, 2], 0))
            M.p.append(co[2 * which + 1] ^ y(ma, mb, which, [0, 1, 2], 1))

    def alpha(i):
        def f(mon):
            if mon[0] == 0:
                return []
            e = list(mon)
            e[1 + i] += 1
            return [tuple(e)]
        return f

    def raw(i, l):
        def f(mon):
            if mon[0] == 0:
                return []
            e = list(mon)
            e[1 + i] += 1
            e[7 + l] += 1
            return [tuple(e)]
        return f
    M.alpha, M.raw = alpha, raw
    return M


def model_chain(kk, a, b, k):
    """Chain of kk AltS blocks along an antidiagonal: bases of bidegree
    (a+kk-1-j, b+j), j < kk, layers of bidegree (a+kk-j, b+j), j <= kk.
    Layer j is the first layer of base j and the second layer of base j-1;
    every base has its own Y block (tag 1+j). kk = 1 is AltS(a, b)."""
    M = Model('Chain(%d;%d,%d)' % (kk, a, b), k)
    R = M.ring
    M.desc = []

    def name(ma, mb):
        return ''.join('%s%d^%d' % (c, i, 2 * e) for c, mo in (('A', ma), ('B', mb)) for i, e in enumerate(mo) if e) or '1'

    def mons(a, b):
        return list(product(mon3(a), mon3(b)))

    def omega(ma, mb, inds=()):
        return M.om([2 * i for i in (*ma, *mb)], inds)

    def y(j, ma, mb, which, inds=(), c=0):
        e = ([2 * i for i in ma] + list(mb)) if which == 0 else ([2 * i for i in mb] + list(ma))
        e = e + [0] * 6
        for i in [*inds, 8 + 2 * which + c]:
            e[i] += 1
        return R.bit((1 + j, *e))
    for j in range(kk + 1):
        for ma, mb in mons(a + kk - j, b + j):
            for i in range(3):
                qq = omega(ma, mb, [i])
                pp = omega(ma, mb, [3 + i])
                if j < kk:
                    qq ^= y(j, ma, mb, 0, [i], 0)
                    pp ^= y(j, ma, mb, 0, [i], 1)
                if j >= 1:
                    qq ^= y(j - 1, ma, mb, 1, [i], 0)
                    pp ^= y(j - 1, ma, mb, 1, [i], 1)
                M.q.append(qq)
                M.p.append(pp)
                M.desc.append('L%d[%s;%d]' % (j, name(ma, mb), i))
    for j in range(kk):
        for ma, mb in mons(a + kk - 1 - j, b + j):
            co = [0] * 4
            for flags in product(range(2), repeat=3):
                co[sum(flags)] ^= omega(ma, mb, [i + 3 * f for i, f in enumerate(flags)])
            for which in range(2):
                M.q.append(co[2 * which] ^ y(j, ma, mb, which, [0, 1, 2], 0))
                M.p.append(co[2 * which + 1] ^ y(j, ma, mb, which, [0, 1, 2], 1))
                M.desc.append('S%d[%s;w%d]' % (j, name(ma, mb), which))

    def alpha(i):
        def f(mon):
            if mon[0] == 0:
                return []
            e = list(mon)
            e[1 + i] += 1
            return [tuple(e)]
        return f

    def raw(i, l):
        def f(mon):
            if mon[0] == 0:
                return []
            e = list(mon)
            e[1 + i] += 1
            e[7 + l] += 1
            return [tuple(e)]
        return f
    M.alpha, M.raw = alpha, raw
    return M


def model_polyd(d, k):
    """PolyD(d), d odd: chatgpt-zweiv.md, appendix B (first branch)."""
    M = Model('PolyD(%d)' % d, k)
    R = M.ring
    for mo in mon3(d):
        co = [0] * (d + 1)
        for b in product(*(range(i + 1) for i in mo)):
            if all(comb(a, kk) % 2 for a, kk in zip(mo, b)):
                co[sum(b)] ^= M.om([*(a - kk for a, kk in zip(mo, b)), *b])
        for j in range((d + 1) // 2):
            if co[2 * j] or co[2 * j + 1]:
                M.q.append(co[2 * j] ^ R.bit((1, *mo, 2 * j, 0, 0)))
                M.p.append(co[2 * j + 1] ^ R.bit((1, *mo, 2 * j + 1, 0, 0)))

    def alpha(i):
        def f(mon):
            if mon[0] == 0:
                return []
            e = list(mon)
            e[1 + i] += 1
            return [tuple(e)]
        return f

    def raw(i, l):
        def f(mon):
            if mon[0] == 0:
                return []
            e = list(mon)
            e[1 + i] += 1
            e[5 + l] += 1
            return [tuple(e)]
        return f
    M.alpha, M.raw = alpha, raw
    return M


# ---------------------------------------------------------------- tests

def brent(M):
    """Raw Brent solvability: every relation of the 12 m row functions must
    hold for the target vectors (independent of the shear value)."""
    R = M.ring
    m = len(M.q)
    rawf = []
    target = []
    for i in range(3):
        for l in range(2):
            for kk, arr in enumerate([M.p, M.q]):
                for j, c in enumerate(arr):
                    rawf.append(R.mulmon(c, om_mul(i + 3 * l), ('o', i + 3 * l))
                                ^ R.mulmon(c, M.raw(i, l), ('r', i, l)))
                    target.append((1 << (i * m + j)) if l == kk else 0)
    br, ker = elim(rawf)
    bad = sum(bool(apply(target, b)) for b in ker)
    return len(br), bad


def profile(M, z):
    """Profile at the shear value z (int; element of GF(2^k))."""
    R = M.ring
    k = R.k
    m = len(M.q)
    mk = m * k
    full = (1 << mk) - 1

    def A(c, slot):
        return R.mulmon(c, om_mul(slot), ('o', slot))

    def al(c, i):
        return R.mulmon(c, M.alpha(i), ('a', i))

    def L(c, i):  # multiplication by C_i = A_i + z B_i on Omega, alpha_i on Y
        return A(c, i) ^ R.mulc(A(c, i + 3), z) ^ al(c, i)

    def ext(c):
        out = [c]
        for _ in range(k - 1):
            out.append(R.mulz(out[-1]))
        return out
    Qraw = [x for c in M.q for x in ext(c)]
    P = [x for c in M.p for x in ext(c)]
    Q = [x ^ R.mulc(y, z) for x, y in zip(Qraw, P)]
    qA = [[L(c, i) for c in Q] for i in range(3)]
    bas0, ker0 = elim(qA[0])
    assert not ker0
    toq = coords(qA[0])
    width = [0]

    def stack(parts):
        w = width[0]
        return xors(c << (j * w) for j, c in enumerate(parts))

    def setwidth():
        width[0] = len(R.mon) * k + 1

    def lift(h, i):
        return toq(apply(qA[i], h))

    def inner(basis):
        hq = [[apply(qA[i], h) for h in basis] for i in range(3)]
        pr = residue(hq[0])
        c1 = [pr(x) for x in hq[1]]
        c2 = [pr(x) for x in hq[2]]
        setwidth()
        cols = [stack([x, y]) for x, y in zip(c1, c2)]
        return [apply(basis, h) for h in elim(cols)[1]]

    def kernel_on(basis, images):
        return [apply(basis, h) for h in elim(images)[1]]

    def dim(S):
        assert len(S) % k == 0, (len(S), k)
        return len(S) // k
    res = {}
    allv = [1 << j for j in range(mk)]
    H = inner(allv)
    W = inner(H)
    J3 = inner(W)
    J4 = inner(J3)
    n, s = dim(H), dim(W)
    res.update(m=m, n=n, s=s, n3=dim(J3), n4=dim(J4), v=n - s)
    psi = [R.part(A(pj, 0) ^ A(qj, 3), 0) for pj, qj in zip(P, Qraw)]
    E = kernel_on(H, [apply(psi, h) for h in H])
    N = dim(E)
    res.update(N=N, B=n - N)
    PW = residue(W)
    PH = residue(H)
    PE = residue(E)
    T = kernel_on(E, [PW(h) for h in E])
    res['t'] = dim(T)
    l1 = [lift(h, 1) for h in E]
    l2 = [lift(h, 2) for h in E]
    lifts = [E, l1, l2]
    assert all(x is not None for x in l1 + l2)
    qE = [apply(Q, h) for h in E]
    pE = [apply(P, h) for h in E]
    # full first errors on E (Omega part scaled by C_0, Y part scaled by alpha_0)
    err = []
    for i in (1, 2):
        row = []
        for j in range(len(E)):
            pi = apply(P, lifts[i][j])
            row.append((R.part(L(pi, 0) ^ A(qE[j], i + 3), 0), R.part(L(pi, 0) ^ L(pE[j], i), 1)))
        err.append(row)
    setwidth()
    E0 = kernel_on(E, [stack([err[0][j][0], err[1][j][0], err[0][j][1], err[1][j][1]]) for j in range(len(E))])
    res['N0'] = dim(E0)
    T0 = kernel_on(E0, [PW(h) for h in E0])
    res['t0'] = dim(T0)
    # diagonal kernel on E^3
    dat = []
    naked = []
    for i in range(3):
        for j in range(len(E)):
            pi = apply(P, lifts[i][j])
            rel = L(L(qE[j], i), i)
            dat.append((rel, err[0][j][0] if i == 1 else 0, err[1][j][0] if i == 2 else 0, R.part(L(pi, i), 1)))
            naked.append(rel)
    setwidth()
    Dker = elim([stack(t) for t in dat])[1]
    Nk = elim(naked)[1]
    res['dT'] = dim(Dker)
    res['dnaked'] = dim(Nk)
    # triples as input vectors
    trip = [h << (i * mk) for i in range(3) for h in E]
    Dvec = [apply(trip, b) for b in Dker]
    Nvec = [apply(trip, b) for b in Nk]
    # Koszul part D_K and kernel of F_K
    H1 = [lift(h, 1) for h in H]
    H2 = [lift(h, 2) for h in H]
    DKcols = [a ^ (h << mk) for h, a in zip(H, H1)] + [a ^ (h << (2 * mk)) for h, a in zip(H, H2)] \
        + [(b << mk) ^ (a << (2 * mk)) for a, b in zip(H1, H2)]
    PJ = residue(DKcols)
    jcols = list(E) + [h << mk for h in l1] + [h << (2 * mk) for h in l2]
    kd = [apply(Dker, h) for h in elim([PJ(apply(jcols, b)) for b in Dker])[1]]
    deepcols = [PW(h) for h in E] + [PH(h) << mk for h in l1] + [PH(h) << (2 * mk) for h in l2]
    deep = [apply(kd, h) for h in elim([apply(deepcols, b) for b in kd])[1]]
    res.update(DK=dim(kd), kerFK=dim(deep), imFK=dim(kd) - dim(deep))
    # h* = rho_J - 3 n + s
    rho = len(elim(qA[0] + qA[1] + qA[2])[1])
    assert rho % k == 0
    rho //= k
    res.update(rho=rho, hstar=rho - 3 * n + s)
    # square return: P = {tau in E : a_i^2 tau in E, i = 1, 2}
    PJ0 = residue(qA[0])

    def sqret(S, target):
        PT = residue(target)
        cur = list(S)
        out = {}
        for i in (1, 2):
            li = [lift(h, i) for h in cur]
            im = [apply(qA[i], x) for x in li]
            cur = kernel_on(cur, [PJ0(x) for x in im])
            l2i = [lift(lift(h, i), i) for h in cur]
            cur2 = elim([PT(x) for x in l2i])[1]
            cur = [apply(cur, c) for c in cur2]
        for i in (1, 2):
            out[i] = [lift(lift(h, i), i) for h in cur]
        return cur, out
    Pm, Psq = sqret(E, E)
    P2, _ = sqret(Pm, Pm)
    res.update(p=dim(Pm), p2=dim(P2))
    PWm = kernel_on(Pm, [PW(h) for h in Pm])
    res['pW'] = dim(PWm)
    # twisted Koszul map Delta2(t0, t1, t2) = (a1^2 t2 + a2^2 t1, t2 + a2^2 t0, t1 + a1^2 t0)
    d2 = []
    for h, s1, s2 in zip(Pm, Psq[1], Psq[2]):
        d2.append((s2 << mk) ^ (s1 << (2 * mk)))          # tau_0 = h
        d2.append(s2 ^ (h << (2 * mk)))                   # tau_1 = h
        d2.append(s1 ^ (h << mk))                         # tau_2 = h
    rk2 = rank(d2)
    assert rk2 % k == 0
    res['rkD2'] = rk2 // k
    assert rank(d2 + Nvec) == rank(Nvec)
    both = rank(d2) + rank(Dvec) - rank(d2 + Dvec)
    assert both % k == 0
    res['D2inD'] = both // k
    res['h2'] = res['dnaked'] - res['rkD2']
    # W-inputs with all coordinates in GF(2)
    if k > 1:
        mask = xors(1 << (j * k) for j in range(m))
        res['Wconst'] = len(elim([h & (full ^ mask) for h in W])[1])
        res['Hconst'] = len(elim([h & (full ^ mask) for h in H])[1])
    else:
        res['Wconst'] = res['Hconst'] = None
    res['spaces'] = dict(H=H, W=W, J3=J3, E=E, T=T, E0=E0, T0=T0, P=Pm)
    return res


KEYS = ['m', 'n', 's', 'n3', 'n4', 'v', 'B', 'N', 'N0', 't', 't0', 'dT', 'dnaked', 'DK', 'kerFK', 'imFK',
        'rho', 'hstar', 'p', 'p2', 'pW', 'rkD2', 'D2inD', 'h2', 'Hconst', 'Wconst']


def report(M, zname, res):
    cap = res['dT'] <= 2 * res['v'] + res['hstar']
    rest = res['DK'] <= 2 * res['v']
    print(M.name, 'k=%d' % M.ring.k, 'z=' + zname, ' '.join('%s=%s' % (key, res[key]) for key in KEYS),
          'cap(dT<=2v+h*)=%s' % cap, 'rest(DK<=2v)=%s' % rest,
          'dT-2v-h*=%d' % (res['dT'] - 2 * res['v'] - res['hstar']),
          '2t-N=%d' % (2 * res['t'] - res['N']), '2s-m=%d' % (2 * res['s'] - res['m']), flush=True)


def run(build, shear, do_brent=True):
    for num, (k, z, zname) in enumerate(shear):
        t0 = time.time()
        M = build(k)
        if do_brent and num == 0:
            br, bad = brent(M)
            print(M.name, 'raw Brent: brank=%d badbasis=%d' % (br, bad), flush=True)
        res = profile(M, z)
        report(M, zname, res)
        print('   time %.1fs' % (time.time() - t0), flush=True)


def two_shear(build, k, z1, z2):
    """Dimensions of the intersections of the input spaces at two shear values."""
    M = build(k)
    r1, r2 = profile(M, z1), profile(M, z2)
    out = []
    for nm in ('H', 'E', 'E0', 'W', 'J3', 'T', 'T0', 'P'):
        a, b = r1['spaces'][nm], r2['spaces'][nm]
        cap = (len(a) + len(b) - rank(a + b)) // k
        out.append('%s:%d,%d,cap=%d' % (nm, len(a) // k, len(b) // k, cap))
    print(M.name, 'k=%d z=%d z\'=%d' % (k, z1, z2), 'm=%d N0=%d' % (r1['m'], r1['N0']), ' '.join(out), flush=True)


def bad_relations(M, limit=2):
    """Print light representatives of the Brent-violating relations."""
    R = M.ring
    m = len(M.q)
    rawf, target, lab = [], [], []
    for i in range(3):
        for l in range(2):
            for kk, arr in enumerate([M.p, M.q]):
                for j, c in enumerate(arr):
                    rawf.append(R.mulmon(c, om_mul(i + 3 * l), ('o', i + 3 * l))
                                ^ R.mulmon(c, M.raw(i, l), ('r', i, l)))
                    target.append((1 << (i * m + j)) if l == kk else 0)
                    lab.append('%s%d*%s(%s)' % ('AB'[l], i, 'pq'[kk], M.desc[j]))
    _, ker = elim(rawf)
    good = [b for b in ker if not apply(target, b)]
    bad = [b for b in ker if apply(target, b)]

    def wt(x):
        return bin(x).count('1')
    reps = []
    for b in bad:
        better = True
        while better:
            better = False
            for gd in good:
                if wt(b ^ gd) < wt(b):
                    b ^= gd
                    better = True
        reps.append(b)
    for b in sorted(set(reps), key=wt)[:limit]:
        print('   relation:', ' + '.join(lab[i] for i in bits(b)))
        print('   target:  ', ' + '.join('e%d(x)%s' % (i // m, M.desc[i % m]) for i in bits(apply(target, b))),
              flush=True)


SH = [(1, 1, '1'), (1, 0, '0'), (2, 2, 'w(GF4)'), (3, 2, 'u(GF8)')]
SH_LIGHT = [(1, 1, '1'), (2, 2, 'w(GF4)')]
SH_ONE = [(1, 1, '1')]


def block_check():
    # reference values of the sources at z = 1
    run(lambda k: model_fulls(1, k, True), SH_ONE)
    run(lambda k: model_fulls(2, k, True), SH_ONE)
    run(lambda k: model_alts(1, 1, k), SH_ONE)
    run(lambda k: model_polyd(3, k), SH_ONE)
    run(lambda k: model_polyd(5, k), SH_ONE)
    run(lambda k: model_fulls(2, k, False), SH_ONE)


def block_copyy():
    run(lambda k: model_fulls(1, k, True), SH)
    run(lambda k: model_fulls(2, k, True), SH)
    run(lambda k: model_fulls(3, k, True), SH)
    run(lambda k: model_fulls(5, k, True), SH_LIGHT)
    run(lambda k: model_fulls(7, k, True), SH_LIGHT)
    run(lambda k: model_fulls(8, k, True), SH_ONE)


def block_alts():
    run(lambda k: model_alts(0, 0, k), SH)
    run(lambda k: model_alts(1, 0, k), SH)
    run(lambda k: model_alts(1, 1, k), SH)
    run(lambda k: model_alts(2, 1, k), SH_LIGHT)
    run(lambda k: model_alts(2, 2, k), SH_LIGHT)
    run(lambda k: model_alts(3, 3, k), SH_LIGHT)
    run(lambda k: model_alts(4, 2, k), SH_ONE)


def block_polyd():
    run(lambda k: model_polyd(3, k), SH)
    run(lambda k: model_polyd(5, k), SH)
    run(lambda k: model_polyd(7, k), SH)
    for d in (9, 11, 13, 15):
        run(lambda k: model_polyd(d, k), SH_LIGHT)
    for d in (17, 19, 21, 23):
        run(lambda k: model_polyd(d, k), SH_ONE)


def block_zwei():
    builds = [lambda k: model_fulls(2, k, True), lambda k: model_fulls(3, k, True),
              lambda k: model_alts(1, 1, k), lambda k: model_alts(2, 1, k), lambda k: model_alts(3, 3, k),
              lambda k: model_polyd(7, k), lambda k: model_polyd(11, k), lambda k: model_polyd(15, k)]
    for b in builds:
        two_shear(b, 3, 2, 4)
        two_shear(b, 4, 2, 4)
    # the special shear value 1 against a value outside GF(2)
    for b in builds[:3]:
        two_shear(b, 2, 1, 2)


def block_kette():
    for kk, a, b in ((1, 1, 1), (2, 0, 0), (2, 1, 0), (3, 0, 0)):
        run(lambda k: model_chain(kk, a, b, k), SH)
        if kk > 1:
            bad_relations(model_chain(kk, a, b, 1))


if __name__ == '__main__':
    blk = sys.argv[1] if len(sys.argv) > 1 else 'all'
    blocks = dict(check=block_check, copyy=block_copyy, alts=block_alts, polyd=block_polyd,
                  zwei=block_zwei, kette=block_kette)
    t0 = time.time()
    for name, fun in blocks.items():
        if blk in (name, 'all'):
            print('== block', name, flush=True)
            fun()
    print('total time %.1fs' % (time.time() - t0))
