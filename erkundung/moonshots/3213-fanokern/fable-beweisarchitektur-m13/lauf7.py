"""Block 7: walk on product spans of minimal length 5m for small m over GF(2).

Step: add one rank one tensor to R (dimension 5m+1), then pass to a
hyperplane that contains tau(E) and is again spanned by rank one tensors.
For m = 3, 4, 5 all hyperplanes of the enlarged path space are tried.
Question: are there product spans of optimal algorithms with theta > 0
(path space not a product of its colour projections), and what do they look
like (g, e0, pure dimension, number of Omega generators)?
"""
import json
import random
import sys
import time
from collections import Counter

from kern import ROOT, path, product, pure_part, rank256, OMEGA
from gf2 import rank, echelon
from spann import span_data, LEFTS
from lauf3 import invariants, eval_rank


def load_mod2(name):
    data = json.loads((ROOT / name).read_text())
    m = data.get("m") or data["format"][2]
    terms = []
    for prod in data.get("products") or data["summanden"]:
        cols = [sum((int(x) & 1) << i for i, x in enumerate(col)) for col in zip(*prod["u"])]
        rows = [sum((int(x) & 1) << i for i, x in enumerate(row)) for row in prod["v"]]
        terms.append((cols, rows))
    return m, terms


def signature(m, vb, rng):
    rho, D, V0 = invariants(m, vb)
    gen = max(eval_rank(m, vb, (1, rng.randrange(4, 256))) for _ in range(2))
    g = rho - gen
    theta = sum(D) - rho
    pp = pure_part(m, vb)
    rk, ny, nom, spaces = span_data(m, vb)
    return (g, theta, V0 - (rho - g), rho - sum(pp), nom, tuple(sorted(D)))


def walk(m, terms, steps, rng, budget):
    w = 3 * m
    full = [path(t[0], t[1], m) for t in terms]
    vb = list(echelon([z[0] | z[1] << w | z[2] << (2 * w) for z in full]).values())
    rho = len(vb)
    assert span_data(m, vb)[0] == rho + 3 * m
    seen = {tuple(sorted(vb)): signature(m, vb, rng)}
    start = time.time()
    moves = 0
    for step in range(steps):
        if time.time() - start > budget:
            break
        cols = list(rng.choice(LEFTS))
        rows = [rng.getrandbits(m), rng.getrandbits(m)]
        z = path(cols, rows, m)
        znew = z[0] | z[1] << w | z[2] << (2 * w)
        ext = list(echelon(vb + [znew]).values())
        if len(ext) == rho:
            continue
        # hyperplanes of ext: kernels of the 2^(rho+1)-1 functionals in the basis ext
        cands = []
        order = list(range(1, 1 << (rho + 1)))
        rng.shuffle(order)
        for mask in order[:400]:
            idx = [i for i in range(rho + 1) if mask >> i & 1]
            piv = idx[0]
            sub = [ext[i] for i in range(rho + 1) if not (mask >> i & 1)]
            sub += [ext[i] ^ ext[piv] for i in idx[1:]]
            sub = list(echelon(sub).values())
            key = tuple(sorted(sub))
            if key == tuple(sorted(vb)):
                continue
            if span_data(m, sub)[0] == rho + 3 * m:
                cands.append(sub)
                if len(cands) >= 3:
                    break
        if not cands:
            continue
        vb = rng.choice(cands)
        moves += 1
        key = tuple(sorted(vb))
        if key not in seen:
            seen[key] = signature(m, vb, rng)
    return seen, moves


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    budget = float(sys.argv[2]) if len(sys.argv) > 2 else 120
    for name in ("erkundung/katalog-export/bausteine/3x2x3-r15-z-hk3.json",
                 "erkundung/katalog-export/bausteine/3x2x4-r20-z-hk4.json",
                 "verfahren/3x2x5-r25-hk71.json"):
        m, terms = load_mod2(name)
        seen, moves = walk(m, terms, 10 ** 6, rng, budget)
        tally = Counter(seen.values())
        print(f"m={m} r={5 * m}: moves {moves}, distinct spans {len(seen)}")
        print("   g theta e0 pi' Omega-generators sorted(D)   count")
        for sig, cnt in sorted(tally.items()):
            print("  ", *sig, "  ", cnt)


if __name__ == "__main__":
    main()
