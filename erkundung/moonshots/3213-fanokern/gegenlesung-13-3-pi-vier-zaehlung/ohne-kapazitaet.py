"""Robustness: replace capacity C >= 8 by the weaker 'at least eight distinct keys'
(no label independence for fixed left matrix).  Which classes still fall?"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import schluessel as S  # noqa: E402

for cls in S.TABLE:
    cs = [(b, w) for (b, w, _) in S.TABLE[cls]]
    k8 = cr = co = zq = 0
    for tp in S.patterns(cls):
        for pc in ("diff", "same"):
            fams = [S.fam(b - w, t, pc) for (b, w), t in zip(cs, tp)]
            for combo in itertools.product(*fams):
                keys, cap = S.keys_and_capacity(*(m for m, _ in combo))
                if len(keys) < 8:
                    continue
                k8 += 1
                cols = [(b, w, t, n) for ((b, w), t, (m, n)) in zip(cs, tp, combo)]
                if S.zq_ok(keys, cols, pc):
                    zq += 1
                ok, _ = S.cross_ok(keys, cols, pc)
                if ok:
                    cr += 1
                    if S.outer_ok(keys, pc):
                        co += 1
    print(cls, "keys>=8", k8, "and zq", zq, "and cross", cr, "and cross+outer", co)
