"""Build the path space V of a lifted model (H2 (b)) and test it.  Standard library only.

Coordinates: X = F_2^14, bits 0, 1 = K (k1, k2), bit 2 + 4 i + j = e_i (x) f_j in A (x) M.
E = A (x) X = F_2^42, bit 14 i + t.  E^3 = F_2^126, colour c at offset 42 c.
Product space (A (+) A) (x) (X (+) X) = F_2^168: left index l in 0..5 ((p, q) bits),
right index k in 0..27 ((x, y) bits), bit 28 l + k.
Pi((p, q) (x) (x, y)) = (p (x) x, q (x) y, (p + q) (x) (x + y)).
"""
from gf2 import Basis, rank, kernel

P, Q, PQ = 1, 2, 3
K1, K2 = 1, 2


def am(R, a):
    """R (x) alpha in A (x) M, as X-bits"""
    v = 0
    for i in range(3):
        if R >> i & 1:
            for j in range(4):
                if a >> j & 1:
                    v |= 1 << (2 + 4 * i + j)
    return v


def xvec(kappa, R, a):
    return kappa | am(R, a)


def ten(R, x):
    """R (x) x in E = A (x) X"""
    v = 0
    for i in range(3):
        if R >> i & 1:
            v |= x << (14 * i)
    return v


def col(c, e):
    return e << (42 * c)


def path(p, q, x, y):
    return col(0, ten(p, x)) | col(1, ten(q, y)) | col(2, ten(p ^ q, x ^ y))


def lam(model, c, R, a):
    for aa, k in model["L"][c][R - 1]:
        if aa == a:
            return k
    raise KeyError((c, R, a))


def pure_set(model, c, R):
    if c == 0 and R in (P, Q):
        return model["H"][str(R)]
    return model["M"][c][R - 1]


def pure_vectors(model):
    """list of (c, R, x) with x in W_{R,c} spanning W_{R,c}"""
    out = []
    for c in range(3):
        for R in range(1, 8):
            for a in pure_set(model, c, R):
                out.append((c, R, xvec(lam(model, c, R, a), R, a)))
    out.append((1, PQ, K1))
    out.append((2, PQ, K2))
    return out


def defect_reps(model):
    """r0 at P and z0 at Q: an element of M_{R,0} \\ M'_{R,0} with its lambda"""
    reps = {}
    for R in (P, Q):
        H = set(model["H"][str(R)])
        a = min(x for x in model["M"][0][R - 1] if x not in H)
        reps[R] = xvec(lam(model, 0, R, a), R, a)
    return reps


def build_V(model):
    gens = [col(c, ten(R, x)) for c, R, x in pure_vectors(model)]
    B = Basis(gens)
    beta = [rank([col(c, ten(R, x)) for cc, R, x in pure_vectors(model) if cc == c]) for c in range(3)]
    reps = defect_reps(model)
    r0, z0 = reps[P], reps[Q]
    dgen = [col(0, ten(P, r0)) | col(2, ten(P, K2)),
            col(0, ten(P, r0)) | col(1, ten(P, K1)),
            col(0, ten(Q, z0)) | col(1, ten(Q, K1))]
    V = Basis(gens + dgen)
    return V, B, beta, dgen, r0, z0


def colour_dims(V):
    dims = []
    for c in range(3):
        dims.append(rank([(v >> (42 * c)) & ((1 << 42) - 1) for v in V.piv.values()]))
    return dims


def f_of(V, U):
    """dim V cap (A (x) U)^3 for a subspace U of X given by a list of generators"""
    gens = []
    for c in range(3):
        for i in range(3):
            for u in U:
                gens.append(col(c, ten(1 << i, u)))
    W = Basis(gens)
    return len(V) + len(W) - len(Basis(list(V.piv.values()) + list(W.piv.values())))


def rank_one_span(V):
    """dim of the span of all rank-one tensors (p, q) (x) (x, y) in R = Pi^{-1}(V),
    together with the spaces Y_A per left matrix."""
    span = Basis()
    Ys = {}
    for pq in range(1, 64):
        p, q = pq & 7, pq >> 3
        imgs = []
        for k in range(28):
            x = (1 << k) if k < 14 else 0
            y = (1 << (k - 14)) if k >= 14 else 0
            imgs.append(V.reduce(path(p, q, x, y)))
        ker = kernel(imgs, 28)
        Ys[pq] = ker
        left = [(p >> i) & 1 for i in range(3)] + [(q >> i) & 1 for i in range(3)]
        for xy in ker:
            t = 0
            for l in range(6):
                if left[l]:
                    t |= xy << (28 * l)
            span.add(t)
    return len(span), Ys, span


def tau_space():
    """kernel of Pi on the product space (dimension 42)"""
    imgs = []
    for l in range(6):
        for k in range(28):
            p = 1 << l if l < 3 else 0
            q = 1 << (l - 3) if l >= 3 else 0
            x = (1 << k) if k < 14 else 0
            y = (1 << (k - 14)) if k >= 14 else 0
            imgs.append(path(p, q, x, y))
    return kernel(imgs, 168)
