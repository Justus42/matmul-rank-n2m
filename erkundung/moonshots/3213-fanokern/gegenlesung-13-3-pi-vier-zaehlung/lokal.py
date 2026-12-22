"""Local point/label sets of one colour hull D_c (own code, written for this review).

Model of a colour (beta, w, t):
  w pure places d_j (x) u_j with independent rights u_1..u_w,
  d = beta - w further pure places D_m (x) r*_m with r*_m in W,
  two package places P_i (x) r_i, r_i = (W-part) + sum_k N[k][i] y_k,
  y_1..y_t new right directions, N the t x 2 matrix of package coordinates mod W.
A simple tensor P (x) v in D_c with label l exists iff there is k in F2^d with
  G_k(c) in <P> for all k-rows and F_j(c) in <P, d_j> for all independent places j,
where c = (k, l). The hull basis is independent iff no c != 0 has G(c) = 0 and
F_j(c) in <d_j> for all j.  A place j enters only through its "type"
(a_j, d_j), a_j in F2^(d+2) = coefficients of u_j in (r*_1..r*_d, r_1, r_2).
The family of all realizable label sets is the closure of the start masks
under intersection with type masks (BFS, own implementation).
"""
import itertools
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f2 import rank, in_line, POINTS  # noqa: E402

PKG = {"diff": (1, 2), "same": (1, 1)}


class Colour:
    def __init__(self, d, t, pc, D, N):
        self.d, self.t, self.pc = d, t, pc
        self.P1, self.P2 = PKG[pc]
        self.D = tuple(D)                    # extra pure points
        self.N = tuple(N)                    # t rows, each (n1, n2)
        self.Q = self.D + (self.P1, self.P2)
        self.nc = 1 << (d + 2)               # number of c = (k, l)

    def lab(self, c):
        return c >> self.d

    def G(self, c):
        l = self.lab(c)
        out = []
        for (n1, n2) in self.N:
            out.append((self.P1 if (l & 1) and n1 else 0) ^ (self.P2 if (l & 2) and n2 else 0))
        return out

    def F(self, a, c):
        x = 0
        for m, q in enumerate(self.Q):
            if (a >> m) & 1 and (c >> m) & 1:
                x ^= q
        return x

    def bit(self, P, c):
        return (P - 1) * self.nc + c

    def start(self):
        L = 0
        Z = 0
        for c in range(1, self.nc):
            g = self.G(c)
            if all(x == 0 for x in g):
                Z |= 1 << c
            if self.lab(c):
                for P in POINTS:
                    if all(x in (0, P) for x in g):
                        L |= 1 << self.bit(P, c)
        return L, Z

    def types(self):
        out = []
        for a in range(1, 1 << (self.d + 2)):
            for dj in POINTS:
                ML = 0
                MZ = 0
                for c in range(1, self.nc):
                    f = self.F(a, c)
                    if f in (0, dj):
                        MZ |= 1 << c
                    if self.lab(c):
                        for P in POINTS:
                            if in_line(f, P, dj):
                                ML |= 1 << self.bit(P, c)
                # label-0 bits are never set in L
                out.append(((a, dj), ML, MZ))
        return out

    def project(self, L):
        """(P, l) pairs with l != 0 that are realizable for some k; as 28-bit mask (P-1)*4 + l."""
        res = 0
        for P in POINTS:
            for c in range(1, self.nc):
                if self.lab(c) and (L >> self.bit(P, c)) & 1:
                    res |= 1 << ((P - 1) * 4 + self.lab(c))
        return res

    def closure(self):
        """BFS over (L, Z); returns dict state -> (depth, witness type tuple)."""
        start = self.start()
        tps = self.types()
        seen = {start: (0, ())}
        frontier = [start]
        while frontier:
            nxt = []
            for st in frontier:
                dep, wit = seen[st]
                for (ty, ML, MZ) in tps:
                    ns = (st[0] & ML, st[1] & MZ)
                    if ns not in seen:
                        seen[ns] = (dep + 1, wit + (ty,))
                        nxt.append(ns)
            frontier = nxt
        return seen


