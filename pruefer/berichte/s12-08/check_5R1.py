# S12-08: brute-force sanity check of lemma (5R.1) over F_2 and F_3
# (exact integer arithmetic mod p).
import itertools, sys
def run(p):
    mats = [m for m in itertools.product(range(p), repeat=6)]
    def rows(m): return [(m[0], m[1]), (m[2], m[3]), (m[4], m[5])]
    def rank2(m):
        r = rows(m)
        return any((r[i][0]*r[j][1] - r[i][1]*r[j][0]) % p for i in range(3) for j in range(i+1, 3))
    R2 = [m for m in mats if rank2(m)]
    svecs = list(itertools.product(range(p), repeat=3))
    def sM(s, m):
        r = rows(m)
        return (sum(s[i]*r[i][0] for i in range(3)) % p, sum(s[i]*r[i][1] for i in range(3)) % p)
    img = {m: [sM(s, m) for s in svecs] for m in R2}
    bad = 0
    for m in R2:
        for mp in R2:
            if any(all((mu*m[k] - mp[k]) % p == 0 for k in range(6)) for mu in range(p)):
                continue
            a, b = img[m], img[mp]
            if not any((a[i][0]*b[i][1] - a[i][1]*b[i][0]) % p for i in range(len(svecs))):
                bad += 1
    print("p =", p, "rank-2 matrices:", len(R2), "counterexamples:", bad)
for p in (2, 3):
    run(p)
