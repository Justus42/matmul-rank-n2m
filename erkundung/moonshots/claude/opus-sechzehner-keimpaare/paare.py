"""Pairs of relations for m <= 15 (report, sections 3 and 4).

Setting (report, section 1): tight, point-direct binary scheme of length 5m - 1 with m <= 15.  Then
b = 2, l = 0, and the three relations T_1, T_2, T_3 = T_1 + T_2 have types from typen.py.  Every
place of the support lies in exactly two of them.  A merged place is a pair (frame, pattern) with
pattern A (in T_1 and T_3), B (in T_2 and T_3) or C (in T_1 and T_2).  With M merged places,
  M <= |Omega| = m + 1 <= 16,   group rank rho <= m + 2 <= 17   (price balance D).
Ordering the relations by frame count, |F_1| <= 10 and |F_2| <= 11; F_1 runs over the type
representatives, F_2 over all admissible frame sets, the patterns over the common frames.
For rho <= 17 the program builds the universal right space and tests whether the classes of the
merged places are independent modulo the endpoint tensors and every R is injective, and gives for
each failure a certificate (a set of merged places whose class sum lies in the endpoint span).
"""
import os
import sys
from collections import Counter, defaultdict
from itertools import combinations, product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fano import FRAMES, MUTATION, popcount, members, group_equation, rank, reduced, universal
from typen import enumerate_types, type_names, gamma

MAX_M = 16                                   # merged places, m = 15
MAX_RHO = 16 if MUTATION == "bound-16" else 17
PATTERNS = [("C",), ("A", "B"), ("A", "C"), ("B", "C"), ("A", "B", "C")]
if MUTATION == "pattern-noABC":
    PATTERNS = PATTERNS[:4]
IN = {"A": (1, 0, 1), "B": (0, 1, 1), "C": (1, 1, 0)}      # membership in T_1, T_2, T_3


def equations(typed):
    eqs = []
    for w in range(3):
        blocks = defaultdict(list)
        for p, (f, pat) in enumerate(typed):
            if IN[pat][w]:
                for c in range(3):
                    if MUTATION == "rank-no-colour3" and c == 2:
                        continue
                    blocks[(FRAMES[f][c], c)].append(p)
        for (_, c), mem in blocks.items():
            eqs.append(group_equation(mem, c))
    return eqs


def describe(typed):
    """Merged places as frame (points in colours 1, 2, 3) followed by the pattern."""
    return " ".join("%d%d%d%s" % (FRAMES[f] + (p,)) for f, p in typed)


def certificate(typed, eqs):
    """A set of merged places whose classes sum into the span of the endpoint tensors, or None."""
    frames = [FRAMES[f] for f, _ in typed]
    n = len(frames)
    piv = reduced(eqs)
    free = [j for j in range(2 * n) if j not in piv]
    idx = {j: k for k, j in enumerate(free)}
    image = [0] * (2 * n)
    for j in free:
        image[j] = 1 << idx[j]
    for h, row in piv.items():
        v, img = row ^ (1 << h), 0
        while v:
            b = v & -v
            img ^= 1 << idx[b.bit_length() - 1]
            v ^= b
        image[h] = img
    dim = len(free)
    vals = [(image[2 * p], image[2 * p + 1], image[2 * p] ^ image[2 * p + 1]) for p in range(n)]

    def tens(point, v):
        return sum(v << (a * dim) for a in range(3) if (point >> a) & 1)

    ends = [tens(f[c], vals[p][c]) for p, f in enumerate(frames) for c in range(3)]
    classes = [tens(f[0], vals[p][1]) for p, f in enumerate(frames)]
    # eliminate: endpoints first, then classes with a tag of which classes were used
    shift = 3 * dim
    piv2 = {}
    for v in ends:
        while v:
            h = v.bit_length() - 1
            if h in piv2:
                v ^= piv2[h]
            else:
                piv2[h] = v
                break
    for p, v in enumerate(classes):
        v |= 1 << (shift + p)
        while v & ((1 << shift) - 1):
            h = (v & ((1 << shift) - 1)).bit_length() - 1
            if h in piv2:
                v ^= piv2[h]
            else:
                piv2[h] = v
                break
        if not v & ((1 << shift) - 1):
            sel = [q for q in range(n) if (v >> (shift + q)) & 1]
            # independent re-check: class sum lies in the endpoint span
            s = 0
            for q in sel:
                s ^= classes[q]
            assert sel and rank(ends + [s]) == rank(ends)
            return sel
    return None


