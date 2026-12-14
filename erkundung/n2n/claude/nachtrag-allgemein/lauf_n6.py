"""Run the positive control for n = 6 (57 products) in several characteristics."""
import random
import sys
import time
from felder import Rationals, GFp, GF2k, gf2_irreducible, GF3k, gf3_irreducible
from verfahren_nn import construct, verify
from rechenprobe_n import run

n = 6
out = open("rechenprobe-n6-ausgabe.txt", "w")
fields = []
Q = Rationals()
fields.append((Q, [Q.from_int(a) for a in range(n)], "Q"))
P = GFp(1000003)
fields.append((P, list(range(n)), "GF(1000003), a_i = 0..5"))
F2 = GF2k(31, gf2_irreducible(31))
fields.append((F2, [0, 1, 2, 3, 4, 5], "GF(2^31), a_i = 0, 1, x, x+1, x^2, x^2+1"))
f3 = gf3_irreducible(13, random.Random(1))
F3 = GF3k(13, f3)
fields.append((F3, [F3.elem(c) for c in ([0], [1], [2], [0, 1], [1, 1], [2, 1])],
               f"GF(3^13) (mod poly {f3}), a_i = 0, 1, 2, x, x+1, x+2"))
for F, alphas, label in fields:
    algo = construct(F, alphas)
    ok = verify(F, algo, n, n)
    out.write(f"# n = {n}: {label}, r = {len(algo)}, decomposition verified: {ok}\n")
    for s in (1, 2):
        t0 = time.time()
        res = run(F, algo, n, s, out)
        print(label, s, {k: res[k] for k in ("l", "h", "dim Q", "rho", "dim N", "delta",
              "dim H(Gamma)", "rk Lbar", "rk Hbar", "rk Phi", "dim common kernel")},
              all(res["checks"].values()), res["(8)"], round(time.time() - t0, 1), flush=True)
    out.flush()
out.close()
