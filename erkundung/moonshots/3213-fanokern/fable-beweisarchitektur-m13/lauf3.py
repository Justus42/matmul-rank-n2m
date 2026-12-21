"""Block 3: product spans with defects, built from Hopcroft-Kerr by adding one
rank one tensor and cutting with a hyperplane; checks of the degree identity.

For a product span R with path space V (dim rho):
  g      = rho - generic rank of the evaluation V -> E          (frame: g)
  theta  = sum_c dim D_c - rho
  e0     = dim V0 - (rho - g)
  rank drop at omega (GF(4) point) of the evaluation
Claims checked (report section 3):
  (G1) dim V0 >= rho - g                      (e0 >= 0)
  (G2) theta + g >= e0 + 2*drop(omega)        (degree identity, lower bound)
  (G3) theta >= 0 whenever g = 0
"""
import random
import sys
from collections import Counter

from kern import (load_json, path, product, pure_part, profile, generic_ranks,
                  OMEGA, rank256)
from gf2 import rank, echelon
from spann import span_data, LEFTS


def invariants(m, vbasis, terms_for_profile=None):
    w = 3 * m
    mask = (1 << w) - 1
    rho = rank(vbasis)
    D = [rank([(z >> (c * w)) & mask for z in vbasis]) for c in range(3)]
    V0 = rank([(z >> (c * w)) & mask for z in vbasis for c in range(3)])
    return rho, D, V0


def eval_rank(m, vbasis, point):
    w = 3 * m
    u0, u1 = point
    from kern import mul
    lam = [mul(u0, u0 ^ u1), mul(u1, u0 ^ u1), mul(u0, u1)]
    rows = []
    for z in vbasis:
        row = []
        for k in range(w):
            x = 0
            for c in range(3):
                if z >> (c * w + k) & 1:
                    x ^= lam[c]
            row.append(x)
        rows.append(row)
    return rank256(rows)


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rng = random.Random(seed)
    tally = Counter()
    bad = 0
    for name in ("verfahren/3x2x5-r25-hk71.json", "verfahren/3x2x6-r30-hk71.json"):
        m, terms = load_json(name)
        w = 3 * m
        base = [path(t[0], t[1], m) for t in terms]
        base = [z[0] | z[1] << w | z[2] << (2 * w) for z in base]
        vb = list(echelon(base).values())
        for trial in range(40):
            # add one or two random rank one tensors
            ext = list(vb)
            for _ in range(rng.choice((1, 1, 2))):
                cols = list(rng.choice(LEFTS))
                rows = [rng.getrandbits(m), rng.getrandbits(m)]
                z = path(cols, rows, m)
                ext.append(z[0] | z[1] << w | z[2] << (2 * w))
            ext = list(echelon(ext).values())
            # random subspaces of ext of codimension 0, 1, 2 that are spanned by rank ones
            for cut in range(30):
                codim = rng.choice((0, 1, 1, 2))
                sub = list(ext)
                for _ in range(codim):
                    if len(sub) < 2:
                        break
                    # random hyperplane: drop one basis vector after random mixing
                    i = rng.randrange(len(sub))
                    piv = sub.pop(i)
                    sub = [s ^ (piv if rng.getrandbits(1) else 0) for s in sub]
                sub = list(echelon(sub).values())
                rk, ny, nom, spaces = span_data(m, sub)
                rho = len(sub)
                if rk != rho + 3 * m:
                    continue                        # not a product span of an algorithm
                rho, D, V0 = invariants(m, sub)
                gen = max(eval_rank(m, sub, (1, rng.randrange(4, 256))) for _ in range(2))
                g = rho - gen
                drop_w = gen - eval_rank(m, sub, (1, OMEGA))
                theta = sum(D) - rho
                e0 = V0 - (rho - g)
                pp = pure_part(m, sub)
                ok = (e0 >= 0) and (theta + g >= e0 + 2 * drop_w) and (g > 0 or theta >= 0)
                bad += not ok
                tally[(m, rho + 3 * m, g, theta, e0, drop_w, rho - sum(pp))] += 1
    print("violations of (G1)-(G3):", bad)
    print("m  r  g theta e0 drop(omega) rho-sum(pure)  count")
    for key, cnt in sorted(tally.items()):
        print(*key, " ", cnt)


if __name__ == "__main__":
    main()
