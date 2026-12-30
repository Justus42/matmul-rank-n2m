"""Exact linear algebra over GF(2) (bitmask rows) and over GF(2^64).

GF(2^64) = GF(2)[x]/(f), f = x^64 + x^4 + x^3 + x + 1.  check_modulus() proves that f is
irreducible with Rabin's test, so every computation below is exact field arithmetic.
A random element s0 of GF(2^64) stands in for the generic colour s; see the report for
which inequalities between generic and specialised ranks are used.
"""

DEG = 64
MOD = (1 << 64) | 0b11011


def pmulmod(a, b, f=MOD, deg=DEG):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> deg & 1:
            a ^= f
    return r


def mul(a, b):
    return pmulmod(a, b)


def power(a, e):
    r = 1
    while e:
        if e & 1:
            r = mul(r, a)
        a = mul(a, a)
        e >>= 1
    return r


def inv(a):
    """Inverse by the extended Euclidean algorithm in GF(2)[x]."""
    if a == 0:
        raise ZeroDivisionError
    r0, r1, t0, t1 = MOD, a, 0, 1
    while r1:
        while r0 and r0.bit_length() >= r1.bit_length():
            sh = r0.bit_length() - r1.bit_length()
            r0 ^= r1 << sh
            t0 ^= t1 << sh
        r0, r1, t0, t1 = r1, r0, t1, t0
    assert r0 == 1
    return pmod(t0)


def pmod(a):
    while a.bit_length() > DEG:
        a ^= MOD << (a.bit_length() - DEG - 1)
    return a


def pgcd(a, b):
    while b:
        while a.bit_length() >= b.bit_length() and a:
            a ^= b << (a.bit_length() - b.bit_length())
        a, b = b, a
    return a


def check_modulus(f=MOD):
    """Rabin: f of degree 64 is irreducible iff x^(2^64) = x mod f and gcd(x^(2^32) - x, f) = 1."""
    x = 2
    y = x
    for i in range(DEG):
        y = pmulmod(y, y, f)
        if i == DEG // 2 - 1:
            half = y
    return y == x and pgcd(f, half ^ x) == 1


# ---------- GF(2^64) matrices: lists of lists of ints ----------

def rref(M, ncols):
    M = [list(r) for r in M]
    piv = []
    row = 0
    for c in range(ncols):
        p = next((i for i in range(row, len(M)) if M[i][c]), None)
        if p is None:
            continue
        M[row], M[p] = M[p], M[row]
        iv = inv(M[row][c])
        M[row] = [mul(iv, x) for x in M[row]]
        for i in range(len(M)):
            if i != row and M[i][c]:
                f = M[i][c]
                M[i] = [x ^ mul(f, y) for x, y in zip(M[i], M[row])]
        piv.append(c)
        row += 1
        if row == len(M):
            break
    return M[:row], piv


def rank(M, ncols):
    if not M:
        return 0
    return len(rref(M, ncols)[1])


def nullspace(M, ncols):
    R, piv = rref(M, ncols) if M else ([], [])
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        v = [0] * ncols
        v[f] = 1
        for r, p in zip(R, piv):
            v[p] = r[f]
        basis.append(v)
    return basis


# ---------- GF(2): rows as int bitmasks ----------

def rank2(rows):
    basis = {}
    for r in rows:
        while r:
            h = r.bit_length() - 1
            if h in basis:
                r ^= basis[h]
            else:
                basis[h] = r
                break
    return len(basis)


def nullspace2(rows, ncols):
    """Basis (bitmasks) of {x : popcount(r & x) even for all r}."""
    piv = {}
    for r in rows:
        for h, b in piv.items():
            if r >> h & 1:
                r ^= b
        if r:
            h = r.bit_length() - 1
            for k in list(piv):
                if piv[k] >> h & 1:
                    piv[k] ^= r
            piv[h] = r
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        v = 1 << f
        for h, b in piv.items():
            if b >> f & 1:
                v |= 1 << h
        basis.append(v)
    return basis
