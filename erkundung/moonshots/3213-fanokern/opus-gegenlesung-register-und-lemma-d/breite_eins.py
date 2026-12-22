#!/usr/bin/env python3
"""Independent rebuild of the width-1 exclusion of D3 §5 (one.py).

Claim under test: no path space V of an optimal decomposition of <3,2,1> over
F_2 (rank 6) contains a nonzero Y triple, i.e. three paths of Y type at one
point P, one for each null colour, whose shared colour components a, b, c
give (a,b,0), (a,0,c), (0,b,c), all three nonzero.

Method (different from one.py, which runs over bases of B (x) C with dual A):
  * products A (x) B live in F_2^{3x2} (x) F_2^{2x1} = F_2^12;
  * tau(E) is the kernel of the path map Pi (Fable W1); a span R of six
    independent rank-one products is the span of a decomposition iff
    tau(E) <= R (Brent: all tau_N lie in R; conversely the slices of the
    tensor then lie in R and the third factors are determined);
  * so we run over all 3-dim subspaces Q of F_2^12 / tau(E) that are spanned
    by images of rank-one products, take R = preimage, keep R if the
    rank-one products inside R span R, and set V = Pi(R).
Pi is written from Fable's definitions with J = [[0,1],[1,0]]:
  l_c = A v_c,  rho_c = B^T J v_c,  v_1 = e_1, v_2 = e_2, v_3 = e_1 + e_2.

Python 3 standard library only.
"""
from itertools import product, combinations

def rank(vs):
    basis = []
    for v in vs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)

def span(vs):
    s = {0}
    for v in vs:
        s |= {x ^ v for x in s}
    return frozenset(s)

# A: 3x2 matrix as dict; encode A as 6 bits A[i][k] at bit 2*i+k
def A_bits(A): return sum(A[i][k] << (2 * i + k) for i in range(3) for k in range(2))
def mats():
    for bits in range(1, 64):
        yield [[(bits >> (2 * i + k)) & 1 for k in range(2)] for i in range(3)]

Bs = [(1, 0), (0, 1), (1, 1)]          # B in F_2^{2x1}, nonzero
vcols = [(1, 0), (0, 1), (1, 1)]       # v_1, v_2, v_3
Jm = [[0, 1], [1, 0]]

def tensor(A, B):
    # product A (x) B in F_2^12, index (i,k) of A times index l of B
    return sum((A[i][k] & B[l]) << (4 * i + 2 * k + l)
               for i in range(3) for k in range(2) for l in range(2))

def path(A, B):
    # three colours, each a vector in F_2^3 (x) F_2^1 = F_2^3, packed as 9 bits
    out = 0
    for c, v in enumerate(vcols):
        l = [(A[i][0] & v[0]) ^ (A[i][1] & v[1]) for i in range(3)]
        Jv = (Jm[0][0] & v[0] ^ Jm[0][1] & v[1], Jm[1][0] & v[0] ^ Jm[1][1] & v[1])
        rho = (B[0] & Jv[0]) ^ (B[1] & Jv[1])
        out |= sum((l[i] & rho) << i for i in range(3)) << (3 * c)
    return out

prods = [(A, B, tensor(A, B), path(A, B)) for A in mats() for B in Bs]
assert len(prods) == 189

# tau(E): kernel of Pi on span of all products. Compute Pi as a linear map on
# F_2^12 via unit tensors e_(i,k) (x) e_l and take its kernel.
def pi_lin(t):
    out = 0
    for i, k, l in product(range(3), range(2), range(2)):
        if t >> (4 * i + 2 * k + l) & 1:
            A = [[1 if (ii, kk) == (i, k) else 0 for kk in range(2)] for ii in range(3)]
            B = [1 if ll == l else 0 for ll in range(2)]
            out ^= path(A, B)
    return out
for A, B, t, p in prods:
    assert pi_lin(t) == p        # Pi is linear and agrees on products
tau = [t for t in range(1 << 12) if t and pi_lin(t) == 0]
tau_span = span(tau)
assert len(tau_span) == 8        # dim tau(E) = 3m = 3

# a complement map: reduce modulo tau
tb = []
for t in sorted(tau_span):
    if t and rank(tb + [t]) > len(tb):
        tb.append(t)
def red(x):
    # canonical representative of x + tau(E)
    return min(x ^ s for s in tau_span)

imgs = sorted({red(t) for _, _, t, _ in prods if red(t)})
seenQ = set(); Vs = set(); Rs = 0
for a, b, c in combinations(imgs, 3):
    Q = span([a, b, c])
    if len(Q) != 8 or Q in seenQ:
        continue
    seenQ.add(Q)
    inside = [t for _, _, t, _ in prods if red(t) in Q]
    if rank(inside) != 6:
        continue
    Rs += 1
    V = span(p for _, _, t, p in prods if red(t) in Q)
    assert len(V) == 8           # dim V = r - 3m = 3
    Vs.add(V)
print('3-dim quotient subspaces spanned by product images:', len(seenQ))
print('product spans of optimal decompositions:', Rs)
print('distinct path spaces V:', len(Vs))

# Y triple test: at point P, shared colour components a = P*x (colour 0),
# b = P*y (colour 1), c = P*z (colour 2)
def chan(c, P): return P << (3 * c)
bad = 0
for V in Vs:
    for P in range(1, 8):
        for x, y, z in product(range(2), repeat=3):
            a, b, c = chan(0, P) * x, chan(1, P) * y, chan(2, P) * z
            trip = [a ^ b, a ^ c, b ^ c]
            if all(trip) and all(t in V for t in trip):
                bad += 1
print('spaces with a nonzero Y triple:', bad)

# cross-check of the pure structure reported by one.py ("pure rank 3, 339")
pure = {chan(c, P) for c in range(3) for P in range(1, 8)}
hist = {}
for V in Vs:
    k = rank([v for v in V if v in pure])
    hist[k] = hist.get(k, 0) + 1
print('pure rank of V -> number of spaces:', sorted(hist.items()))

# positive control: the test does flag a space that contains a Y triple
P = 5
art = span([chan(0, P) ^ chan(1, P), chan(0, P) ^ chan(2, P), chan(0, 3)])
flag = any(all(t in art for t in [chan(0, P) * x ^ chan(1, P) * y,
                                    chan(0, P) * x ^ chan(2, P) * z,
                                    chan(1, P) * y ^ chan(2, P) * z])
           and x and y and z for x, y, z in product(range(2), repeat=3))
print('positive control flagged:', flag)
# how many V meet the weaker condition: two of the three Y paths present
two = sum(1 for V in Vs if any(sum((chan(0, P) ^ chan(1, P)) in V for _ in [0]) +
                                 ((chan(0, P) ^ chan(2, P)) in V) +
                                 ((chan(1, P) ^ chan(2, P)) in V) >= 2 for P in range(1, 8)))
print('spaces containing two of the three canonical Y paths at one point:', two)
