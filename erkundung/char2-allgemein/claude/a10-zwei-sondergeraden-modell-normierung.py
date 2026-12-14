#!/usr/bin/env python3
"""Recount the labelled patterns of the four non-empty profiles under the
normalisation used for comparison with section 6: points are numbered by
degree class, and for a doubled set only placements in which the doubled
points come first inside each degree class are kept.  Without a doubled
set nothing is reduced."""
import importlib.util
import os

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("modell", os.path.join(here, "a10-zwei-sondergeraden-modell.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

for (M, H, p) in mod.profiles():
    a = 3 * M - 2 * p
    n4 = a - 3 * H
    cls4, cls3 = list(range(n4)), list(range(n4, H))
    for dbl in (None, 3, 2):
        tot = norm = surv = 0
        for blocks, ok in mod.solve_profile(M, H, p, dbl):
            tot += 1
            surv += ok
            D = [b for b, m in blocks if m == 2]
            if D:
                d = set(D[0])
                k4 = len(d & set(cls4)); k3 = len(d & set(cls3))
                if d != set(cls4[:k4]) | set(cls3[:k3]):
                    continue
            norm += 1
        if tot:
            print(f"M={M} H={H} p={p} double={dbl}: labelled={tot} normalised={norm} survivors={surv}")