def main():
    reps, orbit = enumerate_types()
    names = type_names(reps)
    keims = {r for r in reps if gamma(r) == 10}
    first = [r for r in reps if popcount(r) <= 10]
    second = [x for x in orbit if popcount(x) <= 11]
    print("type representatives with at most 10 frames (F_1): %s" % " ".join(names[r] for r in first))
    print("admissible frame sets with at most 11 frames (F_2): %d" % len(second))
    pairs = configs = 0
    by_rho_m = Counter()
    by_keims = defaultdict(list)
    by_triple = defaultdict(list)
    example = {}
    low = []
    for F1 in first:
        for F2 in second:
            if popcount(F2) < popcount(F1):
                continue
            common = F1 & F2
            sym = F1 ^ F2
            union = popcount(sym) + popcount(common)
            if union > MAX_M:
                continue
            pairs += 1
            cl = members(common)
            budget = MAX_M - union
            need = max(0, popcount(F2) - popcount(sym))
            for k in range(need, min(budget, len(cl)) + 1):
                for sub in combinations(range(len(cl)), k):
                    for subpat in product(range(1, len(PATTERNS)), repeat=k):
                        pat = [0] * len(cl)
                        for j, q in zip(sub, subpat):
                            pat[j] = q
                        M = popcount(sym) + sum(len(PATTERNS[q]) for q in pat)
                        if M > MAX_M:
                            continue
                        F3 = sym
                        for f, q in zip(cl, pat):
                            if q:
                                F3 |= 1 << f
                        if F3 not in orbit or popcount(F3) < popcount(F2):
                            continue
                        typed = ([(f, "A") for f in members(F1 & ~F2)] + [(f, "B") for f in members(F2 & ~F1)]
                                 + [(f, x) for f, q in zip(cl, pat) for x in PATTERNS[q]])
                        rho = rank(equations(typed))
                        trip = tuple(sorted((names[orbit[F]] for F in (F1, F2, F3)),
                                            key=lambda s: tuple(map(int, s.split(".")))))
                        nk = sum(orbit[F] in keims for F in (F1, F2, F3))
                        configs += 1
                        by_rho_m[(rho, M)] += 1
                        by_keims[nk].append(rho)
                        by_triple[trip].append((rho, M))
                        example.setdefault(trip, typed)
                        if rho <= MAX_RHO:
                            low.append((trip, nk, rho, typed))
    print("pairs (F_1, F_2) with at most %d frames together: %d" % (MAX_M, pairs))
    print("configurations with admissible T_3 and at most %d merged places: %d" % (MAX_M, configs))
    for (rho, M), n in sorted(by_rho_m.items()):
        print("   group rank %d, merged places %d: %d" % (rho, M, n))
    for nk in sorted(by_keims):
        v = by_keims[nk]
        print("   relations of seed type %d: %d configurations, group rank %d to %d" % (nk, len(v), min(v), max(v)))
    print("type triples that occur: %d" % len(by_triple))
    for trip in sorted(by_triple, key=lambda t: [tuple(map(int, s.split("."))) for s in t]):
        v = by_triple[trip]
        print("   %-26s %5d configurations, group rank %d to %d, merged places %d to %d"
              % (" + ".join(trip), len(v), min(r for r, _ in v), max(r for r, _ in v),
                 min(M for _, M in v), max(M for _, M in v)))
    print("configurations with group rank <= %d: %d" % (MAX_RHO, len(low)))
    stat = Counter()
    survivors = 0
    cert_sizes = Counter()
    for trip, nk, rho, typed in low:
        u = universal([FRAMES[f] for f, _ in typed], equations(typed))
        good = u["classes"] == len(typed) and u["injective"]
        stat[(" + ".join(trip), nk, rho, len(typed), u["dim"], u["classes"] == len(typed), u["injective"])] += 1
        survivors += good
        if not good and MUTATION != "class-endpoint":
            sel = certificate(typed, equations(typed))
            cert_sizes[len(sel) if sel else 0] += 1
    for key in sorted(stat):
        print("   %s (seed type %d): group rank %d, merged places %d, universal m %d, classes independent %s, "
              "R injective %s: %d" % (key + (stat[key],)))
    if cert_sizes:
        print("   certificates (merged places with class sum in the endpoint span), by size: %s"
              % ", ".join("%d: %d" % kv for kv in sorted(cert_sizes.items())))
    shown = set()
    for trip, nk, rho, typed in low:
        key = (trip, len(typed))
        if key in shown:
            continue
        shown.add(key)
        sel = certificate(typed, equations(typed)) if MUTATION != "class-endpoint" else None
        print("   example %s, %d merged places: %s; certificate %s"
              % (" + ".join(trip), len(typed), describe(typed),
                 " ".join("%d%d%d%s" % (FRAMES[typed[q][0]] + (typed[q][1],)) for q in sel) if sel else "-"))
    for trip in by_triple:
        if sum(name.startswith("10.9.") for name in trip) <= 1:
            print("   at most one seed: %s, group rank %s, example: %s"
                  % (" + ".join(trip), sorted({r for r, _ in by_triple[trip]}), describe(example[trip])))
    m14 = sum(n for (rho, M), n in by_rho_m.items() if M <= 15 and rho <= 16)
    m15 = sum(n for (rho, M), n in by_rho_m.items() if M <= 16 and rho <= 17)
    one = [r for nk in (0, 1) for r in by_keims.get(nk, [])]
    print("m = 14: configurations with M <= 15 and group rank <= 16: %d" % m14)
    print("m = 15: configurations with M <= 16 and group rank <= 17: %d, of them with independent classes "
          "and injective R: %d" % (m15, survivors))
    print("at most one relation of seed type: least group rank %s" % (min(one) if one else "none"))
    ok = m14 == 0 and survivors == 0
    print("no configuration for m = 14 and m = 15" if ok else "SOME CONFIGURATION SURVIVES")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
