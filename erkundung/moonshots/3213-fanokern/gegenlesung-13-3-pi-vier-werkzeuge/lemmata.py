"""Exact checks of small lemmas used in pi-vier §§2-3 and theta-zwei §§2,6.
Own code. Output is deterministic."""
import random
from common import rank, span, tens, subspaces, dot

A = range(8)          # F2^3 including 0
n = 2                 # right dimension for local checks
X = range(1 << n)

def prod(p, q, x, y):
    """(p,q)(x)(x,y) as four blocks (11,12,21,22) in A(x)X."""
    return (tens(p, x, n), tens(p, y, n), tens(q, x, n), tens(q, y, n))

def add(*gs):
    out = [0, 0, 0, 0]
    for g in gs:
        for i in range(4):
            out[i] ^= g[i]
    return tuple(out)

def path(g):
    b11, b12, b21, b22 = g
    return (b11, b22, b11 ^ b12 ^ b21 ^ b22)

def tau(t):
    return (0, t, t, 0)

# L1: lifting of an arbitrary product by three pure partners; residue (p+q)(x)x
ok = 0
for p in A:
    for q in A:
        for x in X:
            for y in X:
                g = prod(p, q, x, y)
                l0 = prod(p, p, x, 0)          # path (p x, 0, 0)
                l1 = prod(q, q, 0, y)          # path (0, q y, 0)
                l2 = prod(p ^ q, 0, 0, x ^ y)  # path (0, 0, (p+q)(x+y))
                assert path(l0) == (tens(p, x, n), 0, 0)
                assert path(l1) == (0, tens(q, y, n), 0)
                assert path(l2) == (0, 0, tens(p ^ q, x ^ y, n))
                r = add(g, l0, l1, l2)
                assert r[0] == 0 and r[3] == 0 and r[1] == r[2]
                assert r[1] == tens(p ^ q, x, n)
                ok += 1
print("L1 lift residue (p+q)(x)x:", ok, "cases ok")

# L2: pair partners of a pure path P(x)r in colour c, linear in P(x)r, sum = tau
partners = {
    0: [lambda P, r: prod(P, P, r, 0), lambda P, r: prod(P, 0, r, r)],
    1: [lambda P, r: prod(P, P, 0, r), lambda P, r: prod(0, P, r, r)],
    2: [lambda P, r: prod(P, 0, 0, r), lambda P, r: prod(0, P, r, 0)],
}
ok = 0
for c in range(3):
    for P in range(1, 8):
        for r in range(1, 1 << n):
            t = tens(P, r, n)
            want = tuple(t if i == c else 0 for i in range(3))
            g1, g2 = (f(P, r) for f in partners[c])
            assert path(g1) == want and path(g2) == want
            assert add(g1, g2) == tau(t)
            ok += 1
print("L2 pair partners:", ok, "cases ok")

# L3: contraction Lambda^2 A / Lambda^2 L -> L, p^q -> f(p)q + f(q)p
def cross(p, q):
    a = [(p >> i) & 1 for i in range(3)]
    b = [(q >> i) & 1 for i in range(3)]
    c = [a[1] & b[2] ^ a[2] & b[1], a[2] & b[0] ^ a[0] & b[2], a[0] & b[1] ^ a[1] & b[0]]
    return c[0] | c[1] << 1 | c[2] << 2
for f in range(1, 8):
    L = [v for v in A if dot(f, v) == 0]
    lamL = {cross(p, q) for p in L for q in L}
    images = {}
    for p in range(1, 8):
        for q in range(1, 8):
            if p == q:
                continue
            w = cross(p, q)
            im = (q if dot(f, p) else 0) ^ (p if dot(f, q) else 0)
            assert dot(f, im) == 0
            images.setdefault(w, set()).add(im)
    assert all(len(s) == 1 for s in images.values())     # well defined
    ker = {w for w, s in images.items() if s == {0}}
    assert ker | {0} == lamL
    assert {next(iter(s)) for s in images.values()} == set(L)
print("L3 contraction iso Lambda2A/Lambda2L = L: all 7 planes ok")

# L4: pi-vier §2, case h=5 with gamma != 0. A(x)M_f restricted to M=<a0,a1>.
# Tensors in A(x)<a0,a1> as 6-bit ints: tens(p, m, 2) with a0=1, a1=2, a2=3.
a0, a1, a2 = 1, 2, 3
for f in range(1, 8):
    L = [v for v in A if dot(f, v) == 0]
    Y = sorted(span([tens(v, m, 2) for v in L for m in (a0, a1)]))
    assert len(Y) == 16
    # residue class of the active part (p,q)(x)(a0,a1) after lifting its path
    # (needs path in U): by L1 it is (p+q)(x)a0; check it equals p(x)a1 mod U
    cnt = 0
    dmax = 0
    Lb = [v for v in L if v][:2]
    basisY = [tens(v, m, 2) for v in Lb for m in (a0, a1)]
    for Uc in subspaces(4):
        U = set()
        for w in Uc:
            t = 0
            for i in range(4):
                if w >> i & 1:
                    t ^= basisY[i]
            U.add(t)
        S = [(p, q) for p in L for q in L
             if tens(p, a0, 2) in U and tens(q, a1, 2) in U and tens(p ^ q, a2, 2) in U]
        cls = []
        for p, q in S:
            c1 = tens(p ^ q, a0, 2)
            c2 = tens(p, a1, 2)
            assert (c1 ^ c2) in U
            cls.append(c2)
        # dimension of span(cls) modulo U
        d = rank(list(U) + cls) - rank(list(U))
        assert d <= 1, (f, sorted(U))
        cnt += 1
        dmax = max(dmax, d)
    if f == 4:
        print("L4 extra output class <= 1 for all", cnt, "subspaces U cap L(x)<a0,a1> (plane f=%d), max %d" % (f, dmax))
