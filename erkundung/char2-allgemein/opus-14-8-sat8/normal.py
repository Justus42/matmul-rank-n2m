"""Binary pencils of the saturation spaces of dimension eight (report section 2).

A pencil T0 = <tau_1, tau_2> in A* (x) F2^5 is stored by its column space
M in F2^6: column i of the pair (tau_1, tau_2) is u_i | w_i << 3 with
u_i, w_i in A* (bit j = coefficient of the outer coordinate j).  GL5 on the
five generators leaves exactly M invariant, so the classes of T0 under
GL3 x GL5 x GL2 are the classes of M under GL3 (outer) x GL2 (pencil basis).

Filters (all necessary, report section 2.2):
  indep  tau_1, tau_2 independent;
  rank   generic rank three of the pencil (R(v) lies in T0 (x) F and has rank three);
  bstar  pure hull B* = 30 + dim M - sum_p dim(p^T M) >= 23.
For every surviving class: B* also directly as the span of the p (x) p (x) l,
dim of sum_p B_p, dim of the saturation Sat(B*), ranks of the pencil points.
Usage: normal.py [-fault=indep|rank|bstar]  (faults only for counter-checks)
"""
import itertools
import sys

FAULT = next((a[7:] for a in sys.argv[1:] if a.startswith("-fault=")), "")


def basis(vs):
    b = {}
    for x in vs:
        while x:
            i = x.bit_length() - 1
            if i in b:
                x ^= b[i]
            else:
                b[i] = x
                break
    return b


def rref(vs):
    b = basis(vs)
    keys = sorted(b, reverse=True)
    for i in keys:
        for j in keys:
            if j != i and (b[j] >> i & 1):
                b[j] ^= b[i]
    return tuple(sorted(b.values()))


def kernel(rows, n):
    b = basis(rows)
    out = []
    for i in range(n):
        if i in b:
            continue
        x = 1 << i
        for j in sorted(b):
            if dot(b[j], x):
                x |= 1 << j
        out.append(x)
    return out


def dot(a, b):
    return bin(a & b).count("1") & 1


GL3 = [c for c in itertools.product(range(1, 8), repeat=3) if len(basis(c)) == 3]
GL2 = [(1, 0, 0, 1), (0, 1, 1, 0), (1, 1, 0, 1), (1, 0, 1, 1), (0, 1, 1, 1), (1, 1, 1, 0)]


def ap3(g, a):
    r = 0
    for i in range(3):
        if a >> i & 1:
            r ^= g[i]
    return r


def act(g, h, m):
    u, w = ap3(g, m & 7), ap3(g, m >> 3)
    a, b, c, d = h
    return ((u if a else 0) ^ (w if b else 0)) | (((u if c else 0) ^ (w if d else 0)) << 3)


def orbit(M):
    return {rref([act(g, h, m) for m in M]) for g in GL3 for h in GL2}


# ---- generic rank over F2(t): evaluate at a root of z^7+z+1 (minors have degree <= 3)
def gmul(a, b):
    x = 0
    while b:
        if b & 1:
            x ^= a
        b >>= 1
        a <<= 1
        if a & 128:
            a ^= 0x83
    return x


def ginv(a):
    return next(b for b in range(1, 128) if gmul(a, b) == 1)


def rank_gf(rows, n):
    rows = [list(r) for r in rows]
    rk = 0
    for c in range(n):
        p = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[rk], rows[p] = rows[p], rows[rk]
        iv = ginv(rows[rk][c])
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = gmul(rows[i][c], iv)
                rows[i] = [x ^ gmul(f, y) for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def point_rank(M, s, t):  # rank of s*tau_1 + t*tau_2, s,t in GF(128)
    rows = [[(s if (m >> j & 1) else 0) ^ (t if (m >> (3 + j) & 1) else 0) for m in M] for j in range(3)]
    return rank_gf(rows, len(M))


def stats(M):
    indep = all(any((((m & 7) if al else 0) ^ ((m >> 3) if be else 0)) for m in M)
                for al, be in ((1, 0), (0, 1), (1, 1)))
    S = sum(len(basis([dot(p, m & 7) | (dot(p, m >> 3) << 1) for m in M])) for p in range(1, 8))
    return indep, point_rank(M, 1, 2), 30 + len(M) - S


def model(M):
    """X in 16 coordinates (bit 3i+j = (F_i x)_j, bit 15 = phi), c = 0."""
    cols = list(M) + [0] * (5 - len(M))
    return [sum(((m >> (3 * k + j)) & 1) << (3 * i + j) for i, m in enumerate(cols) for j in range(3))
            for k in range(2)]


def analyse(M):
    tau = model(M)
    X = kernel(tau, 16)
    assert len(X) == 14
    Bp = {}
    for p in range(1, 8):
        cand = []
        for l in range(32):
            x = sum((l >> i & 1) << (3 * i + j) for i in range(5) for j in range(3) if p >> j & 1)
            if not any(dot(t, x) for t in tau):
                cand.append(x)
        Bp[p] = list(basis(cand).values())
    sumB = len(basis([x for p in Bp for x in Bp[p]]))
    hull = len(basis([sum(x << (15 * a) for a in range(3) if p >> a & 1) for p in Bp for x in Bp[p]]))
    conds = []  # saturation: G a 3x16 matrix (bit 16r+c), n.G x = 0 for n in p^perp, x in B_p
    for p in range(1, 8):
        perp = list(basis([n for n in range(1, 8) if not dot(n, p)]).values())
        for x in Bp[p]:
            for n in perp:
                conds.append(sum(1 << (16 * r + c) for r in range(3) if n >> r & 1 for c in range(16) if x >> c & 1))
    sat = len(kernel(conds, 48)) - 6  # minus the six maps a (x) tau_k vanishing on X
    ranks = tuple(point_rank(M, s, t) for s, t in ((1, 0), (0, 1), (1, 1), (1, 2)))
    return hull, sumB, sat, ranks


if __name__ == "__main__":
    subs = set()
    for d in range(1, 6):
        for vs in itertools.combinations(range(1, 64), d):
            if len(basis(vs)) == d:
                subs.add(rref(vs))
    print("subspaces of F2^6 with dim 1..5:", len(subs))
    seen, classes = set(), []
    count = [0, 0, 0]
    for M in sorted(subs, key=lambda x: (len(x), x)):
        indep, rk, bstar = stats(M)
        if not indep and FAULT != "indep":
            continue
        count[0] += 1
        if rk < 3 and FAULT != "rank":
            continue
        count[1] += 1
        if bstar < 23 and FAULT != "bstar":
            continue
        count[2] += 1
        if M in seen:
            continue
        orb = orbit(M)
        seen |= orb
        classes.append((min(orb), len(orb), (len(M), rk, bstar)))
    print("independent", count[0], "generic rank 3", count[1], "B*>=23", count[2], "classes", len(classes))
    for M, size, (d, rk, bstar) in classes:
        hull, sumB, sat, ranks = analyse(M)
        print("class M=%s dimM=%d orbit=%d generic-rank=%d B*(formula)=%d B*(span)=%d dim(sum B_p)=%d dim Sat=%d "
              "ranks tau1,tau2,tau1+tau2,F4-point=%s" % (list(M), d, size, rk, bstar, hull, sumB, sat, ranks))
