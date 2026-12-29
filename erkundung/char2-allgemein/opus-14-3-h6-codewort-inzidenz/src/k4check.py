"""Independent check of the raw K4 test on M rows (second formulation).

Reads class lines 'C ... types=pq,pq,...' from a support listing.
K4 on the M rows fails iff there are x_{c,P} in A (one per hit group) with
n_i(x_{0,p_i}) = n_i(x_{1,q_i}) = n_i(x_{2,r_i}) for every member i and a
non-zero kappa coefficient of x0(x)a_i + x1(x)b_i + x2(x)(a_i+b_i) modulo the
pure tensors of i, for some i.  (Derivation in the report, section 2.5.)
Usage: python3 -I k4check.py listing  -> prints the classes that pass.
"""
import sys
from itertools import product

def dot(a, b):
    return bin(a & b).count('1') & 1

def normal(p, q):
    for n in range(1, 8):
        if dot(n, p) == 0 and dot(n, q) == 0:
            return n

def rank(rows):
    rows = [r for r in rows if r]
    piv = {}
    for r in rows:
        while r:
            h = r.bit_length() - 1
            if h in piv:
                r ^= piv[h]
            else:
                piv[h] = r
                break
    return len(piv), piv

def reduce(piv, r):
    while r:
        h = r.bit_length() - 1
        if h in piv:
            r ^= piv[h]
        else:
            return r
    return 0

def kappa_functional(p, q):
    """Return f(x0,x1,x2) -> bit: kappa coefficient of
    x0(x)a + x1(x)b + x2(x)(a+b) in (A(x)<a,b>)/<p(x)a, q(x)b, r(x)(a+b)>,
    in the basis {kappa = q(x)a, z(x)a, z(x)b} of the quotient."""
    r = p ^ q
    def t(x, f):  # x in A, f in {1:a,2:b,3:a+b}; 6-bit vector index k*2+{0,1}
        v = 0
        for k in range(3):
            if x >> k & 1:
                if f & 1: v ^= 1 << (2 * k)
                if f & 2: v ^= 1 << (2 * k + 1)
        return v
    z = next(x for x in range(1, 8) if x not in (p, q, r))
    pure = [t(p, 1), t(q, 2), t(r, 3)]
    basis = pure + [t(q, 1), t(z, 1), t(z, 2)]
    assert rank(basis)[0] == 6
    table = {}
    for x0, x1, x2 in product(range(8), repeat=3):
        v = t(x0, 1) ^ t(x1, 2) ^ t(x2, 3)
        # solve v = sum c_j basis_j
        for mask in range(64):
            w = 0
            for j in range(6):
                if mask >> j & 1:
                    w ^= basis[j]
            if w == v:
                table[(x0, x1, x2)] = mask >> 3 & 1
                break
    return table

def k4_passes(types):
    groups = {}
    mem = []
    for (p, q) in types:
        g = ((0, p), (1, q), (2, p ^ q))
        mem.append((p, q, g))
        for x in g:
            groups.setdefault(x, len(groups))
    G = len(groups)
    nvar = 3 * G
    eqs = []
    for (p, q, g) in mem:
        n = normal(p, q)
        for c in (1, 2):
            e = 0
            for gg in (g[0], g[c]):
                base = 3 * groups[gg]
                for k in range(3):
                    if n >> k & 1:
                        e ^= 1 << (base + k)
            eqs.append(e)
    _, piv = rank(eqs)
    # solution space: brute force over free variables via kernel basis
    pivcols = set()
    # compute kernel basis of eqs (as linear functionals on nvar bits)
    # Gaussian elimination to RREF
    rows = list(piv.values())
    rref = []
    for r in sorted(rows, reverse=True):
        for i, s in enumerate(rref):
            if r >> (s.bit_length() - 1) & 1:
                r ^= s
        if r:
            h = r.bit_length() - 1
            rref = [s ^ r if s >> h & 1 else s for s in rref]
            rref.append(r)
    lead = {s.bit_length() - 1: s for s in rref}
    free = [v for v in range(nvar) if v not in lead]
    kernel = []
    for fv in free:
        x = 1 << fv
        for h, s in lead.items():
            if (s & ~(1 << h)) >> fv & 1:
                x |= 1 << h
        kernel.append(x)
    for x in kernel:
        for e in eqs:
            assert bin(e & x).count('1') % 2 == 0
    tables = {}
    for (p, q, g) in mem:
        if (p, q) not in tables:
            tables[(p, q)] = kappa_functional(p, q)
        tab = tables[(p, q)]
        # kappa coefficient is linear in x; test on kernel basis
        for x in kernel:
            xs = [(x >> (3 * groups[gg])) & 7 for gg in g]
            if tab[tuple(xs)]:
                return False
    return True

def main():
    n = 0
    for line in open(sys.argv[1]):
        if not line.startswith('C '):
            continue
        ts = line.split('types=')[1].strip().split(',')
        types = [(int(s[0]), int(s[1])) for s in ts]
        if k4_passes(types):
            n += 1
            print(line.strip())
    print('pass', n)

main()
