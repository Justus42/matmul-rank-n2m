import sys, random, time
sys.path.insert(0, '/home/claude/matmul-rank-n2m/erkundung/s10-01')
import gegenprobe as g
from fractions import Fraction as Fr
REPO = g.REPO
def extra(n, m, r, P):
    a = [[u[i][0] for u, _, _ in P] for i in range(n)]
    Wrows = [[w[i][l] for _, _, w in P] for i in range(n) for l in range(m)]
    rk = [g.rank([list(row) for row in u], 2) for u, _, _ in P]
    Om = [t for t in range(r) if rk[t] == 2]
    # d1 = dim ker(W restricted to Omega columns)
    if Om:
        sub = [[row[t] for t in Om] for row in Wrows]
        d1 = len(Om) - g.rank(sub, len(Om))
    else:
        d1 = 0
    Kp = g.nullspace(Wrows, r)
    q = [[v[1][k] for _, v, _ in P] for k in range(m)]
    J = g.basis(q, r)
    JP1 = g.basis(J + [g.mul(a[i], x) for i in range(1, n) for x in J], r)
    Kpp = g.basis(Kp + [g.mul(a[i], x) for i in range(1, n) for x in Kp], r)
    Kpp1 = g.basis(Kpp + [g.mul(a[i], x) for i in range(1, n) for x in Kpp], r)
    return dict(d1=d1, Om=len(Om), KpEqJP1=(len(JP1) == len(Kp)), eta1=len(Kpp1) - len(Kpp))
def dsum(P1, m1, P2, m2, n):
    out = []
    for u, v, w in P1:
        out.append((u, [row + [Fr(0)] * m2 for row in v], [row + [Fr(0)] * m2 for row in w]))
    for u, v, w in P2:
        out.append((u, [[Fr(0)] * m1 + row for row in v], [[Fr(0)] * m1 + row for row in w]))
    return out
rng = random.Random(7)
cases = []
files = sorted((REPO / "verfahren").glob("*.json"))
loaded = {}
for f in files:
    n, m, r, P = g.load(f); loaded[f.name] = (n, m, P)
    if r <= 30:
        cases.append((f.name, n, m, P))
        for cnt in (1, 2, 4):
            cases.append((f.name + f"+split{cnt}", n, m, g.split(P, n, m, rng, cnt)))
for mm in (1, 2, 3):
    cases.append((f"standard-3x2x{mm}", 3, mm, g.standard(3, mm)))
    for cnt in (1, 2, 4):
        cases.append((f"standard-3x2x{mm}+split{cnt}", 3, mm, g.split(g.standard(3, mm), 3, mm, rng, cnt)))
for mm in (1, 2):
    L = g.lagrange(mm, [Fr(x) for x in range(6)])
    cases.append((f"lagrange-m{mm}", 3, mm, L))
    cases.append((f"lagrange-m{mm}+split1", 3, mm, g.split(L, 3, mm, rng, 1)))
L1 = g.lagrange(1, [Fr(x) for x in range(6)])
L1b = g.lagrange(1, [Fr(x) for x in range(7, 13)])
cases.append(("std1+lagr1", 3, 2, dsum(g.standard(3, 1), 1, L1, 1, 3)))
cases.append(("lagr1+lagr1b", 3, 2, dsum(L1, 1, L1b, 1, 3)))
cases.append(("std2+lagr1", 3, 3, dsum(g.standard(3, 2), 2, L1, 1, 3)))
for name, (n, m, P) in loaded.items():
    if n == 3 and len(P) <= 25:
        cases.append((name + "+lagr1", 3, m + 1, dsum(P, m, L1, 1, 3)))
