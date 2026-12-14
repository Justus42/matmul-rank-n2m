"""Char 2: the construction needs 5 distinct a_i, so it lives over GF(2^k) (here k = 31,
a_i = 0, 1, x, x+1, x^2 in the polynomial basis), evaluated at a random z in GF(2^31)."""
import time
from felder import GF2k, gf2_irreducible
from verfahren525 import construct, verify
from rechenprobe import run
from symmetrie import check
k = 31
F = GF2k(k, gf2_irreducible(k))
algo = construct(F, [0, 1, 2, 3, 4])
out = open("rechenprobe-ausgabe-char2.txt", "w")
out.write(f"# construction over {F.name} (mod poly {F.mod}), r = {len(algo)}, "
          f"decomposition verified: {verify(F, algo)}\n")
for s in (1, 2, 3):
    res = run(F, algo, s, out)
    print(s, res["l"], res["h"], res["rho"], res["delta"], res["dim H(Gamma)"],
          all(res["checks"].values()), res["(6)"], res["(T)"], flush=True)
for s in (1, 2):
    print(check(F, algo, s, out), flush=True)
out.close()
