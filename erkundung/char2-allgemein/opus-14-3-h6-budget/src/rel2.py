r"""Kernel relations at k <= 4: two independent pure point relations with all
values in K = F2^k cannot both exist (Lemma B, case r0 >= 2).

A relation with values in K is an affine map p -> d + J p (p in A \ 0).  f1 <= 1
(Lemma S) forces: every non-zero vector of K occurs at most at one point among
all values of all relations.  For a 2-dim space of such maps we count
  T0 = dim sum_p p (x) Z_p   (rank of the point tensors in A (x) K, Z_p = span of
                              the values at p of the two relations)
and compare with f_k = 2k - 1 (Lemma S).  Output: number of single relations
with pairwise distinct non-zero values, number of admissible pairs (f1 holds)
and the minimum of T0 - f_k over them; Lemma B needs it > 0 or no pair.

Symmetry: GL(K) x GL(A) acts on the maps and keeps f1 and T0.  The first map is
taken from one representative per orbit; the orbits are separated by the rank of
the values and by whether 0 is a value.
"""
from itertools import product
def maps(k):
    out = []
    vecs = range(1 << k)
    for J in product(vecs, repeat=3):
        for d in vecs:
            vals = []
            for p in range(1, 8):
                v = d
                for i in range(3):
                    if p >> i & 1: v ^= J[i]
                vals.append(v)
            nz = [v for v in vals if v]
            if len(set(nz)) == len(nz) and nz: out.append(tuple(vals))
    return out
def rk(vs):
    piv = {}
    for v in vs:
        while v:
            b = v.bit_length() - 1
            if b in piv: v ^= piv[b]
            else: piv[b] = v; break
    return len(piv)
def tens(p, z, k):
    # p (x) z in A (x) K: block i carries z if coordinate i of p is 1
    return sum(z << (k * i) for i in range(3) if p >> i & 1)
for k in (1, 2, 3, 4):
    M = maps(k); S = set(M)
    reps, seen_orbit = [], set()
    for m in M:
        inv = (rk(m), 0 in m)
        if inv not in seen_orbit: seen_orbit.add(inv); reps.append(m)
    best = None; cnt = 0
    for m1 in reps:
        for m2 in M:
            if m2 == m1: continue
            m3 = tuple(a ^ b for a, b in zip(m1, m2))
            if m3 not in S: continue
            seen, ok = {}, True
            for p in range(7):
                for v in (m1[p], m2[p], m3[p]):
                    if v and seen.setdefault(v, p) != p: ok = False
            if not ok: continue
            T0 = rk([tens(p + 1, z, k) for p in range(7) for z in (m1[p], m2[p])])
            cnt += 1
            x = T0 - (2 * k - 1)
            if best is None or x < best: best = x
    print('k', k, 'single relations', len(M), 'admissible pairs', cnt, 'min T0-f_k', best)
