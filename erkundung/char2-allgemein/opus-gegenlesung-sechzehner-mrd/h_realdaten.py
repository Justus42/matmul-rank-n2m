"""For every 3-dim H in GF(2)^6: on the real algorithms, dim C_H and the rank of the
defect map. Wherever dim C_H > Delta_Omega, the certificate for that H must not close
(otherwise the argument of section 3 would contradict a real algorithm)."""
import itertools
import gf2
from verfahren import inputs, analyse
from zertifikat import certificate


def span_masks(H):
    out = set()
    for x in range(1, 1 << len(H)):
        v = 0
        for i in range(len(H)):
            if (x >> i) & 1:
                v ^= H[i]
        out.add(v)
    return frozenset(out)


allH = {}
for a, b, c in itertools.combinations(range(1, 64), 3):
    if gf2.rank([a, b, c]) < 3:
        continue
    key = span_masks([a, b, c])
    if key not in allH:
        allH[key] = gf2.basis([a, b, c])
print("3-dim subspaces H:", len(allH))
data = [analyse(n, m, p, verbose=False) for n, m, p in inputs()]
must_fail = set()
for H in allH.values():
    for o in data:
        CH = o["_CH_of"](H)
        dv = [o["_defect"](x) for x in CH]
        rk = gf2.rank(dv)
        if len(CH) > o["DeltaOmega"]:
            must_fail.add(tuple(H))
        if rk < len(CH):
            must_fail.add(tuple(H))
print("H with dim C_H > Delta_Omega or a non-injective defect map on some real algorithm:", len(must_fail))
closes = 0
for H in sorted(must_fail):
    f, _ = certificate(list(H), verbose=False)
    if f == 0:
        closes += 1
        print("  CONTRADICTION: certificate closes for H =", H)
print("of these, the certificate closes for:", closes)
MRD = (17, 34, 28)
print("H = <17,34,28> among them:", tuple(gf2.basis(list(MRD))) in must_fail)
