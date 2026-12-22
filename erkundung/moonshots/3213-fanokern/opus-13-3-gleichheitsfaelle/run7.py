# Außerhalb der Stufen, ungeprüft, kein Status.
"""w = 7: enumerate colour-2 data (enum7 normal form) and apply the filters of filt.py."""
import sys, json, itertools, time
from filt import survivors
from configs import configs, admissible, l0_list

pp = (int(sys.argv[1]), int(sys.argv[2]))
cs = [S for S in configs(pp) if admissible(S, pp)]
Sm = [(S, {P: l0_list(S, pp).count(P) for P in range(1, 8)}) for S in cs]


def items():
    for s in range(1, 8):
        V = [1 << j for j in range(7)] + [(1 << s) - 1]
        for RJ in itertools.combinations_with_replacement(range(1, 8), s):
            for RK in itertools.combinations_with_replacement(range(1, 8), 7 - s):
                for R7 in range(1, 8):
                    yield list(RJ) + list(RK) + [R7], V


t = time.time()
out = survivors(pp, items(), Sm, 7)
print(json.dumps({"pp": pp, "w": 7, "survivors": len(out), "sec": round(time.time() - t, 1)}))
for S, R, V, r in out[:50]:
    print(json.dumps({"S": S, "R": R, "V": V, "r": r}))
