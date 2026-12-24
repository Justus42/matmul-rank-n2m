"""Independent re-check of the pure sextet register (m = 15, k_H = 15).

Reads survivor lines written by sext15 ("B* c fi p... | t0 t1 t2 | planes P",
optionally prefixed by "R <count>" for sampled rejected models) and recomputes,
with code that shares nothing with sext15.cpp:
  * B* = 36 - sum_p rk T(p) + rk span T(p)
  * det M(v) != 0 by evaluation in GF(2^8) (not by polynomial expansion)
  * dim(target span cap universal product span) (45 iff full), where the
    unknowns b0, b1 are parametrised on a basis of X' = ker T (not imposed as
    equations), the span is built from all products A (x) B
  * the u = 2 plane set.
Exit code 0 iff every line agrees.
"""
import sys

def rank_and_reduce(vectors):
    basis = {}
    for v in vectors:
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                break
    return basis

def in_span(basis, v):
    while v:
        h = v.bit_length() - 1
        if h not in basis:
            return False
        v ^= basis[h]
    return True

def nullspace(rows, n):
    """Solutions x in GF(2)^n with <row, x> = 0 for all rows (rows as ints)."""
    piv = []  # list of (col, row) in reduced echelon form
    rows = [r for r in rows if r]
    m = []
    for r in rows:
        for c, pr in m:
            if r >> c & 1:
                r ^= pr
        if r:
            c = (r & -r).bit_length() - 1
            m = [(c2, (pr ^ r) if pr >> c & 1 else pr) for c2, pr in m]
            m.append((c, r))
    pivcols = {c for c, _ in m}
    sols = []
    for f in range(n):
        if f in pivcols:
            continue
        x = 1 << f
        for c, r in m:
            if r >> f & 1:
                x |= 1 << c
        sols.append(x)
    return sols

def cross(a, b):
    a0, a1, a2 = a & 1, a >> 1 & 1, a >> 2 & 1
    b0, b1, b2 = b & 1, b >> 1 & 1, b >> 2 & 1
    return (a1 & b2 ^ a2 & b1) | (a2 & b0 ^ a0 & b2) << 1 | (a0 & b1 ^ a1 & b0) << 2

def col(x, g):
    return sum(((x >> (6 * i + g)) & 1) << i for i in range(3))

# GF(2^8) with x^8+x^4+x^3+x+1
def gmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 0x100:
            a ^= 0x11B
    return r

def qeval(p, z):  # quadric p at v = (1, z): bit0 -> 1, bit1 -> z, bit2 -> z^2
    return (p & 1) ^ (gmul(z, 1) if p & 2 else 0) ^ (gmul(z, z) if p & 4 else 0)

def det_nonzero(T, c, ps):
    for z in range(256):
        M = [[0] * 3 for _ in range(3)]
        for i in range(3):
            for k in range(3):
                s = 0
                for j, p in enumerate(ps):
                    if T[k] >> (6 * i + c + j) & 1:
                        s ^= qeval(p, z)
                M[i][k] = s
        d = (gmul(M[0][0], gmul(M[1][1], M[2][2]) ^ gmul(M[1][2], M[2][1]))
             ^ gmul(M[0][1], gmul(M[1][0], M[2][2]) ^ gmul(M[1][2], M[2][0]))
             ^ gmul(M[0][2], gmul(M[1][0], M[2][1]) ^ gmul(M[1][1], M[2][0])))
        if d:
            return True
    return False  # degree <= 6 < 256 evaluation points: identically zero

def bstar(T):
    tot = 0
    allv = []
    for p in range(1, 8):
        vs = []
        for t in T:
            z = 0
            for i in range(3):
                if p >> i & 1:
                    z ^= (t >> (6 * i)) & 63
            vs.append(z)
        allv += vs
        tot += len(rank_and_reduce(vs))
    return 36 - tot + len(rank_and_reduce(allv))

def tensor(A, B):  # A: (a0, a1) 3-bit each, B: (b0, b1) 18-bit each -> 216-bit int
    r = 0
    for j, a in enumerate(A):
        for i in range(3):
            if a >> i & 1:
                for jj, b in enumerate(B):
                    r ^= b << ((j * 3 + i) * 36 + jj * 18)
    return r

