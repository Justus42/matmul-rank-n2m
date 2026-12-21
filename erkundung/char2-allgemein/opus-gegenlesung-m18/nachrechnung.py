"""Independent recount of the profile arithmetic in chatgpt-m18-f2-fortsetzung.md.

Profiles are generated from DIM1/DIM2 directly (not from Dot's equations (1)):
  x = 5r - 24m = v + g + 2d + 2e + h,   5s = 3m - 8x + 10g + 15d + 15e + 5h,
all of v, g, d, e, h, s nonnegative integers, n = v + s, dim S = r - 3m - g.
Filters (each a necessary condition taken from the report or its inputs):
  F   : s = 0 and 2n <= m                      (Lemma F, binary left factors)
  Q0  : d = 0  =>  6n <= dim S                 (zero-defect form)
  Qdot: 6n <= dim S + h + 12g + 24d            (Dot section 3)
  Qlean: 6n <= dim S + 12g + 24d               (variant via brent_row_seven, see report)
No search for decompositions. Standard library only.
"""

def profiles(m, r):
    x = 5 * r - 24 * m
    if x < 0:
        return
    for g in range(x + 1):
        for d in range((x - g) // 2 + 1):
            for e in range((x - g - 2 * d) // 2 + 1):
                for h in range(x - g - 2 * d - 2 * e + 1):
                    v = x - g - 2 * d - 2 * e - h
                    num = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * h
                    if num < 0 or num % 5:
                        continue
                    s = num // 5
                    n = v + s
                    S = r - 3 * m - g
                    yield dict(v=v, g=g, d=d, e=e, h=h, s=s, n=n, S=S)

def ok(p, m, mode):
    if p["s"] != 0 or 2 * p["n"] > m:
        return False
    if p["d"] == 0 and 6 * p["n"] > p["S"]:
        return False
    if mode == "dot" and 6 * p["n"] > p["S"] + p["h"] + 12 * p["g"] + 24 * p["d"]:
        return False
    if mode == "lean" and 6 * p["n"] > p["S"] + 12 * p["g"] + 24 * p["d"]:
        return False
    return True

def survivors(m, r, mode):
    return [p for p in profiles(m, r) if ok(p, m, mode)]

def b040(m):
    return -(-(24 * m + 7) // 5)

def lowest(m, mode):
    r = b040(m)
    while not survivors(m, r, mode):
        r += 1
    return r

def dot_lo(m):
    return max((24 * m + 11) // 5, (327 * m + 66) // 67,
               5 * m - max(2 * m // 19, (m - 3) // 8))

if __name__ == "__main__":
    for (m, r) in ((18, 88), (19, 93)):
        allp = list(profiles(m, r))
        fs = [p for p in allp if p["s"] == 0 and 2 * p["n"] <= m]
        print(f"(m, r) = ({m}, {r}): DIM profiles {len(allp)}, after F {len(fs)}")
        for p in fs:
            k = 5 * m - r
            tags = []
            if p["d"] == 0 and 6 * p["n"] > p["S"]:
                tags.append("Q0")
            if 6 * p["n"] > p["S"] + p["h"] + 12 * p["g"] + 24 * p["d"]:
                tags.append("Qdot")
            if 6 * p["n"] > p["S"] + 12 * p["g"] + 24 * p["d"]:
                tags.append("Qlean")
            # Dot's equations (1)
            assert 2 * p["g"] + 3 * p["d"] + 3 * p["e"] + p["h"] == m - 8 * k
            assert p["n"] == 3 * k + p["g"] + p["d"] + p["e"]
            assert p["S"] == 2 * m - k - p["g"]
            print("  ", {key: p[key] for key in "gdehnS"}, "falls at", tags or "-")
    # elimination identities, checked on a box of integer points
    for k in range(0, 6):
        for m in range(8 * k, 8 * k + 12):
            for g in range(4):
                for d in range(4):
                    for e in range(4):
                        h = m - 8 * k - 2 * g - 3 * d - 3 * e
                        if h < 0:
                            continue
                        lhs6 = 2 * m + 5 * g + 18 * d - 6 * e + h - 19 * k
                        assert 8 * m - 67 * k - 7 * g - 24 * e - 5 * h == lhs6 + 6 * (m - 8 * k - 2 * g - 3 * d - 3 * e - h)
                        lhs7 = 2 * m + 5 * g + 18 * d - 6 * e - 19 * k
                        assert 8 * m - 67 * k - 7 * g - 24 * e - 6 * h == lhs7 + 6 * (m - 8 * k - 2 * g - 3 * d - 3 * e - h)
    print("elimination identities: ok")
    print("m : B-040 | lowest surviving r: A+B filters, +Qdot, +Qlean | Dot's lo | 5m - m//16")
    bad = 0
    for m in list(range(12, 41)) + [41, 42, 50, 67, 100, 134, 200]:
        a = lowest(m, "ab")
        b = lowest(m, "dot")
        c = lowest(m, "lean")
        lo = dot_lo(m)
        hi = 5 * m - m // 16
        if b != max(lo, b040(m)):
            bad += 1
        print(m, b040(m), "|", a, b, c, "|", lo, "|", hi)
    print("rows where lowest(+Qdot) differs from Dot's lo:", bad)
    for k in range(2, 31):
        for i in range(3):
            m = 8 * k + i
            assert not survivors(m, 5 * m - k, "ab"), (m, k)
    print("classes 0, 1, 2 mod 8, k = 2..30: length 5m - k empty after A+B filters")
    for k in range(3, 12):
        m = 8 * k + 3
        sv = survivors(m, 5 * m - k, "dot")
        print("m = 8k+3, k =", k, "survivors (+Qdot):", [(p["g"], p["d"], p["e"], p["h"], p["n"]) for p in sv])
