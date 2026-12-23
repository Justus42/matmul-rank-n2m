"""Bl par.2.1: own orbit computation for the 61 keys under outer GL3(F2) x inner GL2(F2).

Own encoding of the action (explicit matrices, own canonical key); independent of orbits.py.
Table rows: 18-bit ints, bit 6a+g (outer row a, generator g; g=4,5 moving G0,G1).
Argument: directory with product-reps.txt (61 key representatives), product-orbits.txt (3 orbit
representatives used by global.cpp) and optionally all-rest.txt (48 keys left by all.cpp at 22 pairs).
"""
import itertools, sys

def entries(t):
    return [[t >> (6 * a + g) & 1 for g in range(6)] for a in range(3)]
def pack(M):
    return sum(M[a][g] << (6 * a + g) for a in range(3) for g in range(6))
def invertible(M):
    n = len(M)
    rows = [sum(M[i][j] << j for j in range(n)) for i in range(n)]
    basis = []
    for x in rows:
        for b in basis:
            x = min(x, x ^ b)
        if not x:
            return False
        basis.append(x)
    return True
GL3 = [M for M in (tuple(tuple(bits >> (3 * i + j) & 1 for j in range(3)) for i in range(3)) for bits in range(512)) if invertible(M)]
GL2 = [M for M in (tuple(tuple(bits >> (2 * i + j) & 1 for j in range(2)) for i in range(2)) for bits in range(16)) if invertible(M)]
assert len(GL3) == 168 and len(GL2) == 6

def act(rows, g, h):
    out = []
    for t in rows:
        E = entries(t)
        # outer: new row a' = sum_a g[a'][a] * row a
        F = [[sum(g[a2][a] * E[a][k] for a in range(3)) % 2 for k in range(6)] for a2 in range(3)]
        # inner: moving coefficient vector (c0,c1) -> (c0,c1) h
        for a in range(3):
            c0, c1 = F[a][4], F[a][5]
            F[a][4] = (c0 * h[0][0] + c1 * h[1][0]) % 2
            F[a][5] = (c0 * h[0][1] + c1 * h[1][1]) % 2
        out.append(pack(F))
    return out

def rref_set(vs):
    piv = {}
    for x in vs:
        for k in sorted(piv, reverse=True):
            if x >> k & 1:
                x ^= piv[k]
        if x:
            k = x.bit_length() - 1
            for kk in piv:
                if piv[kk] >> k & 1:
                    piv[kk] ^= x
            piv[k] = x
    return piv

def key_of(rows):
    # relation basis canonical on the moving projection (moving bits high)
    vecs = []
    for t in rows:
        E = entries(t)
        mv = sum(E[a][4 + j] << (2 * a + j) for a in range(3) for j in range(2))
        cs = sum(E[a][g] << (4 * a + g) for a in range(3) for g in range(4))
        vecs.append(mv << 12 | cs)
    piv = rref_set(vecs)
    assert len(piv) == 4 and all(k >= 12 for k in piv)
    R = [piv[k] for k in sorted(piv, reverse=True)]
    def col(gsel):
        c = 0
        for r, x in enumerate(R):
            for a in range(3):
                bit = (x >> (12 + 2 * a + gsel - 4) & 1) if gsel >= 4 else (x >> (4 * a + gsel) & 1)
                c |= bit << (4 * a + r)
        return c
    m4, m5 = col(4), col(5)
    span = rref_set([m4, m5] + [col(g) for g in range(4)])
    return (m4, m5, tuple(sorted(span.values())))

d = sys.argv[1]
reps61 = [list(map(int, l.split()[:4])) for l in open(d + "/product-reps.txt")]
reps3 = [list(map(int, l.split()[:4])) for l in open(d + "/product-orbits.txt")]
keys61 = {key_of(T): T for T in reps61}
assert len(keys61) == 61
left = set(keys61)
classes = []
for T in reps3:
    orb = {key_of(act(T, g, h)) for g in GL3 for h in GL2}
    hit = left & orb
    assert key_of(T) in hit
    classes.append((T, len(orb), hit))
    left -= hit
print("orbit sizes of all keys / members among the 61 / representative:")
for T, n, hit in classes:
    print("  ", n, len(hit), tuple(T))
print("keys of the 61 not reached by the three representatives:", len(left))
try:
    rest48 = {key_of(list(map(int, l.split()[:4]))) for l in open(d + "/all-rest.txt")}
    print("all.cpp 22-pair rest:", len(rest48), "keys; equal to third orbit:", rest48 == classes[2][2])
except FileNotFoundError:
    pass
