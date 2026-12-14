"""(7), (S), (9) and the rank of the quadric map for the n = 6 construction."""
from felder import Rationals, GF2k, gf2_irreducible
from verfahren_nn import construct
from symmetrie_n import check
out = open("symmetrie-n6-ausgabe.txt", "w")
Q = Rationals()
F2 = GF2k(31, gf2_irreducible(31))
for F, al in ((Q, [Q.from_int(a) for a in range(6)]), (F2, [0, 1, 2, 3, 4, 5])):
    algo = construct(F, al)
    for s in (1, 2):
        print(check(F, algo, s, out, n=6), flush=True)
out.close()
