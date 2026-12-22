"""Joint selection for the counting survivors of classes 7, 9, 13 (C <= 10):
for each kappa0 with 16 - kappa0 <= C, is there a set A of exactly 16 - kappa0 keys,
labels independent for each ordered left matrix, with cross channels, class quotient
and outer line all satisfied on A itself?"""
import collections
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import schluessel as S  # noqa: E402
from f2 import rank  # noqa: E402


def indep_subsets(lst):
    """All label-independent subsets of a group's key list, by size."""
    out = collections.defaultdict(list)
    for k in range(0, 5):
        for sub in itertools.combinations(lst, k):
            if rank(a | (b << 2) for (_, _, a, b) in sub) == k:
                out[k].append(sub)
    return out


def joint_ok(keys, cols, pc, need):
    groups = collections.defaultdict(list)
    for key in keys:
        groups[key[:2]].append(key)
    opts = [indep_subsets(v) for v in groups.values()]
    sizes = [max(o) for o in opts]

    def rec(i, left, chosen):
        if i == len(opts):
            if left:
                return False
            ok, _ = S.cross_ok(chosen, cols, pc)
            return ok and S.zq_ok(chosen, cols, pc) and S.outer_ok(chosen, pc)
        if left > sum(sizes[i:]):
            return False
        for k in range(0, min(left, sizes[i]) + 1):
            for sub in opts[i][k]:
                if rec(i + 1, left - k, chosen + list(sub)):
                    return True
        return False
    return rec(0, need, [])


def main():
    for cls in (7, 9, 13):
        cs = [(b, w) for (b, w, _) in S.TABLE[cls]]
        res = collections.Counter()
        for tp in S.patterns(cls):
            for pc in ("diff", "same"):
                _, surv = S.run_pattern(cs, tp, pc, with_normal=False)
                for combo, cap, nk in surv:
                    keys, _ = S.keys_and_capacity(*(m for m, _ in combo))
                    cols = [(b, w, t, n) for ((b, w), t, (m, n)) in zip(cs, tp, combo)]
                    for k0 in range(16 - cap, 9):
                        res[(k0, joint_ok(keys, cols, pc, 16 - k0))] += 1
        print(cls, "(kappa0, joint selection exists): models", dict(sorted(res.items())))


if __name__ == "__main__":
    main()
