"""Colour-2 configurations of row (a) of H2 modulo alpha*, standard library only.

Data: for every point R of the Fano plane PG(2,2) (R = 1..7 as vectors of A = F_2^3)
a subspace Mbar_R of Mbar = F_2^3 (= M / <alpha*>).  Conditions:
  (i)   sum_R dim Mbar_R = 5,
  (ii)  intersection of all Mbar_R is 0,
  (iii) sum_R R^perp (x) Mbar_R = A^* (x) Mbar (dimension 9).
The configurations are counted and split into orbits of GL_3(A) x GL_3(Mbar)
(points R -> gR, subspaces N -> hN).  One representative per orbit is written
as seven membership masks over the 8 elements of Mbar (bit v set iff v in Mbar_R).

Usage: python3 farbe2.py [--out FILE] [--falsch-rang]
  --falsch-rang  counter-check: require only rank 8 in (iii); the counts must change.
Condition (ii) is implied by (i) and (iii); it is kept as a check.
"""
import sys
from itertools import product


def dot3(a, b):
    return bin(a & b).count("1") & 1


def rank(vectors):
    basis = []
    for v in vectors:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    return len(basis)


def subspaces3():
    subs = []
    for mask in range(1, 256, 2):  # must contain 0
        elems = [v for v in range(8) if mask >> v & 1]
        if all(mask >> (a ^ b) & 1 for a in elems for b in elems):
            subs.append(mask)
    return subs


def apply_mat(cols, v):
    r = 0
    for i in range(3):
        if v >> i & 1:
            r ^= cols[i]
    return r


def gl3():
    return [c for c in product(range(1, 8), repeat=3) if rank(list(c)) == 3]


def main(argv):
    out = None
    need = 9
    i = 0
    while i < len(argv):
        if argv[i] == "--out":
            out = argv[i + 1]
            i += 2
        elif argv[i] == "--falsch-rang":
            need = 8
            i += 1
        else:
            raise SystemExit("unknown argument " + argv[i])
    subs = subspaces3()
    assert len(subs) == 16
    dim = {s: rank([v for v in range(8) if s >> v & 1]) for s in subs}
    sidx = {s: k for k, s in enumerate(subs)}
    perp = {R: [n for n in range(1, 8) if not dot3(n, R)] for R in range(1, 8)}
    for R in range(1, 8):
        assert len(perp[R]) == 3  # nonzero functionals vanishing at R: a plane minus 0
    G = gl3()
    assert len(G) == 168
    # images of subspaces under h, and of points under g
    himg = []
    for h in G:
        tab = []
        for s in subs:
            img = 0
            for v in range(8):
                if s >> v & 1:
                    img |= 1 << apply_mat(h, v)
            tab.append(sidx[img])
        himg.append(tab)
    gpt = [[0] + [apply_mat(g, R) for R in range(1, 8)] for g in G]

    def normal_rank(cfg):
        vecs = []
        for R in range(1, 8):
            s = subs[cfg[R - 1]]
            for v in range(1, 8):
                if s >> v & 1:
                    for n in perp[R]:
                        t = 0
                        for k in range(3):
                            if n >> k & 1:
                                t ^= v << (3 * k)
                        vecs.append(t)
        return rank(vecs)

    raw = good = 0
    seen = set()
    reps = []
    order = sorted(range(16), key=lambda k: dim[subs[k]])

    def rec(pos, left, cfg):
        nonlocal raw, good
        if pos == 7:
            if left:
                return
            raw += 1
            if normal_rank(cfg) < need:
                return
            cap = 255
            for k in cfg:
                cap &= subs[k]
            if cap != 1:
                return
            good += 1
            key = tuple(cfg)
            if key in seen:
                return
            reps.append(key)
            for gi in range(len(G)):
                gp = gpt[gi]
                for hi in range(len(G)):
                    ht = himg[hi]
                    new = [0] * 7
                    for R in range(1, 8):
                        new[gp[R] - 1] = ht[cfg[R - 1]]
                    seen.add(tuple(new))
            return
        for k in order:
            d = dim[subs[k]]
            if d > left:
                break
            cfg.append(k)
            rec(pos + 1, left - d, cfg)
            cfg.pop()

    rec(0, 5, [])
    print("colour-2 configurations: raw=%d good=%d classes=%d" % (raw, good, len(reps)))
    def canonical(cfg):
        best = None
        for gp in gpt:
            for ht in himg:
                new = [0] * 7
                for R in range(1, 8):
                    new[gp[R] - 1] = subs[ht[cfg[R - 1]]]
                t = tuple(new)
                if best is None or t < best:
                    best = t
        return best

    canon = sorted(canonical(r) for r in reps)
    assert len(set(canon)) == len(canon)
    lines = [" ".join(str(x) for x in t) for t in canon]
    for l in lines:
        print("class", l)
    if out:
        with open(out, "w") as f:
            for l in lines:
                f.write(l + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
