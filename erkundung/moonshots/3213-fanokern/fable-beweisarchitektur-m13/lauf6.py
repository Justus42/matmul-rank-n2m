"""Block 6: (a) the GF(4) algorithm of length 64 for <3,2,13> in the colour
language (five colours, all triples); (b) pair bases, invariance of d+e and
the inequality theta <= 2 d on padded spans, including spans with g > 0.
"""
import itertools
import json
import random
import sys
from collections import Counter

from kern import (ROOT, mul, rank256, OMEGA, load_json, path, product, profile)
from gf2 import rank, echelon
from spann import span_data, LEFTS
from lauf3 import invariants
from lauf5 import random_basis

W = OMEGA
W2 = mul(W, W)
GF4 = {"0": 0, "1": 1, "2": W, "3": W2}


def part_a():
    data = json.loads((ROOT / "erkundung/steigung-fuenf/pappus/3x2x13-r64-gf4-new.json").read_text())
    m = data["m"]
    terms = []
    for p in data["products"]:
        A = [[GF4[x] for x in row] for row in p["u"]]          # 3 x 2
        B = [[GF4[x] for x in row] for row in p["v"]]          # 2 x m
        terms.append((A, B))
    points = {"(1,0)": (1, 0), "(0,1)": (0, 1), "(1,1)": (1, 1), "(1,w)": (1, W), "(1,w2)": (1, W2)}

    def left(A, v):
        return [mul(A[i][0], v[0]) ^ mul(A[i][1], v[1]) for i in range(3)]

    def right(B, v):                                            # B^T J v, J = swap
        return [mul(B[0][k], v[1]) ^ mul(B[1][k], v[0]) for k in range(m)]

    def outer(l, r):
        return [mul(a, b) for a in l for b in r]

    ev = {name: [outer(left(A, v), right(B, v)) for A, B in terms] for name, v in points.items()}
    names = list(points)
    # V in the coordinates of the three binary points (evaluation is an isomorphism)
    full = [ev[names[0]][t] + ev[names[1]][t] + ev[names[2]][t] for t in range(len(terms))]
    dimV = rank256(full)
    D = {n: rank256(ev[n]) for n in names}
    lr = Counter()
    for A, B in terms:
        lr[rank256(A)] += 1
    print("GF(4)-64er: m =", m, "r =", len(terms), "dim V =", dimV, "left ranks", dict(lr))
    print("  dim D_c:", D)
    for trip in itertools.combinations(names, 3):
        v0 = rank256([ev[n][t] for n in trip for t in range(len(terms))])
        print("  triple", trip, "theta =", sum(D[n] for n in trip) - dimV, " dim V0 =", v0)
    # left rank one terms by the colour at which the left factor vanishes
    zero_at = Counter()
    for A, B in terms:
        if rank256(A) == 1:
            for n, v in points.items():
                if not any(left(A, v)):
                    zero_at[n] += 1
    print("  left rank one terms by vanishing colour:", dict(zero_at))


def pair_basis(m, vb, spaces, rng):
    """Basis of the product span: pure pairs first, then other Y, then Omega."""
    w = 3 * m
    ech, terms = {}, []

    def push(cols, rows):
        v = product(list(cols), rows, m)
        while v:
            h = v.bit_length()
            if h not in ech:
                ech[h] = v
                terms.append((list(cols), rows))
                return True
            v ^= ech[h]
        return False

    ykeys = [c for c in spaces if not (c[0] and c[1] and c[0] != c[1])]
    okeys = [c for c in spaces if c not in ykeys]
    # pure Y vectors: right rank one solutions
    for cols in ykeys:
        for rows in spaces[cols]:
            pass
    def span_elems(sols):
        out = []
        n = len(sols)
        for mask in range(1, 1 << n):
            rows = [0, 0]
            for i in range(n):
                if mask >> i & 1:
                    rows = [rows[0] ^ sols[i][0], rows[1] ^ sols[i][1]]
            out.append(rows)
        return out
    for cols in ykeys:
        if len(spaces[cols]) > 12:
            continue
        for rows in span_elems(spaces[cols]):
            z = path(list(cols), rows, m)
            if sum(1 for x in z if x) == 1:                 # pure: one channel only
                push(cols, rows)
    for cols in ykeys:
        for rows in spaces[cols]:
            push(cols, rows)
    for cols in okeys:
        for rows in spaces[cols]:
            push(cols, rows)
    return terms


def part_b(seed):
    rng = random.Random(seed)
    tally = Counter()
    worst = 0
    for name in ("verfahren/3x2x5-r25-hk71.json", "verfahren/3x2x6-r30-hk71.json"):
        m, terms = load_json(name)
        w = 3 * m
        mask = (1 << w) - 1
        base = [path(t[0], t[1], m) for t in terms]
        base = [z[0] | z[1] << w | z[2] << (2 * w) for z in base]
        vb = list(echelon(base).values())
        for trial in range(120):
            ext = list(vb)
            kind = rng.choice(("rank1", "rank1", "double", "pure"))
            if kind == "pure":
                # a pure tensor of one channel copied into another channel: gives g > 0
                z = rng.choice(vb)
                src = rng.randrange(3)
                x = (z >> (src * w)) & mask
                if x == 0:
                    continue
                # use an actual pure endpoint of a term instead of a mixture
                t = rng.choice(terms)
                zz = path(t[0], t[1], m)
                src = rng.choice([c for c in range(3) if zz[c]])
                dst = rng.choice([c for c in range(3) if c != src])
                ext.append(zz[src] << (dst * w))
            else:
                for _ in range(2 if kind == "double" else 1):
                    cols = list(rng.choice(LEFTS))
                    rows = [rng.getrandbits(m), rng.getrandbits(m)]
                    z = path(cols, rows, m)
                    ext.append(z[0] | z[1] << w | z[2] << (2 * w))
            ext = list(echelon(ext).values())
            rk, ny, nom, spaces = span_data(m, ext)
            rho = len(ext)
            if rk != rho + 3 * m:
                continue
            rho, D, V0 = invariants(m, ext)
            theta = sum(D) - rho
            profs = []
            for k in range(3):
                tt = pair_basis(m, ext, spaces, rng) if k == 0 else random_basis(m, spaces, rng, k == 1)
                assert len(tt) == rk
                profs.append(profile(m, tt, seed=k + trial))
            inv = {(p["v"], p["g"], p["h*"], p["n"], p["s"], p["d"] + p["e"]) for p in profs}
            assert len(inv) == 1, inv
            dpair = profs[0]["d"]
            dmin = min(p["d"] for p in profs)
            g = profs[0]["g"]
            e0 = V0 - (rho - g)
            tally[(m, rk, g, theta, e0, dpair, dmin, max(p["d"] for p in profs))] += 1
            assert (theta == 0) <= (dpair == 0)
            worst = max(worst, theta - 2 * dmin)
    print("d+e, v, g, h*, n, s equal for three bases of every span: yes (asserted)")
    print("theta = 0 implies d = 0 in the pair basis: yes (asserted)")
    print("max of theta - 2*d_min over all spans:", worst)
    print("m r g theta e0 d(pair basis) d_min d_max  count")
    for key, cnt in sorted(tally.items()):
        print(*key, " ", cnt)


if __name__ == "__main__":
    part_a()
    part_b(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
