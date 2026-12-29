"""Normal-quotient relaxation with arbitrary reference products (Y or Omega).

Independent re-implementation of the closure C of the normal report, generalised
from two Y references to any list of reference products given by their left pair
(p, q) in A = F_2^3 (points as 3-bit integers, 0 allowed in a Y reference).

  Y reference at point P with null colour 0, 1, 2:   (0, P), (P, 0), (P, P)
  Omega reference on the line <p, q>:                (p, q), p != q, both nonzero

Under the normal n the contracted left pair is (n(p), n(q)); the reference is
visible iff this pair is nonzero.  The contracted path of a product with left
pair (a, b) and right pair (x, y) is (a x, b y, (a+b)(x+y)), its output value
psi is b (x+y).  Keys are (p, q, t): an ordered frame p != q and a label t,
a nonzero bit vector over the references.

Standard library only.
"""
from functools import lru_cache, reduce
from itertools import product

PTS = range(1, 8)

# Switches for deliberately falsified variants (counter-checks only).
FALSIFY = {'free_refs': (), 'noblock': False}


def dot(a, b):
    return (a & b).bit_count() & 1


def rank(vs):
    piv = {}
    for v in vs:
        while v:
            k = v.bit_length() - 1
            if k in piv:
                v ^= piv[k]
            else:
                piv[k] = v
                break
    return len(piv)


def basis(vs):
    piv = {}
    for v in vs:
        while v:
            k = v.bit_length() - 1
            if k in piv:
                v ^= piv[k]
            else:
                piv[k] = v
                break
    return tuple(piv[k] for k in sorted(piv))


def rref(vs):
    b = list(basis(vs))
    b.sort(key=lambda v: -v.bit_length())
    for i in range(len(b)):
        k = b[i].bit_length() - 1
        for j in range(len(b)):
            if j != i and b[j] >> k & 1:
                b[j] ^= b[i]
    return tuple(sorted(b))