def targets_in_span(T, c, ps, plane, chi0=False):
    X = nullspace(T, 18)
    assert len(X) == 15
    pfull = [0] * c + list(ps)
    span = {}
    nb = 15
    for a0 in range(8):
        for a1 in range(8):
            if a0 == 0 and a1 == 0:
                continue
            N = cross(a0, a1)
            # variables: coefficients s (15) of b0, r (15) of b1 on basis X, plus chi
            rows = []
            for g in range(6):
                cols0 = [col(x, g) for x in X]
                for m in range(3):
                    for l in range(3):
                        row = 0
                        for q in range(nb):
                            y = cols0[q]
                            # b0 basis vector q -> y0 = y, y1 = 0 ; b1 basis vector q -> y1 = y
                            w0 = [0, cross(a0, y), cross(a1, y)]      # contribution of y0
                            w1 = [cross(a0, y), cross(a1, y), 0]      # contribution of y1
                            if w0[m] >> l & 1:
                                row |= 1 << q
                            if w1[m] >> l & 1:
                                row |= 1 << (nb + q)
                        if (pfull[g] >> m & 1) and (N >> l & 1):
                            row |= 1 << (2 * nb)
                        rows.append(row)
            if chi0 or (plane and N and bin(N & plane).count("1") % 2):
                rows.append(1 << (2 * nb))
            for sol in nullspace(rows, 2 * nb + 1):
                b0 = b1 = 0
                for q in range(nb):
                    if sol >> q & 1:
                        b0 ^= X[q]
                    if sol >> (nb + q) & 1:
                        b1 ^= X[q]
                if b0 or b1:
                    v = tensor((a0, a1), (b0, b1))
                    while v:
                        h = v.bit_length() - 1
                        if h in span:
                            v ^= span[h]
                        else:
                            span[h] = v
                            break
    tg = []
    for p in range(3):
        for y in X:
            tg.append(tensor((1 << p, 0), (y, 0)) ^ tensor((0, 1 << p), (0, y)))
    if not chi0:
        # dim(target span cap product span), computed as rk(tg) + rk(span) - rk(span + tg)
        both = dict(span)
        for t in tg:
            while t:
                h = t.bit_length() - 1
                if h in both:
                    t ^= both[h]
                else:
                    both[h] = t
                    break
        return len(rank_and_reduce(tg)) + len(span) - len(both)
    if chi0:
        # dim (span targets  cap  universal Y span)
        rt = len(rank_and_reduce(tg))
        both = dict(span)
        for t in tg:
            while t:
                h = t.bit_length() - 1
                if h in both:
                    t ^= both[h]
                else:
                    both[h] = t
                    break
        return rt + len(span) - len(both)

def rank_one_lines(T, c):
    """Lines j such that V contains a transporter with nonzero moving part and image in <e_j>:
    label vector lam with e_i^* (x) lam in T for both i != j."""
    tb = rank_and_reduce(list(T))
    res = set()
    for lam in range(1, 64):
        if lam >> c == 0:
            continue
        for j in range(3):
            if all(in_span(tb, lam << (6 * i)) for i in range(3) if i != j):
                res.add(j)
    return res

def main():
    bad = 0
    n = 0
    stats = {}
    ystats = {}
    for line in open(sys.argv[1]):
        line = line.strip()
        if not line:
            continue
        rej = None
        if line.startswith("R "):
            _, rc, line = line.split(" ", 2)
            rej = int(rc)
        head, ts, pl = [s.strip() for s in line.split("|")]
        h = head.split()
        B, c = int(h[0]), int(h[1])
        ps = [int(x) for x in h[3:]]
        T = [int(x) for x in ts.split()]
        n += 1
        ok = bstar(T) == B and det_nonzero(T, c, ps)
        cnt = targets_in_span(T, c, ps, 0)
        if rej is None:
            ok = ok and cnt == 45
            planes = sum(1 << nn for nn in range(1, 8) if targets_in_span(T, c, ps, nn) == 45)
            ok = ok and planes == int(pl.split()[1])
            # structural observation: u = 2 survivors are exactly those with a moving
            # rank-one transporter, and its line e_j fixes the plane N_j = 0
            r1 = rank_one_lines(T, c)
            want = sum(1 << (1 << j) for j in r1)
            ok = ok and planes == want
            # Y part: necessary dim(targets cap universal Y span) >= 29 - D >= 27
            yd = targets_in_span(T, c, ps, 0, chi0=True)
            ok = ok and yd >= 27
            ystats[(B, yd)] = ystats.get((B, yd), 0) + 1
            stats[(B, c, len(r1) > 0)] = stats.get((B, c, len(r1) > 0), 0) + 1
        else:
            ok = ok and cnt == rej and cnt < 45
        if not ok:
            bad += 1
            print("MISMATCH", line, "count", cnt)
    for k in sorted(stats):
        print("survivors B*=%d c=%d moving-rank-one=%s: %d" % (k[0], k[1], k[2], stats[k]))
    for k in sorted(ystats):
        print("survivors B*=%d dim(targets cap Y_univ)=%d: %d" % (k[0], k[1], ystats[k]))
    print("checked", n, "mismatches", bad)
    sys.exit(1 if bad or n == 0 else 0)

if __name__ == "__main__":
    main()
