#!/usr/bin/env python3
"""Pilot 2 of opus-werkzeug-transfer: width test of PH and FS (Dot, x.3 VI/VII).

Pure linear algebra over F_2, independent of any algorithm.
A = F_2^3, N = F_2^h. U subset A(x)N is purely generated (spanned by P(x)mu),
M_P = {mu : P(x)mu in U}, full coefficient span sum_P M_P = N.
  S_U = sum_P P(x)P(x)M_P,   b_U = dim S_U
  V_U = sum_P (P ^ A)(x)M_P  (Lambda^2 A = A via cross product),  l = 3h - dim V_U
  ell = 3h - dim U
  d_n = codim_U sum_{P: n(P)=1} P(x)M_P,  D = sum over the 7 normals n
  delta = 3 dim U - dim V_U - b_U   (kernel of the wedge on A(x)U minus S_U)
PH:  b_U <= 3u - 3h + min(floor((3h-u)/2), floor(D/3))
FS:  delta = 0  =>  D >= 2 ell - l
Exhaustive for h = 2 and h = 3 (closure over pure generators), random for h = 4..6.
Fixed seeds, no external packages.
"""
import random
import sys

PTS = list(range(1, 8))


def par(x):
    return bin(x).count("1") & 1


def cross(p, a):
    p0, p1, p2 = p & 1, p >> 1 & 1, p >> 2 & 1
    a0, a1, a2 = a & 1, a >> 1 & 1, a >> 2 & 1
    c0 = p1 & a2 ^ p2 & a1
    c1 = p2 & a0 ^ p0 & a2
    c2 = p0 & a1 ^ p1 & a0
    return c0 | c1 << 1 | c2 << 2


def t2(a, mu, h):
    """a in F_2^3, mu in F_2^h -> bitmask in A(x)N (3h bits)."""
    v = 0
    for i in range(3):
        if a >> i & 1:
            v ^= mu << (i * h)
    return v


def t3(a, b, mu, h):
    """a(x)b(x)mu in A(x)A(x)N (9h bits)."""
    v = 0
    for i in range(3):
        if a >> i & 1:
            for j in range(3):
                if b >> j & 1:
                    v ^= mu << ((3 * i + j) * h)
    return v


class Space:
    """F_2 subspace with a reduced echelon basis keyed by leading bit."""
    __slots__ = ("b",)

    def __init__(self, vecs=()):
        self.b = {}
        for v in vecs:
            self.add(v)

    def reduce(self, v):
        while v:
            top = v.bit_length() - 1
            w = self.b.get(top)
            if w is None:
                return v
            v ^= w
        return 0

    def add(self, v):
        v = self.reduce(v)
        if v:
            self.b[v.bit_length() - 1] = v
            return True
        return False

    def __contains__(self, v):
        return self.reduce(v) == 0

    def dim(self):
        return len(self.b)

    def key(self):
        # canonical: fully reduced echelon form
        piv = sorted(self.b)
        rows = {}
        for p in piv:
            v = self.b[p]
            rows[p] = v
        for p in piv:  # back substitution
            for q in piv:
                if q != p and rows[q] >> p & 1:
                    rows[q] ^= rows[p]
        return tuple(rows[p] for p in piv)


def rank(vecs):
    return Space(vecs).dim()


def invariants(U, h):
    M = {P: [mu for mu in range(1, 1 << h) if t2(P, mu, h) in U] for P in PTS}
    Mb = {P: Space(M[P]) for P in PTS}
    full = rank([mu for P in PTS for mu in M[P]]) == h
    u = U.dim()
    bU = rank([t3(P, P, mu, h) for P in PTS for mu in Mb[P].b.values()])
    vU = rank([t2(cross(P, a), mu, h) for P in PTS for a in (1, 2, 4)
               for mu in Mb[P].b.values()])
    l = 3 * h - vU
    ell = 3 * h - u
    D = 0
    for n in PTS:
        W = rank([t2(P, mu, h) for P in PTS if par(n & P) for mu in Mb[P].b.values()])
        D += u - W
    delta = 3 * u - vU - bU
    return dict(full=full, u=u, b=bU, l=l, ell=ell, D=D, delta=delta)


