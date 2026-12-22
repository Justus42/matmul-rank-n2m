"""Robustness: classes 1-4 with every t allowed by the budget in the big colour
(i.e. without Fable 5.1, t = 0).  Own code, uses schluessel.py."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import schluessel as S  # noqa: E402

for cls in (1, 2, 3, 4):
    spec = S.TABLE[cls]
    cs = [(b, w) for (b, w, _) in spec]
    big = spec[2]
    for t in S.budget_t(big[0], big[1]):
        tp = (2, 2, t)
        for pc in ("diff", "same"):
            r, _ = S.run_pattern(cs, tp, pc, with_normal=False)
            print(cls, tp, pc, "models", r["models"], "maxC", r["maxcap"], "C>=8", r["cap8"],
                  "cross", r["cross"], "cross+outer", r["cross_outer"])
