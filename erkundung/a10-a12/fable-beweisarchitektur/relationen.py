"""Small relations among rank two terms (report, section 5).

A term on a Fano line with a bijection of its three points onto the three
colours is a frame (P_0, P_1, P_2).  A relation is modelled by a multiset T
of frames.  Its groups are the classes of terms with the same point at the
same colour.  Necessary conditions for a minimal relation:

  (L) the terms lie on at least six different lines;
  (G) no group has exactly one term;
  (S) for every non-empty T' inside T the formal rank rho(T') of the group
      relations with all members in T' is at most |T'| - 1, and at most
      |T| for T' = T.

Part 1 enumerates all multisets with at most eight frames under (L) and
checks (G) and (S); line patterns are taken up to the collineation group.
Part 2 is the positive control: the minimal relations of the binary
algorithms of length 5m - 1 for m = 16, 17, 18 satisfy (L), (G) and (S).
Python 3.10+, standard library.  Only input factors are read.
"""
import sys
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product

from gf2 import rank
from binaer_woerterbuch import load, colour_values
from struktur import kernel, on_line, POINTS

LINE = {n: [p for p in POINTS if on_line(n, p)] for n in POINTS}
FRAMES = {n: list(permutations(LINE[n])) for n in POINTS}


def groups_of(frames):
    out = {}
    for i, frame in enumerate(frames):
        for c in range(3):
            out.setdefault((frame[c], c), []).append(i)
    return out


def formal_rank(members):
    """Rank of the relations sum_{i in group} x_{i,c} with x_{i,2} = x_{i,0} + x_{i,1}."""
    vecs = []
    for (_, c), mem in members:
        v = 0
        for i in mem:
            v ^= (1, 2, 3)[c] << (2 * i)
        vecs.append(v)
    return rank(vecs)


def cond_s(frames, groups):
    n = len(frames)
    full = (1 << n) - 1
    masks = [(sum(1 << i for i in mem), key, mem) for key, mem in groups.items()]
    for sub in range(1, full + 1):
        inside = [(key, mem) for mask, key, mem in masks if mask & ~sub == 0]
        if inside and formal_rank(inside) > bin(sub).count("1") - 1 + (sub == full):
            return False
    return True


def components(n, groups):
    root = list(range(n))

    def find(x):
        while root[x] != x:
            x = root[x]
        return x

    for mem in groups.values():
        for i in mem[1:]:
            root[find(i)] = find(mem[0])
    return len({find(i) for i in range(n)})


def has_triangle(n, groups):
    """Three terms that pairwise form a group of exactly two terms."""
    pairs = {tuple(mem) for mem in groups.values() if len(mem) == 2}
    return any((a, b) in pairs and (a, c) in pairs and (b, c) in pairs
               for a, b, c in combinations(range(n), 3))


def enumerate_pattern(label, mult):
    total = 0
    few = triangle = 0
    stats = Counter()
    lines = [n for n in POINTS if mult.get(n)]
    options = [list(combinations_with_replacement(FRAMES[n], mult[n])) for n in lines]
    for choice in product(*options):
        total += 1
        frames = [f for part in choice for f in part]
        groups = groups_of(frames)
        if any(len(mem) == 1 for mem in groups.values()):
            continue
        ok = cond_s(frames, groups)
        stats[(len(groups), components(len(frames), groups), ok)] += 1
        if len(groups) <= len(frames) + 1:
            few += 1
            triangle += has_triangle(len(frames), groups)
    passed_g = sum(stats.values())
    passed_s = sum(v for (_, _, ok), v in stats.items() if ok)
    detail = ", ".join(f"groups={g} comps={c}: {v}" for (g, c, _), v in sorted(stats.items()))
    print(f"{label}: multisets={total} pass (G)={passed_g} pass (G)+(S)={passed_s}"
          + (f"  [{detail}]" if detail else ""))
    if few:
        print(f"    at most |T|+1 groups: {few}, of these with a triangle of two-term groups: {triangle}")
    return passed_s


def part1():
    # Lines are named by their normal vectors 1..7; line 1 is the omitted line.
    single = {n: 1 for n in POINTS}
    patterns = [
        ("6 terms, 6 lines", {n: 1 for n in range(2, 8)}),
        ("7 terms, 7 lines", single),
        ("7 terms, 6 lines, one double line", {2: 2, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1}),
        ("8 terms, 7 lines, one double line", dict(single) | {1: 2}),
        ("8 terms, 6 lines, one triple line", {2: 3, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1}),
        ("8 terms, 6 lines, two double lines through a point of the omitted line",
         {2: 2, 3: 2, 4: 1, 5: 1, 6: 1, 7: 1}),
        ("8 terms, 6 lines, two double lines forming a triangle with the omitted line",
         {2: 2, 4: 2, 3: 1, 5: 1, 6: 1, 7: 1}),
    ]
    return sum(enumerate_pattern(label, mult) for label, mult in patterns)


def part2():
    good = True
    base = "erkundung/katalog-export/bausteine/"
    for name in ("3x2x16-r79-gf2-binaryTerms16.json", "3x2x17-r84-gf2-terms17.json",
                 "3x2x18-r89-gf2-binaryTerms18.json"):
        m, terms = load(base + name)
        omega, slots = [], {}
        for cols, rows in terms:
            left, right = colour_values(cols, rows)
            if all(left):
                omega.append((tuple(left), right))
                for c in range(3):
                    slots.setdefault((left[c], c), len(slots))
        cols = [sum(right[c] << (slots[(left[c], c)] * m) for c in range(3))
                for left, right in omega]
        lam = kernel(cols)
        members = []
        for sel in range(1, 1 << len(lam)):
            t = 0
            for i, v in enumerate(lam):
                if sel >> i & 1:
                    t ^= v
            members.append(t)
        minimal = [t for t in members if not any(s != t and s & ~t == 0 for s in members)]
        sizes = sorted(bin(t).count("1") for t in members)
        for t in minimal:
            frames = [omega[i][0] for i in range(len(omega)) if t >> i & 1]
            groups = groups_of(frames)
            hit = {n for f in frames for n in POINTS if all(on_line(n, p) for p in f)}
            ok = (len(hit) >= 6 and min(len(g) for g in groups.values()) >= 2
                  and cond_s(frames, groups))
            good &= ok
            print(f"{name}: minimal relation with {len(frames)} terms, lines={len(hit)}, "
                  f"groups={len(groups)}, (L)(G)(S)={ok}")
        print(f"{name}: m={m} Omega={len(omega)} dim Lambda={len(lam)} relation sizes={sizes}")
        good &= min(sizes) >= 9
    return good


def main():
    survivors = part1()
    print("relations with at most eight terms under (L), (G), (S):", survivors)
    good = part2() and survivors == 0
    print("all checks passed" if good else "CHECK FAILED")
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
