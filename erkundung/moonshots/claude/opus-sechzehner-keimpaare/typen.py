"""Relation types with ten to fifteen groups (report, section 2).

A type is a frame set F (the frames of a relation after merging twins).  Listed are all F with
  (G)  every group (point, colour) of F has at least two frames,
  (L)  F meets at least six lines,
  (E)  gamma(F) >= 10 groups and max(9, gamma - 1) <= |F|,
and |F| <= 14 (report, section 1: |F| <= 32 - 9 - 9).  Then gamma <= 15.
The search runs over the point sets S_1, S_2, S_3 of the three colours (S_1 one representative
per GL_3-orbit, S_2 and S_3 arbitrary) and chooses frames by backtracking over the groups.
Types are counted up to G = GL_3(F_2) x S_3 (order 1008).
"""
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fano import (FRAMES, FRAME_INDEX, MUTATION, POINTS, images, popcount, members, groups, n_lines,
                  fable_key, group_equation, rank, universal)

MAX_FRAMES = 14
MIN_GROUP = 3 if MUTATION == "G3" else 2
MIN_LINES = 7 if MUTATION == "L7" else 6
# one point set per GL_3-orbit of subsets of size 3..7 (line, triangle; affine plane, line + point; ...)
S1_REPS = [(1, 2, 3), (1, 2, 4), (4, 5, 6, 7), (1, 2, 3, 4), (1, 2, 3, 4, 5), (1, 2, 3, 4, 5, 6),
           (1, 2, 3, 4, 5, 6, 7)]


def gamma(mask):
    return len(groups(mask))


def admissible(mask):
    g = groups(mask)
    return (all(len(v) >= MIN_GROUP for v in g.values()) and n_lines(mask) >= MIN_LINES
            and len(g) >= 10 and popcount(mask) >= max(9, len(g) - 1) and popcount(mask) <= MAX_FRAMES)


def enumerate_types():
    """Returns (reps, orbit): reps = sorted list of orbit representatives (least mask of the orbit),
    orbit = dict frame set -> its representative, for all admissible frame sets."""
    orbit = {}
    reps = []
    for S1 in S1_REPS:
        for s2 in range(3, 8):
            for S2 in combinations(POINTS, s2):
                for s3 in range(3, 8):
                    g = len(S1) + s2 + s3
                    if g < 10 or g > MAX_FRAMES + 1:
                        continue
                    for S3 in combinations(POINTS, s3):
                        _search(S1, S2, S3, g, orbit, reps)
    reps.sort(key=lambda r: (gamma(r), popcount(r), r))
    return reps, orbit


def _search(S1, S2, S3, g, orbit, reps):
    S3s = set(S3)
    cand = [FRAME_INDEX[(p, q, p ^ q)] for p in S1 for q in S2 if p != q and (p ^ q) in S3s]
    req = []
    for c, S in enumerate((S1, S2, S3)):
        for p in S:
            m = 0
            for i in cand:
                if FRAMES[i][c] == p:
                    m |= 1 << i
            if popcount(m) < MIN_GROUP:
                return
            req.append(m)
    lo = max(9, g - 1)

    def rec(chosen, avail, cnt):
        best, best_n = None, 99
        for r in req:
            have = popcount(r & chosen)
            if have >= MIN_GROUP:
                continue
            av = popcount(r & avail)
            if have + av < MIN_GROUP:
                return
            if av < best_n:
                best, best_n = r, av
        if best is None:
            rest = members(avail)
            for k in range(0, len(rest) + 1):
                if cnt + k > MAX_FRAMES:
                    break
                if cnt + k < lo:
                    continue
                for sub in combinations(rest, k):
                    mask = chosen
                    for i in sub:
                        mask |= 1 << i
                    if n_lines(mask) < MIN_LINES or mask in orbit:
                        continue
                    imgs = images(mask)
                    rep = min(imgs)
                    for x in imgs:
                        orbit[x] = rep
                    reps.append(rep)
            return
        if cnt >= MAX_FRAMES:
            return
        low = (best & avail) & -(best & avail)
        rec(chosen | low, avail & ~low, cnt + 1)
        rec(chosen, avail & ~low, cnt)

    rec(0, sum(1 << i for i in cand), 0)


def type_names(reps):
    """Names gamma.frames.i, i counted within (gamma, frames) in the order of reps."""
    names = {}
    seen = {}
    for r in reps:
        key = (gamma(r), popcount(r))
        seen[key] = seen.get(key, 0) + 1
        names[r] = "%d.%d.%d" % (key + (seen[key],))
    return names


def group_rank(mask):
    eqs = []
    pos = {i: k for k, i in enumerate(members(mask))}
    for (_, c), mem in groups(mask).items():
        eqs.append(group_equation([pos[i] for i in mem], c))
    return rank(eqs)


def single_universal(mask):
    fr = [FRAMES[i] for i in members(mask)]
    pos = {i: k for k, i in enumerate(members(mask))}
    eqs = [group_equation([pos[i] for i in mem], c) for (_, c), mem in groups(mask).items()]
    return universal(fr, eqs)


def fable_reference_lines():
    """Frame lists of the types with ten and eleven groups in fable-sechzehner-satz/referenz.txt."""
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "..", "fable-sechzehner-satz", "referenz.txt")
    if not os.path.exists(path):
        return None
    out = []
    with open(path) as fh:
        for line in fh:
            if line.startswith("== keimpaare.py"):
                break
            if line.strip().startswith("frames:"):
                out.append(line.strip()[len("frames:"):].strip())
    return out[1:]          # drop the seven-frame type (nine groups)


def main():
    reps, orbit = enumerate_types()
    names = type_names(reps)
    print("admissible frame sets: %d, types (orbits under G): %d" % (len(orbit), len(reps)))
    table = {}
    for r in reps:
        key = (gamma(r), popcount(r))
        n, s = table.get(key, (0, 0))
        table[key] = (n + 1, s + len(images(r)))
    for key in sorted(table):
        print("   groups %2d, frames %2d: %4d types, %6d frame sets" % (key + table[key]))
    ok = len(orbit) == sum(v[1] for v in table.values())
    bad_rank = [names[r] for r in reps if group_rank(r) != gamma(r) - 1]
    print("types with group rank != groups - 1:", len(bad_rank))
    fails = sum(1 for r in reps if not (single_universal(r)["classes"] == popcount(r)
                                         and single_universal(r)["injective"]))
    print("types whose own universal space has dependent classes or a non-injective R:", fails)
    mine = []
    for r in reps:
        if gamma(r) <= 13:
            u = single_universal(r)
            key = fable_key(r)
            line = " ".join("%d%d%d" % f for f in key)
            if gamma(r) <= 11:
                mine.append(line)
            print("   %-8s frames: %s" % (names[r], line))
            print("            groups %d, group rank %d, lines %d, orbit %d, universal m %d, endpoint rank %d, "
                  "classes %d of %d, R injective %s, group sizes %s"
                  % (gamma(r), group_rank(r), n_lines(r), len(images(r)), u["dim"], u["ends"], u["classes"],
                     popcount(r), u["injective"], sorted(len(v) for v in groups(r).values())))
    fab = fable_reference_lines()
    if fab is not None:
        same = sorted(fab) == sorted(mine)
        print("types with ten and eleven groups equal to those of fable-sechzehner-satz/atome.py:", same)
        ok &= same
    ok &= not bad_rank and table.get((10, 9), (0,))[0] == 1
    print("all checks passed" if ok else "CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
