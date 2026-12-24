"""Comparison with fable-sechzehner-satz/keimpaare.py (report, section 5.2).

Re-runs Fable's enumeration of two relations of seed type (T_1 the seed, T_2 one of its 168 images,
T_3 with (G), (L) and at least ten groups, no bound on its frames), keeps the configurations with at
most 16 merged places and group rank <= 17, and lists them by the type of T_3 in the list of typen.py.
"""
import os
import sys
from collections import Counter
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fano import FRAME_INDEX, rank
from typen import enumerate_types, type_names
from paare import equations

sys.path.insert(1, os.path.join(HERE, "..", "fable-sechzehner-satz"))
import keimpaare as fable                       # noqa: E402
from relation import groups_of, lines_hit       # noqa: E402


def main():
    reps, orbit = enumerate_types()
    names = type_names(reps)
    stat = Counter()
    for s2 in fable.seed_images():
        common = sorted(fable.SEED & s2)
        only1 = sorted(fable.SEED - s2)
        only2 = sorted(s2 - fable.SEED)
        for pat in product(fable.PATTERNS, repeat=len(common)):
            typed = ([(f, "A") for f in only1] + [(f, "B") for f in only2]
                     + [(f, p) for f, ps in zip(common, pat) for p in ps])
            if len(typed) > 16:
                continue
            T3 = sorted({f for f, p in typed if p in "AB"})
            if not T3:
                continue
            g3 = groups_of(T3)
            if any(len(v) < 2 for v in g3.values()) or lines_hit(T3) < 6 or len(g3) < 10:
                continue
            rho = rank(equations([(FRAME_INDEX[f], p) for f, p in typed]))
            if rho <= 17:
                mask = sum(1 << FRAME_INDEX[f] for f in T3)
                stat[(len(typed), len(T3), len(g3), names[orbit[mask]] if mask in orbit else "not in the list")] += 1
    for key in sorted(stat):
        print("   group rank <= 17, merged places %d, T_3 with %d frames and %d groups, type %s: %d"
              % (key + (stat[key],)))
    per_m = Counter()
    for key, n in stat.items():
        per_m[key[0]] += n
    print("group rank <= 17 by merged places:", ", ".join("%d: %d" % kv for kv in sorted(per_m.items())))
    ok = per_m == Counter({15: 180, 16: 195})
    print("all checks passed" if ok else "CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
