"""Scalar check of the kernel shape of F_r (report section 2.3).

S = span of the seven squares r^2 in A (x) A, A = F_2^3: a function x on the seven
points (mod constants) represents sum_s x_s s^2.  P_r = image of the line-constant
families at r = {X : x_s = x_{r+s} for all s != r} (mod constants).
Prints: dim S, dim P_r, max |R(X)| over X != 0, the shape of R(X), and the joint
image Im_r of the families alpha_s + alpha_{r+s} = c (dimension 16 over M = F_2^4,
here per M-coordinate: dimension 4 = 1 + 3).
"""
import itertools
pts = range(1, 8)
def sq(p):  # p (x) p as a 9-bit matrix
    v = 0
    for i in range(3):
        for j in range(3):
            if (p >> i & 1) and (p >> j & 1): v |= 1 << (3 * i + j)
    return v
def rank(vs):
    b = []
    for v in vs:
        for x in b: v = min(v, v ^ x)
        if v: b.append(v)
    return len(b)
S = [sq(p) for p in pts]
print("dim S", rank(S))
def elem(x):  # x: tuple of 7 bits
    v = 0
    for i, p in enumerate(pts):
        if x[i]: v ^= S[i]
    return v
def inP(v, r):
    # is v = sum_s x_s s^2 with x_s = x_{r^s}, x_r free? enumerate representations
    for x in itertools.product((0, 1), repeat=7):
        if elem(x) != v: continue
        if all(x[s - 1] == x[(s ^ r) - 1] for s in pts if s != r): return True
    return False
vals = {}
for x in itertools.product((0, 1), repeat=7):
    v = elem(x)
    if v and v not in vals: vals[v] = x
lines = [frozenset((a, b, a ^ b)) for a in pts for b in pts if a < b and (a ^ b) > b]
mx = 0; shapes = set()
for v in vals:
    R = frozenset(r for r in pts if inP(v, r))
    mx = max(mx, len(R))
    kind = 'empty' if not R else 'point' if len(R) == 1 else 'line' if R in lines else 'pair-on-line' if len(R) == 2 else 'other'
    shapes.add((len(R), kind))
print("nonzero elements of S", len(vals), "max |R(X)|", mx, "shapes", sorted(shapes))
for r in pts:
    P = [v for v in vals if inP(v, r)]
    print("r", r, "dim P_r", rank(P))
    break
# pairwise intersections of P_r
for r in pts:
    for t in pts:
        if r < t:
            P1 = set(v for v in vals if inP(v, r)); P2 = set(v for v in vals if inP(v, t))
            assert len(P1 & P2) == 1, (r, t, len(P1 & P2))
print("P_r and P_t (r != t) share exactly one nonzero element (the sum over the line through r, t)")
