"""Explicit solution of the weakened system (Y part only): 34 Y summands with
rank(w_t) = 34 and rank(wbar_t) = 17, i.e. dim(W_Y meet D) = 17.
Construction: 9 points a_P with K = sum of X_P = a_P(x)a_P(x)(a_P^[2])^perp (8 of dim 2, one of dim 1),
at each point x in a basis of X_P, b0 in {beta1, beta2} (distinct), g = (other beta) * h.
Usage: python3 planted_y.py K  -> writes planted_y_k{K}.json and prints ranks (checker (a))."""
import json, sys, itertools
import numpy as np
from gf import GF
from system import ua_basis, all_vectors

k = int(sys.argv[1]); F = GF(k); q = F.q
rng = np.random.default_rng(0)
pts = [p for p in itertools.product(range(q), repeat=2)]
while True:
    sel = [pts[i] for i in rng.choice(len(pts), 9, replace=False)]
    data = {"k": k, "omega": [], "Y": []}
    for idx, a in enumerate(sel):
        U = ua_basis(F, a)
        basis = U if idx < 8 else U[:1]
        b1, b2 = 1, 2 % q if q > 2 else 0
        for h in basis:
            for b0, other in ((b1, b2), (b2, b1)):
                g = [int(F.MT[other, x]) for x in h]
                data["Y"].append({"a": list(a), "b0": b0, "h": list(h), "g": g})
    W, Wb = all_vectors(F, data)
    r1, r2 = F.rank(W), F.rank(Wb)
    if r1 == 34 and r2 == 17:
        break
print(json.dumps({"n_Y": len(data["Y"]), "rank_w": r1, "rank_wbar": r2}))
json.dump(data, open(f"planted_y_k{k}.json", "w"))
