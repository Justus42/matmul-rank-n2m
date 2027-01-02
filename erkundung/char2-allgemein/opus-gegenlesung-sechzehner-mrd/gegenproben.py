"""Controls for the certificate: it must not close where a real algorithm forbids it."""
import itertools, time, sys
import gf2
from zertifikat import certificate

def span_masks(H):
    out = set()
    for x in range(1, 1 << len(H)):
        v = 0
        for i in range(len(H)):
            if (x >> i) & 1:
                v ^= H[i]
        out.add(v)
    return out

def is_mrd(H):
    return all(gf2.rank([v & 7, v >> 3]) == 2 for v in span_masks(H))

print("H = all of GF(2)^6 (no restriction):")
f, _ = certificate(None, verbose=True, rounds=3)
print("  => final", f)
print("H = <17,34,28,1> (dim 4):")
f, _ = certificate([17, 34, 28, 1], verbose=True, rounds=3)
print("  => final", f)
print("H = <1> (rank-one direction):")
f, _ = certificate([1], verbose=True, rounds=3)
print("  => final", f)
print("H = <17> (one rank-two direction):")
f, _ = certificate([17], verbose=True, rounds=3)
print("  => final", f)
print("Report masks without the optional line masks (MASK_C = 0):")
f, _ = certificate([17, 34, 28], mask_c=(0, 0, 0), verbose=True)
print("  => final", f)

# all 3-dimensional subspaces of GF(2)^6
t0 = time.time()
seen = set()
res = {True: [0, 0], False: [0, 0]}
for a, b, c in itertools.combinations(range(1, 64), 3):
    if gf2.rank([a, b, c]) < 3:
        continue
    key = frozenset(span_masks([a, b, c]))
    if key in seen:
        continue
    seen.add(key)
    H = gf2.basis([a, b, c])
    f, _ = certificate(H, verbose=False, rounds=1)
    res[is_mrd(H)][0 if f == 0 else 1] += 1
print("all 3-dim H in GF(2)^6:", len(seen))
print("  MRD     : closes %d, does not close %d" % tuple(res[True]))
print("  not MRD : closes %d, does not close %d" % tuple(res[False]))
print("  (seconds %.0f)" % (time.time() - t0), file=sys.stderr)
