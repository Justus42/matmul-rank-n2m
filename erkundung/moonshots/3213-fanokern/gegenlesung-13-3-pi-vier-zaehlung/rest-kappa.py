"""Survivors of the counting part (C >= 8, cross channels, outer line) in classes 7, 9, 10, 13:
their capacities, and the register signatures that the row condition C >= 16 - kappa0
already removes.  Register: the input of the five-class report (classes 1-10) and of the
eleven-to-thirteen report (class 13)."""
import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import schluessel as S  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, "..", "fable-13-3-rest", "rest-nach-farbquotient.jsonl")


def main():
    cls_of = {tuple(sorted((b, w) for b, w, _ in spec)): c for c, spec in S.TABLE.items()}
    maxc = {}
    for cls in (7, 9, 10, 13):
        cs = [(b, w) for (b, w, _) in S.TABLE[cls]]
        hist = collections.Counter()
        for tp in S.patterns(cls):
            for pc in ("diff", "same"):
                _, surv = S.run_pattern(cs, tp, pc, with_normal=False)
                for combo, cap, nk in surv:
                    hist[(tp, pc, cap)] += 1
        maxc[cls] = max(c for (_, _, c) in hist) if hist else 0
        print(cls, "survivors by (t, pc, C):", dict(sorted(hist.items())), "max C", maxc[cls])
    rows = [json.loads(x) for x in open(REG)]
    for cls in (7, 9, 10, 13):
        tot = drop = 0
        for r in rows:
            for sig in r["width_signatures"]:
                if cls_of[tuple(sorted(zip(sig[1], sig[2])))] != cls:
                    continue
                tot += 1
                if 16 - r["kappa0"] > maxc[cls]:
                    drop += 1
        print(cls, "register signatures", tot, "with 16 - kappa0 > max C:", drop, "remain", tot - drop)


if __name__ == "__main__":
    main()
