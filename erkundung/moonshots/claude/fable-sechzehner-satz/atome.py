"""Relation types with nine or ten groups (report, section 5).

Enumerates all twin-free sets T of frames such that
  (G) every group has at least two places,
  (L) the places lie on at least six lines,
and the three colours use 3+3+3 or 3+3+4 points, and those with 3+4+4 points and at least ten frames.  Types are counted up to collineations of the
Fano plane and permutations of the colours.  For every type the program prints the group rank,
condition (S) and the data of the universal right space.
"""
import os
import sys
from itertools import combinations, permutations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from relation import groups_of, group_rank, cond_s, lines_hit, universal, equation

POINTS = list(range(1, 8))
GL3 = [(a, b, c) for a in POINTS for b in POINTS if b != a for c in POINTS if c not in (a, b, a ^ b)]
PERMS = list(permutations(range(3)))


def act(g, P):
    out = 0
    for i in range(3):
        if (P >> i) & 1:
            out ^= g[i]
    return out


def canonical(T):
    best = None
    for g in GL3:
        img = [tuple(act(g, P) for P in f) for f in T]
        for s in PERMS:
            cand = tuple(sorted(tuple(f[s[c]] for c in range(3)) for f in img))
            if best is None or cand < best:
                best = cand
    return best


def enumerate_types(sizes, least=6):
    """sizes = (3, s2, s3): colour 1 on a line or on a triangle (representatives), colours 2 and 3 arbitrary.

    Only sets with at least `least` frames are listed."""
    found = {}
    triples = 0
    for S1 in ((1, 2, 3), (1, 2, 4)):
        for S2 in combinations(POINTS, sizes[1]):
            for S3 in combinations(POINTS, sizes[2]):
                triples += 1
                S3s = set(S3)
                F = [(p, q, p ^ q) for p in S1 for q in S2 if p != q and (p ^ q) in S3s]
                for mask in range(1, 1 << len(F)):
                    if bin(mask).count("1") < least:
                        continue
                    T = [F[i] for i in range(len(F)) if mask >> i & 1]
                    if lines_hit(T) < 6:
                        continue
                    g = groups_of(T)
                    if len(g) != sum(sizes) or any(len(v) < 2 for v in g.values()):
                        continue
                    found.setdefault(canonical(T), T)
    return triples, found


def describe(T):
    g = groups_of(T)
    u = universal(T, [equation(mem, c) for (_, c), mem in g.items()])
    return ("|T|=%d groups=%d group rank=%d (S)=%s | universal space: m=%d, endpoint ranks %s (sum %d, total %d), "
            "classes %d of %d, R injective=%s | group sizes %s" % (
                len(T), len(g), group_rank(T), cond_s(T), u["m"], u["rW"], sum(u["rW"]), u["W"],
                u["classes"], len(T), u["injective"], sorted(len(v) for v in g.values())))


def main():
    ok = True
    assert len(GL3) == 168
    # With 3+3+5 points there are at most nine frames; a relation with eleven groups needs ten (report, 5.2).
    for sizes, least, want in (((3, 3, 3), 6, 1), ((3, 3, 4), 6, 1), ((3, 4, 4), 10, 4)):
        triples, found = enumerate_types(sizes, least)
        print("points per colour %s, at least %d frames: %d point triples, types up to symmetry: %d"
              % (sizes, least, triples, len(found)))
        for key in sorted(found, key=lambda k: (len(k), k)):
            print("   frames:", " ".join("%d%d%d" % f for f in key))
            print("  ", describe(found[key]))
        ok &= len(found) == want
    print("all checks passed" if ok else "CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