def local_set(pc):
    """Label-direct set (t = 2): at P_i label e_i, at P1 = P2 all labels."""
    P1, P2 = PKG[pc]
    res = 0
    for P in POINTS:
        for l in (1, 2, 3):
            ok = ((l & 1) == 0 or P == P1) and ((l & 2) == 0 or P == P2)
            if ok:
                res |= 1 << ((P - 1) * 4 + l)
    return res


# ---------------------------------------------------------------- tensors
def tensor_rows(points, rights):
    """Elementary tensors d (x) v as 3 rows (A-coordinates), rows are ints in right coords."""
    out = []
    for d, v in zip(points, rights):
        out.append(tuple(v if (d >> a) & 1 else 0 for a in range(3)))
    return out


def brute_labels(points, rights, pkg_idx):
    """Enumerate all 2^n combinations of the hull basis; return (label mask, independent?)."""
    rows = tensor_rows(points, rights)
    n = len(rows)
    res = 0
    indep = True
    cur = [0, 0, 0]
    b = 0
    i1, i2 = pkg_idx
    for g in range(1, 1 << n):
        # Gray code: flip lowest set bit of g
        h = (g & -g).bit_length() - 1
        b ^= 1 << h
        r = rows[h]
        cur = [cur[0] ^ r[0], cur[1] ^ r[1], cur[2] ^ r[2]]
        nz = [x for x in cur if x]
        if not nz:
            indep = False
            continue
        if all(x == nz[0] for x in nz):
            P = sum(1 << a for a in range(3) if cur[a])
            l = ((b >> i1) & 1) | (((b >> i2) & 1) << 1)
            if l:
                res |= 1 << ((P - 1) * 4 + l)
    return res, indep


def witness_config(col, wit, w_total=None, pad_point=1):
    """Explicit hull basis from a type list (one independent place per type)."""
    types = list(wit)
    if w_total is not None:
        types += [(0, pad_point)] * (w_total - len(types))
    w = len(types)
    u = [1 << j for j in range(w)]
    y = [1 << (w + k) for k in range(col.t)]
    points, rights = [], []
    for (a, dj), uj in zip(types, u):
        points.append(dj)
        rights.append(uj)
    for m in range(col.d):
        r = 0
        for (a, dj), uj in zip(types, u):
            if (a >> m) & 1:
                r ^= uj
        points.append(col.D[m])
        rights.append(r)
    for i in range(2):
        r = 0
        for (a, dj), uj in zip(types, u):
            if (a >> (col.d + i)) & 1:
                r ^= uj
        for k in range(col.t):
            if col.N[k][i]:
                r ^= y[k]
        points.append((col.P1, col.P2)[i])
        rights.append(r)
    n = len(points)
    return points, rights, (n - 2, n - 1)


def n_choices(t):
    if t == 0:
        return [()]
    if t == 1:
        return [((1, 0),), ((0, 1),), ((1, 1),)]
    return [((1, 0), (0, 1))]


def family(d, t, pc, check=True, full_sample=0, rng=None):
    """All (labelmask, nkey) for a colour with d extra pure places and t new directions.
    nkey: for t = 1 the pair (n1, n2); otherwise None."""
    fam = {}
    stats = {"states": 0, "final": 0, "maxdepth": 0, "checked": 0, "full": 0}
    for N in n_choices(t):
        for D in itertools.product(POINTS, repeat=d):
            col = Colour(d, t, pc, D, N)
            seen = col.closure()
            stats["states"] += len(seen)
            finals = [(st, v) for st, v in seen.items() if st[1] == 0]
            for st, (dep, wit) in finals:
                stats["final"] += 1
                stats["maxdepth"] = max(stats["maxdepth"], dep)
                Lm = col.project(st[0])
                nkey = N[0] if t == 1 else None
                key = (Lm, nkey)
                if key not in fam:
                    fam[key] = (D, wit)
                if check:
                    pts, rts, pk = witness_config(col, wit)
                    bl, ind = brute_labels(pts, rts, pk)
                    assert ind, ("dependent witness", d, t, pc, D, N, wit)
                    assert bl == Lm, ("label mismatch", d, t, pc, D, N, wit)
                    stats["checked"] += 1
            if full_sample and rng is not None:
                for st, (dep, wit) in rng.sample(finals, min(full_sample, len(finals))):
                    wt = 7 + (2 - t)  # pad to a genuine width, e.g. w = 7..9
                    pts, rts, pk = witness_config(col, wit, w_total=max(wt, len(wit)),
                                                  pad_point=rng.choice(list(POINTS)))
                    bl, ind = brute_labels(pts, rts, pk)
                    assert ind and bl == col.project(st[0])
                    assert rank(rts[:len(rts) - 2 - col.d]) == len(rts) - 2 - col.d
                    stats["full"] += 1
    return fam, stats


