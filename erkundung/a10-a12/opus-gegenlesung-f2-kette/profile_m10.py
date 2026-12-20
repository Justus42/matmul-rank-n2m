"""Profiles (v,g,d,e,h*,n,s) for <3,2,10> at length r = 49 from DIM1, DIM2 and nonnegativity
(Lean: slope_dimension_identities, koszul_defects_nonneg), split by s; n = v + s."""
m, r = 10, 49
x = 5 * r - 24 * m
for s_only_zero in (False, True):
    out = []
    for v in range(0, 20):
        for g in range(0, 20):
            for d in range(0, 10):
                for e in range(0, 10):
                    h = x - v - g - 2 * d - 2 * e
                    if h < 0:
                        continue
                    num = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * h
                    if num < 0 or num % 5:
                        continue
                    s = num // 5
                    if s_only_zero and s:
                        continue
                    out.append((v, g, d, e, h, v + s, s))
    print("s = 0 only" if s_only_zero else "all s", len(out), sorted(out))
