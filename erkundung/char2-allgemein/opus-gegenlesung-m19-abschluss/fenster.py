# Part 2: for which widths m does the chain "coupling price + zero defect + one finite test"
# have a chance to give an exact binary rank?
# Lower side (taken over, chatgpt-f2-kopplungspreis-44-9.md section 5, read in #1977):
#   d > 0 => k <= floor((m-2)/9);  d = 0 => 2m >= 19k + 7g + 6e.
# Upper side: the known binary bound R <= 5m - floor(m/16) (B-043 block 79 at width 16 plus
#   5 per extra column); saving u(m) = floor(m/16). Better binary blocks would change u.
for m in range(1, 101):
    u = m // 16
    k1 = (2 * m) // 19
    k2 = (m - 2) // 9 if m >= 2 else 0
    kmax = max(k1, k2, 0)
    if kmax <= u:
        kind = "exact from (B) alone"
    elif k2 <= u and k1 == u + 1:
        k = u + 1
        prof = [(g, e, 2*m - 19*k - 7*g - 6*e) for g in range(m) for e in range(m)
                if 2*m >= 19*k + 7*g + 6*e and m - 8*k - 2*g - 3*e >= 0]
        kind = "only d = 0 at k = %d; (g, e, dim S - 6n) in %s" % (k, prof)
    else:
        kind = None
    if kind and (m <= 25 or kind[0] != "e"):
        print("m = %3d  u = %d  floor(2m/19) = %d  floor((m-2)/9) = %d : %s" % (m, u, k1, k2, kind))
print("no further m <= 100 with floor((m-2)/9) <= floor(m/16)")
assert all((m - 2) // 9 > m // 16 for m in range(20, 101))