# ---------------------------------------------------- random configurations
def tensor_vec(P, v, m=13):
    """P (x) v in A (x) F2^m as a 3m-bit int."""
    x = 0
    for a in range(3):
        if (P >> a) & 1:
            x |= v << (a * m)
    return x


def random_config(beta, w, t, pc, rng):
    """Random hull in A (x) F2^13 with given (beta, w, t), no normal form used."""
    m = 13
    P1, P2 = PKG[pc]
    pool = [P1, P2, P1 ^ P2 if P1 != P2 else rng.choice([3, 5, 6]), rng.choice(list(POINTS))]
    while True:
        base = []
        while rank(base) < w + t:
            base = [rng.randrange(1, 1 << m) for _ in range(w + t)]
        U, Y = base[:w], base[w:]
        pure_pts = [rng.choice(pool) for _ in range(beta)]
        pure_r = list(U)
        for _ in range(beta - w):
            S = rng.sample(range(w), rng.choice([1, 2, 2, 3]))
            r = 0
            for s in S:
                r ^= U[s]
            pure_r.append(r)
        perm = list(range(beta))
        rng.shuffle(perm)
        pure_r = [pure_r[i] for i in perm]
        pk = []
        if t == 1:
            n = rng.choice([(1, 0), (0, 1), (1, 1)])
        for i in range(2):
            S = rng.sample(range(w), rng.choice([0, 1, 1, 2, 3]))
            r = 0
            for s in S:
                r ^= U[s]
            if t == 2:
                r ^= Y[i]
            elif t == 1 and n[i]:
                r ^= Y[0]
            pk.append(r)
        pts = pure_pts + [P1, P2]
        rts = pure_r + pk
        if rank(tensor_vec(p, v) for p, v in zip(pts[:beta], rts[:beta])) != beta:
            continue
        if rank(tensor_vec(p, v) for p, v in zip(pts, rts)) != beta + 2:
            continue
        assert rank(rts[:beta]) == w and rank(rts) == w + t
        nkey = None
        if t == 1:
            nkey = tuple(0 if rank(rts[:beta] + [pk[i]]) == w else 1 for i in range(2))
        return pts, rts, nkey


def main():
    rng = random.Random(20261222)
    print("== DP families (d = extra pure places, t = new directions)")
    print("d t pc families states finals maxdepth witness_checks padded_checks")
    for d, t in [(0, 2), (1, 2), (2, 2), (0, 1), (1, 1), (0, 0), (1, 0)]:
        for pc in ("diff", "same"):
            fam, st = family(d, t, pc, check=True, full_sample=3, rng=rng)
            extra = ""
            if t == 2:
                extra = " label-direct: " + str(all(k[0] == local_set(pc) for k in fam))
            print(d, t, pc, len(fam), st["states"], st["final"], st["maxdepth"],
                  st["checked"], st["full"], extra)
    print("== random hulls in A (x) F2^13 without normal form, label set must be in the DP family")
    types = [(11, 10, 0), (11, 11, 0), (10, 9, 0), (9, 9, 0), (9, 9, 1), (9, 8, 1), (8, 8, 0),
             (8, 8, 1), (8, 7, 1), (7, 7, 1), (7, 6, 2), (8, 6, 2), (6, 6, 2), (5, 5, 2)]
    for beta, w, t in types:
        for pc in ("diff", "same"):
            fam, _ = family(beta - w, t, pc, check=False)
            hit = set()
            for _ in range(120):
                pts, rts, nk = random_config(beta, w, t, pc, rng)
                bl, ind = brute_labels(pts, rts, (beta, beta + 1))
                assert ind
                assert (bl, nk) in fam, ("not in DP family", beta, w, t, pc, pts, rts)
                hit.add((bl, nk))
            print(beta, w, t, pc, "samples 120, distinct label sets", len(hit), "of", len(fam), "all in family")


if __name__ == "__main__":
    main()
