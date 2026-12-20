"""Residual case at (m,k) = (13,14): r = (10,7,8), e = (1,0,0), b = 1.
Does the purely combinatorial frame test with one relation exclude it?  We search for a
set F of frames (one merged position per frame, b = 1) satisfying all necessary conditions
used in the report:
  X = groups (point, colour) met by F; every group in X met by >= 2 frames of F
  (a local relation among nonzero endpoints needs two terms);
  at most one line carries no frame of F;
  colour 0 (r = 10, e = 1) is met at exactly 3 points;
  per colour: S_c <= k - D_c^+  i.e. S_0 <= 3, S_1 <= 7 (r = 7), S_2 <= 6 (r = 8);
  N = |F| <= 14 and N >= S - 2 (b = 1 with one excess dimension).
Exhaustive: every frame has its colour-0 point in H, the 3 points met in colour 0;
H is collinear or not (GL3), so F is a subset of 18 candidate frames.
A hit means: the necessary conditions do not exclude the case.  Python 3.10+, stdlib.
"""
import random
from itertools import permutations

PTS = range(1, 8)
LINES = sorted({tuple(sorted((x, y, x ^ y))) for x in PTS for y in PTS if x != y})
FRAMES = [(L, s) for L in LINES for s in permutations(range(3))]


def groups(fr):
    L, s = fr
    return [(P, c) for P, c in zip(L, s)]


def ok(F):
    cnt = {}
    for fr in F:
        for g in groups(fr):
            cnt[g] = cnt.get(g, 0) + 1
    if any(v < 2 for v in cnt.values()):
        return False
    lines = {fr[0] for fr in F}
    if len(lines) < 6:
        return False
    S = [sum(1 for (P, c) in cnt if c == col) for col in range(3)]
    if S[0] != 3 or S[1] > 7 or S[2] > 6:
        return False
    N = len(F)
    return N <= 14 and N >= sum(S) - 2



total = 0
for H in [(1, 2, 3), (1, 2, 4)]:
    cand = [fr for fr in FRAMES if fr[0][fr[1].index(0)] in H]
    assert len(cand) == 18
    hits, Smin = 0, None
    for mask in range(1, 1 << len(cand)):
        if bin(mask).count("1") > 14:
            continue
        F = [cand[i] for i in range(len(cand)) if mask >> i & 1]
        if ok(F):
            hits += 1
            if hits == 1:
                print("H", H, "example:", F)
    print("H", H, "collinear" if H[0] ^ H[1] == H[2] else "noncollinear", "hits", hits)
    total += hits
print("total hits", total)
