#!/usr/bin/env python3
"""Generic-line defect dim(G cap (ker f (x) W (x) S^2)) for arbitrary <3,2,m>
decompositions (no block structure assumed).  Usage: defekt_allgemein.py FILE [PRIME]"""
import json, random, sys
from linalg import Field, tensor, cross
from labor import load

def run(fn, p=None, seed=1):
    ring = json.load(open(fn)).get("ring", "Q")
    if p is None:
        p = 1000003 if ring in ("Q", "Z", "ZZ") else int(ring[3:-1])
    F = Field(p)
    m, terms, _ = load(fn, p)
    rng = random.Random(seed)
    f = [rng.randrange(1, p) for _ in range(3)]
    rows, brows, pairs, om = [], [], [], 0
    for (a, b, pp, q, w) in terms:
        z = tensor(a, q, p)
        l = [(x - y) % p for x, y in zip(tensor(b, q, p), tensor(a, pp, p))]
        n = [(-x) % p for x in tensor(b, pp, p)]
        rows.append(z + l + n)
        pif = lambda v: [sum(f[i] * v[i * m + k] for i in range(3)) % p for k in range(m)]
        brows.append(pif(z) + pif(l) + pif(n))
        if any(cross(a, b, p)):
            om += 1
            pairs.append(q + pp)
    dG = F.rank(rows)
    print(fn.split("/")[-1], "m", m, "r", len(terms), "dimG", dG, "r-3m", len(terms) - 3 * m,
          "|Omega|", om, "u_Omega", F.rank(pairs) if pairs else 0, "generic-line defect", dG - F.rank(brows))

if __name__ == "__main__":
    for fn in sys.argv[1:]:
        run(fn)
