# Independent recount of A9 spectral profiles: sum delta=11, sum m=34, m>=3delta, slack 1.
# Filter E1 (local): m - delta <= 7 + e, e <= 1  =>  m - delta <= 8.
def parts(n, hi):
    if n == 0:
        yield ()
        return
    for d in range(min(n, hi), 0, -1):
        for p in parts(n - d, d):
            yield (d,) + p
tot = keep = 0
only_ones = []
with_singleton = 0
for a in range(12):
    for p in parts(11 - a, 11):
        tot += 1
        prof = [(a, 3 * a + 1)] + [(d, 3 * d) for d in p]
        assert sum(d for d, _ in prof) == 11 and sum(m for _, m in prof) == 34
        if all(m - d <= 8 for d, m in prof):
            keep += 1
            if all(d == 1 for d in p):
                only_ones.append((a, p.count(1)))
            if a == 0:
                with_singleton += 1
print("total", tot, "kept", keep, "excluded", tot - keep)
print("kept profiles whose saturated classes all have delta=1:", only_ones)
print("kept profiles with a singleton (a=0):", with_singleton)
