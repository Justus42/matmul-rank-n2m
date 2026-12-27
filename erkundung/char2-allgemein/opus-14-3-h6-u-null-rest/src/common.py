# common helpers: F2^3 points 1..7, GL3, colour perms
from itertools import permutations, product, combinations
PTS = list(range(1, 8))
def mat_apply(M, v):  # M: tuple of images of basis 1,2,4
    r = 0
    for j in range(3):
        if v >> j & 1: r ^= M[j]
    return r
GL = []
for a in PTS:
    for b in PTS:
        if b == a: continue
        for c in PTS:
            if c in (a, b, a ^ b): continue
            GL.append((a, b, c))
assert len(GL) == 168
OTYPES = [(p, q) for p in PTS for q in PTS if p != q]  # oriented lines, colour0=p colour1=q colour2=p^q
TIDX = {t: i for i, t in enumerate(OTYPES)}
def pts3(t):
    p, q = t
    return (p, q, p ^ q)
def from3(l):
    return (l[0], l[1])
CPERMS = list(permutations(range(3)))
def transform(t, M, s):
    l = pts3(t)
    l2 = [mat_apply(M, x) for x in l]
    # new colour c gets old colour s[c]
    return from3(tuple(l2[s[c]] for c in range(3)))
TR = [[TIDX[transform(t, M, s)] for t in OTYPES] for M in GL for s in CPERMS]
def line_of(t):
    return frozenset(pts3(t))
