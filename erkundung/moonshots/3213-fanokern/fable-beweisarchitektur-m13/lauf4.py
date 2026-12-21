"""Block 4: frame profile against the binary defect numbers on padded spans.

For product spans R = (Hopcroft-Kerr span) + 1 or 2 random rank one tensors,
an explicit algorithm (a basis of R of rank one tensors) is chosen and the
frame profile (v,g,d,e,h*,n,s) is computed at a random point, next to
theta = sum dim D_c - dim V and e0 = dim V0 - (dim V - g).
"""
import random
import sys
from collections import Counter

from kern import load_json, path, product, profile
from gf2 import rank, echelon
from spann import span_data, LEFTS
from lauf3 import invariants


def basis_terms(m, spaces):
    """A basis of the product span from the listed rank one tensors (Y first)."""
    order = sorted(spaces, key=lambda c: (c[0] and c[1] and c[0] != c[1]))
    ech, terms = {}, []
    for cols in order:
        for rows in spaces[cols]:
            v = product(list(cols), rows, m)
            while v:
                h = v.bit_length()
                if h not in ech:
                    ech[h] = v
                    terms.append((list(cols), rows))
                    break
                v ^= ech[h]
    return terms


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    tally = Counter()
    for name in ("verfahren/3x2x5-r25-hk71.json", "verfahren/3x2x6-r30-hk71.json"):
        m, terms = load_json(name)
        w = 3 * m
        base = [path(t[0], t[1], m) for t in terms]
        base = [z[0] | z[1] << w | z[2] << (2 * w) for z in base]
        vb = list(echelon(base).values())
        for trial in range(150):
            ext = list(vb)
            for _ in range(rng.choice((1, 1, 2))):
                cols = list(rng.choice(LEFTS))
                rows = [rng.getrandbits(m), rng.getrandbits(m)]
                z = path(cols, rows, m)
                ext.append(z[0] | z[1] << w | z[2] << (2 * w))
            ext = list(echelon(ext).values())
            rk, ny, nom, spaces = span_data(m, ext)
            rho = len(ext)
            if rk != rho + 3 * m:
                continue
            tt = basis_terms(m, spaces)
            assert len(tt) == rk
            prof = profile(m, tt, seed=trial)
            rho, D, V0 = invariants(m, ext)
            theta = sum(D) - rho
            e0 = V0 - (rho - prof["g"])
            om = sum(1 for c, r in tt if c[0] and c[1] and c[0] != c[1])
            tally[(m, rk, theta, e0, om, prof["v"], prof["g"], prof["d"], prof["e"],
                   prof["h*"], prof["n"], prof["s"])] += 1
    print("m r theta e0 |Omega|min  (v g d e h* n s)  count")
    for key, cnt in sorted(tally.items()):
        print(*key[:5], " ", key[5:], " ", cnt)


if __name__ == "__main__":
    main()