print("L4 ok for all 7 planes")

# L5: generic weights over GF(2^16): sum_c lambda_c z_c = (sp+tq)(x)(sx+ty),
# sum 1/lambda_c = 0, and the generic normal projection
# (mu0 p + mu1 q) ^ (s p + t q) = (mu0 t + mu1 s) p^q  (checked coordinatewise).
MOD = 0x1002D  # x^16 + x^5 + x^3 + x^2 + 1, irreducible
def gm(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> 16:
            a ^= MOD
    return r
def ginv(a):
    r, e = 1, (1 << 16) - 2
    while e:
        if e & 1:
            r = gm(r, a)
        a = gm(a, a)
        e >>= 1
    return r
assert all(gm(ginv(a), a) == 1 for a in (1, 2, 3, 12345, 65535))
rnd = random.Random(1)
def vec(v):  # binary 3-vector -> list of field elements
    return [(v >> i) & 1 for i in range(3)]
def lin(a, u, b, w):
    return [gm(a, x) ^ gm(b, y) for x, y in zip(u, w)]
def wedge(u, w):
    return [gm(u[1], w[2]) ^ gm(u[2], w[1]), gm(u[2], w[0]) ^ gm(u[0], w[2]), gm(u[0], w[1]) ^ gm(u[1], w[0])]
cases = 0
for _ in range(2000):
    s_, t_ = rnd.randrange(1, 1 << 16), rnd.randrange(1, 1 << 16)
    if s_ == t_:
        continue
    lam = [gm(s_, s_ ^ t_), gm(t_, s_ ^ t_), gm(s_, t_)]
    assert ginv(lam[0]) ^ ginv(lam[1]) ^ ginv(lam[2]) == 0
    p, q, x, y = rnd.randrange(8), rnd.randrange(8), rnd.randrange(8), rnd.randrange(8)
    P, Q, Xv, Yv = vec(p), vec(q), vec(x), vec(y)
    # sum lambda_c z_c as 3x3 matrix vs outer product
    z = [(P, Xv), (Q, Yv), ([a ^ b for a, b in zip(P, Q)], [a ^ b for a, b in zip(Xv, Yv)])]
    M = [[0] * 3 for _ in range(3)]
    for c in range(3):
        for i in range(3):
            for j in range(3):
                if z[c][0][i] and z[c][1][j]:
                    M[i][j] ^= lam[c]
    l, r = lin(s_, P, t_, Q), lin(s_, Xv, t_, Yv)
    assert M == [[gm(l[i], r[j]) for j in range(3)] for i in range(3)]
    m0, m1 = rnd.randrange(1, 1 << 16), rnd.randrange(1, 1 << 16)
    lhs = wedge(lin(m0, P, m1, Q), l)
    det = gm(m0, t_) ^ gm(m1, s_)
    assert lhs == [gm(det, v) for v in wedge(P, Q)]
    cases += 1
print("L5 weights, 1/lambda sum, normal projection:", cases, "random cases ok")

# L6: arithmetic of the cross budget and the case table (pi-vier §3)
def beta_min(t):
    return min(b for b in range(0, 30) for w in range(0, b + 1) if max(0, 16 + b - 3 * w) <= 3 * t)
bm = {t: beta_min(t) for t in (0, 1, 2)}
assert bm == {0: 8, 1: 7, 2: 5}
cp = lambda n: -(-n // 2)
full = 6 + cp(9)               # full Fano relation: 11
assert full == 11 and 6 + cp(9) + 11 + 6 > 26 and 12 + cp(6) + 6 + 6 == 27
rows = {
    "billig, zweite in c":      (full + 1) + bm[2] + bm[2],   # B_c, D_c same image, plus K0 kernel
    "billig, zweite in d":      bm[0] + (full - 2) + bm[2],   # D_d = beta_d + 2
    "voll, zweite in d":        (full - 1) + bm[1] + bm[2],   # D_c = beta_c + 1
    "voll, zweite in c":        (full + 1) + bm[2] + bm[2],
}
for k, v in rows.items():
    print("L6 %-22s sum beta >= %d" % (k, v))
    assert v == 22
print("L6 all four rows give 22 > 21")

# L7: theta-zwei §6, model proportional4 (d',r')=(4,1): h >= 7
for j in range(0, 14):
    h = 4 + 4 - 1
    lhs = 2 * h + max(cp(12 - h), -(-(j - 1) // 3) if j > 0 else 0)
    assert (lhs > 17) == (j >= 11), (j, lhs)
print("L7 2h+max(...)<=17 fails for proportional4 exactly when j>=11")
