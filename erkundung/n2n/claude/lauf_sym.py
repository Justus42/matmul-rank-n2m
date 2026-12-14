from felder import Rationals
from verfahren525 import construct
from symmetrie import check
Q = Rationals()
algo = construct(Q, [Q.from_int(a) for a in range(5)])
import sys
out = open("symmetrie-ausgabe.txt", "w")
for s in (1, 2, 3):
    print(check(Q, algo, s, out), flush=True)
