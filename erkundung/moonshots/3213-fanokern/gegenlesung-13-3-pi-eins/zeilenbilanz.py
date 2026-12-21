"""Independent recount of the numeric rows at pi' = 1 (theta = 1 and 2).

Rows (j, b, r, beta) follow the inequalities stated in
chatgpt-straffe-kette-13-3.md section 2.2 (e_c = 0 for kappa0 <= 11):
  r_c >= ceil(k/2), r_c <= k, D = sum r <= min(24, f_j, 3j - k),
  b >= k + j - D, 7b <= 3k - D, 6b <= 2k - j, b > 0 => max r <= k - 3,
  beta_c >= r_c, sum beta = 24, r_c + r_d >= j for c != d.
At kappa0 = 11 the six rows of section 2.5 are used (b = 0, j = 13, beta = r).
A row survives if some choice of inactive channel, transverse channel, Y count
and right widths w_c <= beta_c passes the cross-channel bounds
(15 + beta_c - 3 w_c <= 3 / y / 0) and the point capacities
(1 transverse, 2 / 3 / 7 for width gap 0 / 1 / >= 2) with product >= 16 - k.
Written from the report texts, not from budget.py."""
from itertools import product, combinations_with_replacement

def f(j):
    return {0: 0, 11: 20, 12: 22}.get(j, 2 * j - 1)

def rows(k):
    if k == 11:
        for r in [(6, 7, 11), (6, 8, 10), (6, 9, 9), (7, 7, 10), (7, 8, 9), (8, 8, 8)]:
            yield 13, 0, r, r
        return
    for j in range(1, 14):
        for r in combinations_with_replacement(range((k + 1) // 2, k + 1), 3):
            D = sum(r)
            if D > min(24, f(j), 3 * j - k):
                continue
            for b in range(0, k + 1):
                if b < k + j - D or 7 * b > 3 * k - D or 6 * b > 2 * k - j:
                    continue
                if b and max(r) > k - 3:
                    continue
                if any(r[x] + r[y] < j for x, y in ((0, 1), (0, 2), (1, 2))):
                    continue
                for beta in product(*(range(x, 25) for x in r)):
                    if sum(beta) == 24:
                        yield j, b, r, beta

def cap_nontrans(beta, bound):
    # largest point capacity over admissible widths w <= beta with 15+beta-3w <= bound
    best = 0
    for w in range(1, beta + 1):
        if 15 + beta - 3 * w <= bound:
            gap = beta - w
            best = max(best, 2 if gap == 0 else 3 if gap == 1 else 7)
    return best

def admissible(k, beta, theta):
    a = 16 - k
    for inact in ((None,) if theta == 2 else (0, 1, 2)):
        act = [c for c in range(3) if c != inact]
        for T in [None] + act:
            ys = (0,) if theta == 2 else ((0, 1) if T is not None else (0, 1, 2))
            for y in ys:
                # inactive channel: cross deficit at most y
                if inact is not None and not any(15 + beta[inact] - 3 * w <= y for w in range(1, beta[inact] + 1)):
                    continue
                caps = {}
                ok = True
                for c in act:
                    if c == T:
                        if not any(15 + beta[c] - 3 * w <= 3 for w in range(1, beta[c] + 1)):
                            ok = False
                        caps[c] = 1
                    else:
                        caps[c] = cap_nontrans(beta[c], 0)
                        if caps[c] == 0:
                            ok = False
                if not ok:
                    continue
                if theta == 2:
                    can = min(caps[x] * caps[z] for x, z in ((0, 1), (0, 2), (1, 2)))
                else:
                    can = caps[act[0]] * caps[act[1]]
                if T is not None:
                    can = min(can, 6 + y)
                if a <= can and (y >= 1 or theta == 2 or inact is None or 15 + beta[inact] - 3 * beta[inact] <= 0):
                    return True
    return False

for k in range(11, -1, -1):
    for theta in (1, 2):
        R = list(rows(k))
        surv = [x for x in R if admissible(k, x[3], theta)]
        canon = sorted({(j, b, tuple(r[i] for i in sorted(range(3), key=lambda q: bt[q])), tuple(sorted(bt)))
                        for j, b, r, bt in surv})
        print('kappa0=%2d theta=%d Zeilen=%4d ueberlebend=%3d kanonisch=%3d' % (k, theta, len(R), len(surv), len(canon)))
        if k == 11 and theta == 1:
            print('   ', [x[2] for x in surv])

print()
print('Kanonische Zeilen (j, b, r nach beta sortiert, beta) bei theta = 1:')
for k in (10, 9):
    surv = [x for x in rows(k) if admissible(k, x[3], 1)]
    canon = sorted({(j, b, tuple(r[i] for i in sorted(range(3), key=lambda q: bt[q])), tuple(sorted(bt)))
                    for j, b, r, bt in surv})
    for j, b, r, bt in canon:
        tag = 'gesaettigt' if 10 <= j <= 12 and sum(r) == f(j) else ''
        print('  kappa0=%d j=%2d b=%d r=%s beta=%s %s' % (k, j, b, r, bt, tag))
