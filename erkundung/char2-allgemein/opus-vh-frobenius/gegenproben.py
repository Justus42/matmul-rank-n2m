"""Deliberately falsified inputs or claims; each must be detected.  Exit code 1 otherwise."""
import random
import sys

import gf
import rahmen
from daten import T5
from pruefe import S0, poly_check, kos0_in_V0perp

results = []

# G1: flip one right bit in toy T5; the twisted transporters of T5 must stop being transporters.
m, places = T5
F = rahmen.Frame(places, m, S0, d=2)
bad = list(places)
p, q, u, v = bad[0]
bad[0] = (p, q, u ^ 1, v)
results.append(("G1 flipped bit kills the twisted transporters",
                all(not poly_check(bad, m, g, 2) for g in F.twisted)))

# G2: a reducible modulus (x^64 + 1) must fail Rabin's test.
results.append(("G2 reducible modulus rejected", not gf.check_modulus((1 << 64) | 1)))

# G3: the Frobenius test against the colour s0 itself (instead of s0^2) must report no defect.
def defect_at(F, G, s):
    c = 0
    for (p, q, u, v) in F.places:
        if any(rahmen.cross(rahmen.apply_G(G, rahmen.kval(u, v, s, F.m), F.m), rahmen.kvec(p, q, s))):
            c += 1
    return c
results.append(("G3 Frobenius test is not trivially positive",
                all(defect_at(F, G, S0) == 0 for G in F.Mbasis)
                and any(F.frobenius_defect(G) > 0 for G in F.Mbasis)))

# G4: adding a random binary non-transporter to the colour-independent basis must break Kos0 in V0^perp.
rng = random.Random(5)
G = rahmen.Frame(places, m, S0, d=0)
extra = rng.getrandbits(3 * m)
G.G0 = list(G.G0) + [extra]
results.append(("G4 non-transporter detected by Kos0 in V0^perp", not kos0_in_V0perp(G)))

# G5: the claim 'placewise saturation over K forces n = n0' must be refuted by T5.
results.append(("G5 saturation without binarity does not force n = n0",
                F.sat_K and F.n_lower == F.n_upper and F.n_lower > F.n0))

for name, ok in results:
    print("%s: %s" % (name, "erkannt" if ok else "NICHT erkannt"))
if not all(ok for _, ok in results):
    sys.exit(1)