def check(inv, h):
    u, b, l, ell, D = inv["u"], inv["b"], inv["l"], inv["ell"], inv["D"]
    ph = b <= 3 * u - 3 * h + min((3 * h - u) // 2, D // 3)
    sub = (ell >= 2 * l) and (D >= 3 * l) and (b <= 3 * u - (3 * h - l))
    fs_hyp = inv["delta"] == 0
    fs = (D >= 2 * ell - l) if fs_hyp else None
    return ph, sub, fs_hyp, fs


def pure_closure(h, limit=None, max_dim=None):
    """All purely generated subspaces of A(x)F_2^h (BFS over pure generators),
    optionally only those of dimension <= max_dim (BFS level = dimension)."""
    gens = [t2(P, mu, h) for P in PTS for mu in range(1, 1 << h)]
    start = Space()
    seen = {start.key(): start}
    frontier = [start]
    while frontier:
        nxt = []
        if max_dim is not None and frontier[0].dim() >= max_dim:
            break
        for S in frontier:
            for g in gens:
                if g in S:
                    continue
                T = Space(S.b.values())
                T.add(g)
                k = T.key()
                if k not in seen:
                    seen[k] = T
                    nxt.append(T)
                    if limit and len(seen) > limit:
                        return list(seen.values()), False
        frontier = nxt
    return list(seen.values()), True


def run_family(spaces, h, tag, stats):
    for U in spaces:
        inv = invariants(U, h)
        if not inv["full"]:
            continue
        stats["n"] += 1
        ph, sub, fs_hyp, fs = check(inv, h)
        stats["ph_bad"] += not ph
        stats["sub_bad"] += not sub
        # deliberately wrong variants (must fail somewhere): PH without the
        # min-term, and FS without the -l term
        stats["wrong_ph"] += inv["b"] > 3 * inv["u"] - 3 * h
        if fs_hyp:
            stats["wrong_fs"] += inv["D"] < 2 * inv["ell"]
        if fs_hyp:
            stats["sat"] += 1
            stats["fs_bad"] += not fs
        else:
            # negative control: FS conclusion without saturation
            if inv["D"] < 2 * inv["ell"] - inv["l"]:
                stats["fs_fails_unsat"] += 1


def new_stats():
    return dict(n=0, ph_bad=0, sub_bad=0, sat=0, fs_bad=0, fs_fails_unsat=0,
                wrong_ph=0, wrong_fs=0)


def main():
    ok = True
    # exhaustive h = 2: compare with Dot's counts (2825 subspaces, 1044 pure + full)
    sp, done = pure_closure(2)
    st = new_stats()
    run_family(sp, 2, "h2", st)
    print("h=2 erschoepfend: rein erzeugte Raeume", len(sp), "davon mit vollem N:", st["n"], st)
    ok &= done and st["n"] == 1044 and st["ph_bad"] == 0 and st["sub_bad"] == 0 and st["fs_bad"] == 0

    # exhaustive h = 3 for dim U <= 5 (all purely generated subspaces of that size)
    sp, done = pure_closure(3, limit=3_000_000, max_dim=5)
    st = new_stats()
    run_family(sp, 3, "h3", st)
    print("h=3 erschoepfend bis dim U <= 5:", done, "Raeume", len(sp), "davon mit vollem N:", st["n"], st)
    ok &= done and st["ph_bad"] == 0 and st["sub_bad"] == 0 and st["fs_bad"] == 0
    wrong = st["wrong_ph"] + st["wrong_fs"]

    # random h = 4..6
    rng = random.Random(20261229)
    for h in (3, 4, 5, 6):
        st = new_stats()
        for _ in range(6000):
            ngen = rng.randint(h, 3 * h)
            U = Space()
            for _ in range(ngen):
                P = rng.choice(PTS)
                mu = rng.randrange(1, 1 << h)
                U.add(t2(P, mu, h))
            run_family([U], h, f"h{h}", st)
        print(f"h={h} zufaellig (6000 Ziehungen):", st)
        ok &= st["ph_bad"] == 0 and st["sub_bad"] == 0 and st["fs_bad"] == 0
        wrong += st["wrong_ph"] + st["wrong_fs"]
    print("bewusst falsche Varianten verletzt in", wrong, "Faellen (muss > 0 sein)")
    ok &= wrong > 0

    # negative control 1 (Dot): U = <e1(x)mu1 + e2(x)mu2> is not purely generated
    h = 2
    U = Space([t2(1, 1, h) ^ t2(2, 2, h)])
    inv = invariants(U, h)
    cap = 3 * inv["u"] - 3 * h + min((3 * h - inv["u"]) // 2, inv["D"] // 3)
    print("Gegenprobe ohne reine Erzeugung: u =", inv["u"], "PH-Deckel =", cap,
          "(negativ, also Voraussetzung echt)")
    ok &= cap < 0
    print("ERGEBNIS:", "OK" if ok else "FEHLER")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