def inds(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length() - 1
        mask ^= b


def ref_Y(P, c):
    return ((0, P), (P, 0), (P, P))[c]


def ref_O(p, q):
    assert p and q and p != q
    return (p, q)


def visible(n, ref):
    return dot(n, ref[0]) or dot(n, ref[1])


def i_n(n, refs):
    """Local bound of the generalised Satz N: number of references visible at n."""
    return sum(1 for r in refs if visible(n, r))


def path(a, b, x, y):
    return (x if a else 0, y if b else 0, (x ^ y) if a ^ b else 0)


def psi(a, b, x, y):
    return (x ^ y) if b else 0


def lift(a, b, V):
    if not (a or b):
        return (0, 0, 0) if not any(V) else None
    if a and b:
        x, y = V[0], V[1]
    elif a:
        x, y = V[0], V[0] ^ V[2]
    else:
        x, y = V[1] ^ V[2], V[1]
    if path(a, b, x, y) != V:
        return None
    return x, y, psi(a, b, x, y)


def keys(k, frames=None):
    fr = frames if frames is not None else [(p, q) for p in PTS for q in PTS if p != q]
    return tuple((p, q, t) for p, q in fr for t in range(1, 1 << k))


@lru_cache(None)
def gl_maps(d):
    vals = range(1 << d)
    out = []
    for bs in product(range(1, 1 << d), repeat=d):
        if rank(bs) != d:
            continue
        out.append(tuple(reduce(int.__xor__, (b for i, b in enumerate(bs) if x >> i & 1), 0) for x in vals))
    return out


@lru_cache(None)
def units(n, d, refs, KEYS):
    """All local options at normal n with dim X_n = d, up to GL(d).

    Returns tuples (mask, ev, xx, yy, rm, u, um):
      mask  keys whose contracted label equation lifts,
      ev    local output bit vector per key,
      xx,yy local right values per key, rm the mask where they are prescribed,
      u     local right values of the references (2 per reference), um masks.
    """
    k = len(refs)
    vis = [visible(n, r) for r in refs]
    if d > sum(vis) or d == 0:
        return ()
    full = (1 << d) - 1
    vals = range(1 << d)
    maps = gl_maps(d)
    out = []
    choice = []
    for v in vis:
        choice += [vals, vals] if v else [(0,), (0,)]
    for u in product(*choice):
        if any(tuple(M[x] for x in u) < u for M in maps):
            continue
        Vr, Er = [], []
        for i, (p, q) in enumerate(refs):
            a, b = dot(n, p), dot(n, q)
            Vr.append(path(a, b, u[2 * i], u[2 * i + 1]))
            Er.append(psi(a, b, u[2 * i], u[2 * i + 1]))
        ma = 0
        ev = [0] * len(KEYS)
        xx = [0] * len(KEYS)
        yy = [0] * len(KEYS)
        rm = [0] * len(KEYS)
        for j, (p, q, t) in enumerate(KEYS):
            V = (0, 0, 0)
            E = 0
            for i in range(k):
                if t >> i & 1:
                    V = tuple(s ^ w for s, w in zip(V, Vr[i]))
                    E ^= Er[i]
            a, b = dot(n, p), dot(n, q)
            z = lift(a, b, V)
            if z is None:
                continue
            ma |= 1 << j
            xx[j], yy[j], ev[j] = z[0], z[1], z[2] ^ E
            if a or b:
                rm[j] = full
        if rank(ev[j] for j in inds(ma)) < d:
            continue
        um = tuple(full if vis[i // 2] and (i // 2) not in FALSIFY['free_refs'] else 0 for i in range(2 * k))
        out.append((ma, tuple(ev), tuple(xx), tuple(yy), tuple(rm), tuple(u), um))
    return tuple(out)


def extendible(L, mask, value):
    rows = [(l & ~mask) | (dot(l & mask, value) << 62) for l in L]
    return rank(rows) == rank(l & ~mask for l in L)


def span(B):
    R = {0}
    for v in B:
        R |= {x ^ v for x in R}
    return R


def core_dim(L, masks):
    return sum(rank(l & m for l in L) for m in masks) - len(L)


class Inst:
    def __init__(self, d, ns, ma, ev, xx, yy, rm, u, um):
        self.D = sum(d)
        self.masks = []
        off = 0
        for dd in d:
            self.masks.append(((1 << dd) - 1) << off)
            off += dd
        self.diag = tuple(sum(m for n, m in zip(ns, self.masks) if n >> j & 1) for j in range(3))
        self.ma, self.ev, self.xx, self.yy, self.rm, self.u, self.um = ma, ev, xx, yy, rm, u, um

    def admissible(self, L):
        """Monotone tests; returns admissible key mask or None."""
        if not FALSIFY['noblock'] and any(rank(l & ~m for l in L) < len(L) for m in self.masks):
            return None, 'block'
        if not all(extendible(L, m, v) for m, v in zip(self.um, self.u)):
            return None, 'ref'
        mt = self.ma & sum(1 << i for i in inds(self.ma)
                           if extendible(L, self.rm[i], self.xx[i]) and extendible(L, self.rm[i], self.yy[i]))
        if any(rank(self.ev[i] & m for i in inds(mt)) < m.bit_count() for m in self.masks):
            return None, 'local'
        return mt, None

    def iperp(self, L):
        S = span(L)
        return basis(z for z in range(1, 1 << self.D) if all((z & x) in S for x in self.diag))

    def close(self, stats):
        L = ()
        while True:
            stats['iter'] += 1
            mt, why = self.admissible(L)
            if mt is None:
                stats[why] += 1
                return None
            W = basis(self.ev[i] for i in inds(mt))
            C = basis(z for z in range(1, 1 << self.D) if not any(dot(z, w) for w in W))
            Ln = basis((*L, *(c & x for c in C for x in self.diag)))
            if len(Ln) == len(L):
                Ip = self.iperp(L)
                assert len(Ip) == len(C) and rank(C + Ip) == len(C)
                return L, mt
            L = Ln

    def sup_search(self, L0, cap, stats):
        stack = [rref(L0)]
        seen = set(stack)
        while stack:
            T = stack.pop()
            stats['sup'] += 1
            mt, why = self.admissible(T)
            if mt is None:
                continue
            if core_dim(T, self.masks) <= cap:
                rr = self.D - len(self.iperp(T))
                if rank(self.ev[i] for i in inds(mt)) == rr:
                    return T, mt
            ST = span(T)
            for v in range(1, 1 << self.D):
                if v in ST:
                    continue
                Tv = rref((*T, v))
                if Tv not in seen:
                    seen.add(Tv)
                    stack.append(Tv)
        return None


def solve(d, refs, stats, cap=None, initial=None, KEYS=None):
    """d: tuple of 7 local dimensions (index n-1).  Returns a witness or None."""
    refs = tuple(refs)
    if KEYS is None:
        KEYS = keys(len(refs))
    allk = (1 << len(KEYS)) - 1 if initial is None else initial
    cs = []
    for n in PTS:
        if not d[n - 1]:
            continue
        o = units(n, d[n - 1], refs, KEYS)
        if not o:
            return None
        cs.append((n, o))
    cs.sort(key=lambda t: len(t[1]))
    nk = len(KEYS)
    nr = 2 * len(refs)

    def rec(i, ma, ev, xx, yy, rm, u, um, off, chosen):
        stats['nodes'] += 1
        o0 = 0
        for n, _ in cs[:i]:
            dd = d[n - 1]
            mm = ((1 << dd) - 1) << o0
            if rank(ev[k] & mm for k in inds(ma)) < dd:
                return None
            o0 += dd
        if i == len(cs):
            stats['leaves'] += 1
            ins = Inst(tuple(d[n - 1] for n, _ in cs), tuple(n for n, _ in cs), ma, ev, xx, yy, rm, u, um)
            f = ins.close(stats)
            if f is None:
                return None
            stats['stable'] += 1
            if cap is None:
                return chosen, f
            g = ins.sup_search(f[0], cap, stats)
            if g is None:
                return None
            stats['cap_pass'] += 1
            return chosen, g
        n, os_ = cs[i]
        dd = d[n - 1]

        def add(a, b):
            return tuple(x | (y << off) for x, y in zip(a, b))
        for j, (m, e, x, y, r, v, w) in enumerate(os_):
            mm = ma & m
            if not mm:
                continue
            res = rec(i + 1, mm, add(ev, e), add(xx, x), add(yy, y), add(rm, r), add(u, v), add(um, w), off + dd, chosen + [(n, j)])
            if res:
                return res
        return None
    z = (0,) * nk
    return rec(0, allk, z, z, z, z, (0,) * nr, (0,) * nr, 0, [])
