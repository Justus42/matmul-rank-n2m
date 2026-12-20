"""Small checks of the counting steps in codex-astra-a11-a12-f2.md 3-4 and of the
s=0 profile list for m=11 (opus-binaerer-schritt-m10-12.md 3.1)."""
from itertools import product

# (a) Defect bound r_c - w_c <= floor((2 r_c - k)/3) for all (m,k), 8<=m<=12, m+1<=k<=13,
#     with r_c >= ceil(k/2) and sum r_c <= 2m-1.
for m in range(8, 13):
    for k in range(m + 1, 14):
        lo = (k + 1) // 2
        triples = [t for t in product(range(lo, 2 * m), repeat=3)
                   if sum(t) <= 2 * m - 1 and t[0] <= t[1] <= t[2]]
        md = max(((2 * t[2] - k) // 3 for t in triples), default=None)
        print(f"m={m} k={k} triples={len(triples)} max_defect={md}")
# (b) minimal rank sums: sum_n (2^(b-s_n)-1) <= 2^b-1, 0<=s_n<=b, seven lines.
for b in (2, 3):
    best = min(sum(t) for t in product(range(b + 1), repeat=7)
               if sum(2 ** (b - x) - 1 for x in t) <= 2 ** b - 1)
    print("b'", b, "minimal rank sum", best)
# (c) profiles with s=0 from DIM1/DIM2 at m=11, r=54; d=0 ones need 3n<=m.
m = 11; x = m - 5
for v, g, d, e in product(range(x + 1), repeat=4):
    h = x - v - g - 2 * d - 2 * e
    if h < 0: continue
    if 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * h != 0: continue
    n = v
    print("m=11 s=0 profile (v,g,d,e,h*,n,s)=", (v, g, d, e, h, n, 0),
          "d=0 and 3n>m (falls)" if d == 0 and 3 * n > m else "")
# (d) Yang bound 34R >= 165m at m=11.
print("ceil(165*11/34) =", -(-165 * 11 // 34))
