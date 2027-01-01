"""Finite tests for the two polynomial registers and the binary rank bounds."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from active import A, insert


def kernel(columns):
    pivots = {}
    relations = []
    for i, x in enumerate(columns):
        y = 1 << i
        while x:
            k = x.bit_length()
            if k not in pivots:
                pivots[k] = x, y
                break
            a, b = pivots[k]
            x ^= a
            y ^= b
        if not x:
            relations.append(y)
    return relations


def rank(columns):
    basis = {}
    for x in columns:
        insert(basis, x)
    return len(basis)


def through(P, target, d):
    # Does sum f_i P_i = g target have a solution of degree <= d with g != 0?
    # Each vector is a polynomial, packed in consecutive blocks of 'width' bits.
    width, v = target
    a = [x << (width*j) for j in range(d+1) for x in P]
    b = [v << (width*j) for j in range(d+1)]
    return rank(a+b) < rank(a) + len(b)


def spaces():
    # Generate every proper nonzero subspace of six bits exactly once, by RREF.
    for d in range(1, 6):
        for pivots in combinations(range(6), d):
            free = [(i, j) for i, p in enumerate(pivots)
                    for j in range(p) if j not in pivots]
            for bits in range(1 << len(free)):
                rows = [1 << p for p in pivots]
                for k, (i, j) in enumerate(free):
                    rows[i] |= (bits >> k & 1) << j
                yield rows


def tau():
    stats = Counter()
    for M in spaces():
        # Both outcomes have positive polynomial witnesses.
        dual = [sum((v >> i & 1) << j for j, v in enumerate(M)) for i in range(6)]
        rows = [a ^ (b << len(M)) for a, b in zip(dual, dual[3:])]
        dependent = rank(v << (j*len(M)) for j in range(3) for v in rows) < 9
        full = all(through(M, (3, 1 << i), 3) for i in range(3))
        assert dependent != full
        stats["full" if full else "low"] += 1
        points = [(v & 7, v >> 3, (v & 7) ^ (v >> 3)) for v in M]
        if full and all(any(row) for row in zip(*points)):
            cost = sum(rank(((p & v).bit_count() & 1) + 2*((p & (v >> 3)).bit_count() & 1)
                            for v in M) for p in A)
            stats["final"] += (30 + len(M) - cost >= 23)
    assert stats == {"full": 1955, "low": 868, "final": 189}, stats
    print("tau", sorted(stats.items()))


def phi():
    data = Path(__file__).resolve().parents[2] / "char2-allgemein/chatgpt-methodenpilot-hermite/phi-spaces.txt"
    stats = Counter()
    distinct = set()
    for line in data.read_text().splitlines():
        space = frozenset(map(int, line.split()))
        assert len(space) == 16 and max(space) < 512 and min(space) == 0
        distinct.add(space)
        B = {}
        for v in sorted(space):
            insert(B, v)
        assert len(B) == 4
        # Three cross product rows of length 12, degree 2.
        P = []
        for i in range(3):
            a, b = (i+1) % 3, (i+2) % 3
            P.append(sum((v >> (3*d+j) & 1) << (12*d+3*t+k)
                         for t,v in enumerate(B.values()) for d in range(3)
                         for j,k in ((a,b), (b,a))))
        cols = [sum((v >> (12*j+i) & 1) << (3*j+k)
                    for k,v in enumerate(P) for j in range(3)) for i in range(12)]
        assert all(through(cols, (3, 1 << k), 2) for k in range(3))
        for degree in (0, 1):
            # All polynomial right annihilators of this degree or less.
            ann = kernel(v << (3*j) for j in range(degree+1) for v in cols)
            stride = degree+2
            signatures = [sum((r >> (12*j+i) & 1) << (stride*k+j)
                              for k,r in enumerate(ann) for j in range(degree+1))
                          for i in range(12)]
            low = kernel(signatures)
            linear = kernel(signatures + [v << 1 for v in signatures])
            if not low and all(through(P, (12, w), 2) for w in linear):
                break
        else:
            raise AssertionError("no two-sided certificate")
        shifts = linear + [v << 12 for v in linear]
        overlap = 3 + rank(shifts) - rank(shifts + P)
        stats[degree, len(low), len(linear), overlap] += 1
    assert len(distinct) == sum(stats.values()) == 1890
    assert all(a == 0 and b == c and c in (1, 2) for _, a, b, c in stats)
    print("phi (dual degree, K0, K1, overlap)", sorted(stats.items()))


def bounds():
    for m in range(10, 16):
        # Direct DIM with s=0; compare to the parameterization by d+e.
        profiles = set()
        for g, d, e, h in product(range(m+1), repeat=4):
            n = m-5-g-2*d-2*e-h
            if 40-5*m+10*g+15*d+15*e+5*h or 2*g > d+e:
                continue
            if n >= 0 and (d or 6*n <= 2*m-1-g):
                profiles.add((g,d,e,h,n))
        assert profiles == {(0,d,t-d,m-8-3*t,3+t) for t in range((m-8)//3+1)
                            for d in range(t+1) if d or 6*(3+t) <= 2*m-1}
        print("DIM", m, sorted(profiles))
    # GF(4) = F2[z]/(z^2+z+1). J9, local cancellation and Frobenius twist.
    def mul(a,b):
        x = (a*(b&1)) ^ (2*a*(b>>1))
        return x ^ 7 if x & 4 else x
    assert mul(2,2) ^ 2 == 1
    valid = 0
    for p,q,x,y,z in product(range(4), repeat=5):
        if mul(p,x) == mul(q,y) and mul(p,y) == mul(q,z):
            assert mul(mul(p,p),x) == mul(mul(q,q),z)
            valid += 1
    assert any(mul(p,x) == mul(q,y) and mul(p,y) == mul(q,z) and mul(p,x) != mul(q,z)
               for p,q,x,y,z in product(range(4), repeat=5))
    print("J9 local equations", valid, "unsquared mutant rejected")
    print("J9 ranks", [(m,(7*m+1)//2) for m in (3,9,10)])


if __name__ == "__main__":
    assert __debug__
    bounds()
    tau()
    phi()
