"""Two relations of seed type (report, section 6).

T1 has the frame set of the seed, T2 the frame set of an image of the seed (168 images under
collineations and colour permutations).  A merged place is a pair (frame, pattern), pattern
A = in T1 only, B = in T2 only, C = in both.  For every choice of patterns on the common frames
the third relation T3 = T1 + T2 must satisfy (G) and (L) and have at least ten groups.
For all remaining configurations whose block count gives group rank at most 17 the program
builds the universal right space and tests whether the classes of the merged places are
independent modulo the endpoint tensors and whether all R_t are injective.
"""
import os
import sys
from collections import Counter
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from atome import GL3, PERMS, act
from relation import groups_of, lines_hit, universal

SEED = frozenset((g, h, g ^ h) for g in (1, 2, 3) for h in (5, 6, 7))
PATTERNS = [("C",), ("A", "B"), ("A", "C"), ("B", "C"), ("A", "B", "C")]
MEMBER = {"A": (1, 0, 1), "B": (0, 1, 1), "C": (1, 1, 0)}


def seed_images():
    out = set()
    for g in GL3:
        img = [tuple(act(g, P) for P in f) for f in SEED]
        for s in PERMS:
            out.add(frozenset(tuple(f[s[c]] for c in range(3)) for f in img))
    return out


def equations(typed):
    eqs = []
    for w in range(3):
        blocks = {}
        for i, (f, p) in enumerate(typed):
            if MEMBER[p][w]:
                for c in range(3):
                    blocks.setdefault((f[c], c), []).append(i)
        for (_, c), mem in blocks.items():
            v = 0
            for i in mem:
                v ^= (1, 2, 3)[c] << (2 * i)
            eqs.append(v)
    return eqs


def main():
    images = seed_images()
    print("frame sets of seed type:", len(images))
    total = small = 0
    ranks = Counter()
    stat = Counter()
    survivors = 0
    for s2 in images:
        common = sorted(SEED & s2)
        only1 = sorted(SEED - s2)
        only2 = sorted(s2 - SEED)
        for pat in product(PATTERNS, repeat=len(common)):
            typed = ([(f, "A") for f in only1] + [(f, "B") for f in only2]
                     + [(f, p) for f, ps in zip(common, pat) for p in ps])
            T3 = sorted({f for f, p in typed if p in "AB"})
            if not T3:
                continue
            g3 = groups_of(T3)
            if any(len(v) < 2 for v in g3.values()) or lines_hit(T3) < 6 or len(g3) < 10:
                continue
            total += 1
            blocks = {}
            for f, p in typed:
                for c in range(3):
                    blocks.setdefault((f[c], c), set()).add(p)
            rho = sum(1 if len(v) == 1 else 2 for v in blocks.values()) - 2
            ranks[rho] += 1
            if rho > 17:
                continue
            small += 1
            u = universal([f for f, _ in typed], equations(typed))
            independent = u["classes"] == len(typed)
            stat[(u["rho"], len(typed), u["m"], independent, u["injective"])] += 1
            survivors += independent and u["injective"]
    print("configurations with admissible third relation (at least ten groups):", total)
    print("block count minus two (group rank if only two relations):",
          ", ".join("%d: %d" % kv for kv in sorted(ranks.items())))
    print("configurations with block count minus two <= 17:", small)
    for key in sorted(stat):
        print("   group rank %d, merged places %d, universal m %d, classes independent %s, R injective %s: %d"
              % (key + (stat[key],)))
    print("configurations with group rank <= 17, independent classes and injective R:", survivors)
    ok = survivors == 0 and len(images) == 168 and min(ranks) == 17
    print("all checks passed" if ok else "CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
