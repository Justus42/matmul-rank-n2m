#!/usr/bin/env python3
"""Local checks for the report opus-moonshot-c12.md (Python 3.10+, stdlib only).

A place on Omega has a binary left matrix alpha (3x2, rank 2) and, for a fixed
map T in the space D, a 3x2 matrix M = T o beta^T J_2.  The raw error is the
binary quadratic vector form G(v) = (alpha v) x (M v), v = (s, t).
Fields: GF(2) and, as a control, GF(4) = {0,1,w,w^2} coded 0..3.
"""
from itertools import product

# ---------- field arithmetic ----------
def gf4_mul(a, b):
    if a == 0 or b == 0:
        return 0
    log = {1: 0, 2: 1, 3: 2}
    exp = [1, 2, 3]
    return exp[(log[a] + log[b]) % 3]

class Field:
    def __init__(self, q):
        self.q = q
        self.els = list(range(q))
    def add(self, a, b):
        return a ^ b
    def mul(self, a, b):
        return (a & b) if self.q == 2 else gf4_mul(a, b)

def cross(F, x, y):
    return (F.add(F.mul(x[1], y[2]), F.mul(x[2], y[1])),
            F.add(F.mul(x[2], y[0]), F.mul(x[0], y[2])),
            F.add(F.mul(x[0], y[1]), F.mul(x[1], y[0])))

def vadd(F, x, y):
    return tuple(F.add(a, b) for a, b in zip(x, y))

def G_of(F, alpha, M):
    """(alpha v) x (M v) as coefficient triple (s^2, st, t^2) of 3-vectors."""
    a0, a1 = alpha
    m0, m1 = M
    return (cross(F, a0, m0),
            vadd(F, cross(F, a0, m1), cross(F, a1, m0)),
            cross(F, a1, m1))

def rank2(F, u, v):
    return cross(F, u, v) != (0, 0, 0)

def frames(F):
    vecs = [v for v in product(F.els, repeat=3)]
    return [(u, v) for u in vecs for v in vecs if rank2(F, u, v)]

def mats(F):
    vecs = [v for v in product(F.els, repeat=3)]
    return [(u, v) for u in vecs for v in vecs]

def is_zero(G):
    return all(c == (0, 0, 0) for c in G)

def scal(F, c, M):
    return tuple(tuple(F.mul(c, x) for x in col) for col in M)

# ---------- (a) G == 0 iff M = c * alpha ----------
def check_a(q, sample_frames=None):
    F = Field(q)
    fr = frames(F)
    if sample_frames:
        fr = fr[::sample_frames]
    ms = mats(F)
    bad = 0
    for alpha in fr:
        sols = {M for M in ms if is_zero(G_of(F, alpha, M))}
        expect = {scal(F, c, alpha) for c in F.els}
        if sols != expect:
            bad += 1
    print(f"(a) q={q}: frames tested {len(fr)}, "
          f"frames where {{M : G==0}} != {{c*alpha}}: {bad}")
    return bad == 0

# ---------- (b) G in F2[v]_2 * N  iff  M = alpha X ----------
def check_b():
    F = Field(2)
    fr = frames(F)
    ms = mats(F)
    bad = 0
    surj_bad = 0
    for alpha in fr:
        N = cross(F, alpha[0], alpha[1])
        def parallel_N(x):
            return x == (0, 0, 0) or x == N
        sols = {M for M in ms if all(parallel_N(c) for c in G_of(F, alpha, M))}
        # M = alpha X, X in gl_2(F2)
        expect = set()
        quads = set()
        for X in product(F.els, repeat=4):
            x00, x01, x10, x11 = X
            col0 = vadd(F, scal(F, x00, (alpha[0],))[0], scal(F, x10, (alpha[1],))[0])
            col1 = vadd(F, scal(F, x01, (alpha[0],))[0], scal(F, x11, (alpha[1],))[0])
            M = (col0, col1)
            expect.add(M)
            G = G_of(F, alpha, M)
            # G = g(v) N with g = omega(v, X v)
            g = tuple(1 if c == N else 0 for c in G)
            omega = (x10, x00 ^ x11, x01)  # s^2, st, t^2
            if g != omega:
                surj_bad += 1
            quads.add(g)
        if sols != expect or len(quads) != 8:
            bad += 1
    print(f"(b) q=2: frames {len(fr)}, mismatches {{M: G || N}} vs alpha*gl2: {bad}, "
          f"omega formula mismatches: {surj_bad}")
    return bad == 0 and surj_bad == 0

# ---------- (c) e = 1: primitive linear V with (alpha v).V(v) == 0 ----------
def lin_forms_prop(F, x, y):
    """entries l_k = x_k s + y_k t; primitive iff the l_k span >= 2 dims."""
    pairs = [(x[k], y[k]) for k in range(3)]
    nz = [p for p in pairs if p != (0, 0)]
    if not nz:
        return False
    p0 = nz[0]
    for p in nz[1:]:
        if F.add(F.mul(p0[0], p[1]), F.mul(p0[1], p[0])) != 0:
            return True
    return False

def dot(F, x, y):
    r = 0
    for a, b in zip(x, y):
        r = F.add(r, F.mul(a, b))
    return r

def check_c():
    F = Field(2)
    fr = frames(F)
    ms = mats(F)
    vecs = list(product(F.els, repeat=3))
    stats = {}
    for alpha in fr:
        a0, a1 = alpha
        Vs = []
        for x in vecs:
            for y in vecs:
                if not lin_forms_prop(F, x, y):
                    continue
                # (a0 s + a1 t).(x s + y t) = s^2 a0.x + st(a0.y + a1.x) + t^2 a1.y
                if dot(F, a0, x) == 0 and dot(F, a1, y) == 0 and \
                   F.add(dot(F, a0, y), dot(F, a1, x)) == 0:
                    Vs.append((x, y))
        # which V occur as primitive part of some G = l(v) V(v), l linear != 0
        occurring = set()
        for M in ms:
            G = G_of(F, alpha, M)
            if is_zero(G):
                continue
            for (x, y) in Vs:
                for l in [(1, 0), (0, 1), (1, 1)]:
                    # l(v) V(v) = (l0 s + l1 t)(x s + y t)
                    c2 = scal(F, l[0], (x,))[0]
                    c1 = vadd(F, scal(F, l[0], (y,))[0], scal(F, l[1], (x,))[0])
                    c0 = scal(F, l[1], (y,))[0]
                    if G == (c2, c1, c0):
                        occurring.add((x, y))
        key = (len(Vs), len(occurring))
        stats[key] = stats.get(key, 0) + 1
    print(f"(c) q=2, e=1: per frame (#primitive linear V with (alpha v).V==0, "
          f"#V occurring as primitive part of some G): {stats}")
    return True

if __name__ == "__main__":
    ok = check_a(2)
    ok &= check_a(4, sample_frames=None)
    ok &= check_b()
    ok &= check_c()
    print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
