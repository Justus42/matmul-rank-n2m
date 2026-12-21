# Außerhalb der Stufen, ungeprüft, kein Status.
"""Integer enumeration: DIM1/DIM2 profiles (v,g,d,e,h*,n,s) and the cubic
filter 3s - w <= g + 2d, used only in the weak form 2s <= g + 2d (w <= s).
Own code, shares nothing with opus-m17-defekt/profile_m17.py.
Counts integer tuples only; no search for decompositions."""
import math

def profiles(m, r):
    x = 5 * r - 24 * m
    out = []
    if x < 0: return x, out
    for g in range(x + 1):
        for d in range((x - g) // 2 + 1):
            for e in range((x - g - 2 * d) // 2 + 1):
                for hs in range(x - g - 2 * d - 2 * e + 1):
                    v = x - g - 2 * d - 2 * e - hs
                    s5 = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * hs
                    if s5 < 0 or s5 % 5: continue
                    s = s5 // 5
                    out.append((v, g, d, e, hs, v + s, s))
    return x, out

def cubic(p, sharp=False):
    """weak: w <= s.  sharp: additionally w > 0 forces s >= w + 3 (taken over
    from the sources: i P_1 is 3-dimensional inside W for 0 != i in I)."""
    v, g, d, e, hs, n, s = p
    low = min(3 * s, 2 * s + 3) if sharp else 2 * s
    return low <= g + 2 * d

def report(m, r):
    x, P = profiles(m, r)
    rest = [p for p in P if cubic(p, SHARP)]
    d0 = [p for p in rest if p[2] == 0]
    d0lin = [p for p in d0 if 3 * p[5] <= m]          # D0LIN: d = 0 => 3n <= m
    dpos = [p for p in rest if p[2] > 0]
    print('m=%d r=%d x=%d: DIM-Profile %d, nach Kubikfilter %d (d=0: %d, davon mit 3n<=m: %d; d>0: %d)'
          % (m, r, x, len(P), len(rest), len(d0), len(d0lin), len(dpos)))
    return rest, d0lin, dpos

SHARP = False

if __name__ == '__main__':
    print('== m = 17, alle Längen bis 83 ==')
    for r in range(51, 83):
        x, P = profiles(17, r)
        if P: report(17, r)
    rest, d0lin, dpos = report(17, 83)
    print('   Rest bei (17,83):', rest)
    print('== Steigung: 2s <= g+2d und DIM2 erzwingen 3m <= 8x, also 39m <= 8r ==')
    for m in range(1, 61):
        for r in range((24 * m + 4) // 5, 5 * m + 1):
            x, P = profiles(m, r)
            if any(cubic(p) for p in P):
                assert 8 * r >= 39 * m, (m, r)
                break
    print('   bestätigt für m <= 60: kleinste Länge mit Kubik-verträglichem Profil ist >= 39m/8')
    print('== Vergleich ceil(39m/8) mit ceil((24m+7)/5) (B-040) ==')
    better = [m for m in range(12, 200) if math.ceil(39 * m / 8) > math.ceil((24 * m + 7) / 5)]
    print('   erste m mit schärferem Wert:', better[:12])
    print('== andere Breiten, kritische Länge r = ceil((24m+7)/5) bzw. 5m-1 ==')
    for m, r in [(10, 49), (11, 54), (12, 59), (13, 64), (14, 69), (15, 74), (16, 79), (18, 88), (22, 107), (25, 122)]:
        rest, d0lin, dpos = report(m, r)
        if len(d0lin) + len(dpos) <= 12:
            print('   bleiben (d=0 mit 3n<=m, und d>0):', d0lin + dpos)
    print('== dasselbe mit der scharfen Form min(3s, 2s+3) <= g+2d ==')
    SHARP = True
    for m, r in [(10, 49), (11, 54), (12, 59), (13, 64), (14, 69), (15, 74), (16, 79), (17, 83), (18, 88), (22, 107), (25, 122)]:
        rest, d0lin, dpos = report(m, r)
        if len(d0lin) + len(dpos) <= 12:
            print('   bleiben (d=0 mit 3n<=m, und d>0):', d0lin + dpos)
    print('== kleinste Länge mit einem Profil, das scharfen Kubikfilter und D0LIN übersteht ==')
    print('   (D0LIN: d = 0 => 3n <= m, übernommen; Spalten: m, diese Länge, B-040, obere Grenze 5m - floor(m/16))')
    for m in range(12, 41):
        for r in range((24 * m + 4) // 5, 5 * m + 1):
            x, P = profiles(m, r)
            if any(cubic(p, True) and (p[2] > 0 or 3 * p[5] <= m) for p in P):
                break
        print('   m=%d: %d | %d | %d' % (m, r, math.ceil((24 * m + 7) / 5), 5 * m - m // 16))
