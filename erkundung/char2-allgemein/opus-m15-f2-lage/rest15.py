"""Sort the marked data sets of the one-relation rest of 15.1
(opus56-moonshot-m14-m15, survivors-*.json) into the three types of the
report and check the trigger conditions of the arguments used there:

  beta  (N = 9,  w_T = 9):  six-coset argument of chatgpt-typ-4001 section 4;
        needs ds = w^T, both ordinary colours of full right rank (r_c = w_c),
        excess a = w - ds equal to (4,3,3) or (3,3,3) up to the order of the
        ordinary colours, and r_c - ds_c = 3 on the ordinary colours.
  alpha (N = 11, w_T = 12): right cancellation of chatgpt-typ-4001 section 4
        with the tau_3 supplement of the report; needs ds = w^T, both ordinary
        colours of full right rank, a a permutation of (1,2,2).
  twelve (N = 12, w_T = 14): exact continuation test zwoelfer.py.

Standard library only.
"""
import json
import sys
from collections import Counter
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "opus56-moonshot-m14-m15"


def main():
    bad = 0
    types = Counter()
    for i in range(4):
        for d in json.loads((SRC / f"survivors-{i}.json").read_text()):
            r, w = d["r"], d["w"]
            N, wT, ds, wTc = d["key"]
            a = tuple(w[c] - ds[c] for c in range(3))
            ok = ds == wTc and all(r[c] == w[c] for c in (1, 2)) and N == len(d["frames"])
            if (N, wT) == (9, 9):
                t = "beta"
                ok = ok and a[0] in (3, 4) and a[1:] == (3, 3) \
                    and all(r[c] - ds[c] == 3 for c in (1, 2))
            elif (N, wT) == (11, 12):
                t = "alpha"
                ok = ok and sorted(a) == [1, 2, 2]
            elif (N, wT) == (12, 14):
                t = "twelve"
            else:
                t = "other"
                ok = False
            types[(t, tuple(r), tuple(w), a)] += 1
            if not ok:
                bad += 1
                print("condition fails:", d["r"], d["w"], d["key"])
    for k in sorted(types):
        print(k, types[k])
    print("total", sum(types.values()), " conditions failing", bad)
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
