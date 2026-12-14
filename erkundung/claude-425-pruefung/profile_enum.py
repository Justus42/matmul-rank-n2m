#!/usr/bin/env python3
"""Enumerate all integer star profiles (rho, l, h, delta) for a hypothetical
length-31 decomposition of <4,2,5>, together with the possible dimensions of
the common kernel D.  Derived independently from Yang (arXiv:2609.14393v3):

  n = 4, m = 5, r = 31, dim U = m = 5, dim ker W = r - n*m = 11,
  dim Q = dim ker W / J = r - (n+1)*m = 6, d = n - 1 = 3 directions.

Conditions used (each with its source):
  (Y1)  Yang Eq. (1): (n-1)*m + h <= l + (n-1)*dimQ           -> h <= l + 3
  (Y11) Yang Lemma 11 (skew augmentation, d=3): h >= l
  (Y14) Yang Lemma 14 (m >= n): rho >= n-1 = 3
  (Y15) Yang Lemma 15 (rank tightness): l <= 3*rho, equality only if rho = m
  (DIM) rho <= min(dim U, dim Q), rho <= l <= dim Q, h <= 3*dim U, h <= 3*dimQ
  (S)   star with delta: h >= 2*rho + delta + ceil((l - rho)/2)
        (star w=0 has dim 2*rho + delta; projection of H to the last two
         components mod I has rank b >= (l - rho)/2, b integer)
  (DEL) 0 <= delta <= min(2*dim N, dimQ - ?) with dim N = m - rho;
        delta <= dim of im L = l (F2(N)+F3(N) lies in im L)
For D = ker(N -> Q+Q, u -> (F2 u, F3 u)) the stacked map has rank s with
  delta = 0  -> s = 0;
  delta > 0  -> max(1, ceil(delta/2)) <= s <= min(dim N, 2*delta),
and dim D = dim N - s.  Further (not needed for the list, only reported):
  (Z0) dim D <= m - n + 1 = 2            (nonsingular bilinear map, Satz Z0)
  (K)  d = dim D > 0  ->  3d + 1 <= 15 - h  (Koszul tuples in ker H)
  (T)  dim D <= 1                          (triple chain, if accepted)
The enumeration runs over a generous box and applies only the conditions."""
from math import ceil

n, m, r = 4, 5, 31
dimU, dimKW = m, r - n * m
dimQ = dimKW - m
assert (dimU, dimKW, dimQ) == (5, 11, 6)

profiles = []
for rho in range(0, 10):
    for l in range(0, 20):
        for h in range(0, 40):
            for delta in range(0, 20):
                dimN = dimU - rho
                if dimN < 0:
                    continue
                ok = True
                ok &= (n - 1) * m + h <= l + (n - 1) * dimQ          # (Y1)
                ok &= h >= l                                          # (Y11)
                ok &= rho >= n - 1                                    # (Y14)
                ok &= l <= 3 * rho and (l < 3 * rho or rho == m)      # (Y15)
                ok &= rho <= min(dimU, dimQ) and rho <= l <= dimQ     # (DIM)
                ok &= h <= 3 * dimU and h <= 3 * dimQ                 # (DIM)
                ok &= h >= 2 * rho + delta + ceil((l - rho) / 2)      # (S)
                ok &= delta <= min(2 * dimN, dimQ, l)                 # (DEL)
                if ok:
                    profiles.append((rho, l, h, delta, dimN))

# cross-check: (S) in the integer form of the star file, 2h >= 3 rho + l + 2 delta
for (rho, l, h, delta, dimN) in profiles:
    assert 2 * h >= 3 * rho + l + 2 * delta

def kernel_dims(delta, dimN):
    if delta == 0:
        return [dimN]
    smin, smax = max(1, ceil(delta / 2)), min(dimN, 2 * delta)
    return sorted({dimN - s for s in range(smin, smax + 1)})

print("rho l h delta dimN | dimD (lin. algebra) | after (Z0) | after (K) | after (T)")
for p in sorted(profiles):
    rho, l, h, delta, dimN = p
    ds = kernel_dims(delta, dimN)
    z0 = [d for d in ds if d <= m - n + 1]
    kk = [d for d in z0 if d == 0 or 3 * d + 1 <= 15 - h]
    tt = [d for d in kk if d <= 1]
    print(f"{rho:3d} {l:1d} {h:2d} {delta:5d} {dimN:4d} | {str(ds):19s} | {str(z0):10s} | {str(kk):9s} | {tt}")
print("number of integer profiles:", len(profiles))

# Comparison with the table of erkundung/chatgpt-425-sternprofile.md, Section 3
table = {(3, 3, 6, 0), (3, 4, 7, 0), (3, 5, 7, 0), (3, 5, 8, 0), (3, 5, 8, 1),
         (3, 6, 8, 0), (3, 6, 9, 0), (3, 6, 9, 1), (4, 6, 9, 0)}
mine = {p[:4] for p in profiles}
print("missing in file :", sorted(mine - table))
print("extra in file   :", sorted(table - mine))

# Sensitivity: drop the conditions that the star file does not name explicitly
# ((Y11), (Y15), (DEL) and the h-upper bounds) -- the list must not change.
loose = set()
for rho in range(0, 10):
    for l in range(0, 20):
        for h in range(0, 40):
            for delta in range(0, 20):
                if (n - 1) * m + h <= l + (n - 1) * dimQ and rho >= 3 and rho <= 5 \
                        and rho <= l <= dimQ and 2 * h >= 3 * rho + l + 2 * delta:
                    loose.add((rho, l, h, delta))
print("loose list equals strict list:", loose == mine)
