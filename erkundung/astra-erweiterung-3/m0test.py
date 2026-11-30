import sys, random, time
sys.path.insert(0, '/home/claude/matmul-rank-n2m/erkundung/s10-01')
sys.path.insert(0, '/home/claude/work/test')
import gegenprobe as g
from fractions import Fraction as Fr
def check(n, m, r, P):
    a = [[u[i][0] for u, _, _ in P] for i in range(n)]
    b = [[u[i][1] for u, _, _ in P] for i in range(n)]
    Wrows = [[w[i][l] for _, _, w in P] for i in range(n) for l in range(m)]
    Kp = g.nullspace(Wrows, r)
    q = [[v[1][k] for _, v, _ in P] for k in range(m)]
    Kpp = g.basis(Kp + [g.mul(a[i], x) for i in range(1, n) for x in Kp], r)
    # syzygies: coefficient vectors y (n*m) with sum_i a_i * (sum_k y_ik q_k) = 0
    cols = [g.mul(a[i], q[k]) for i in range(n) for k in range(m)]      # n*m vectors in K^r
    rows = [[cols[c][t] for c in range(n * m)] for t in range(r)]       # r x (n*m)
    syz = g.nullspace(rows, n * m)
    th = []
    for y in syz:
        v = [Fr(0)] * r
        for i in range(n):
            for k in range(m):
                if y[i * m + k] != 0:
                    bq = g.mul(b[i], q[k]); v = [x + y[i * m + k] * z for x, z in zip(v, bq)]
        th.append(v)
    dimJ0 = len(syz)
    S = g.basis(Kp + th, r)
    direct = len(S) == len(Kp) + dimJ0
    one = all(g.in_span(g.mul(a[l], v), Kpp, r) for v in th for l in range(n))   # (1): a_l Theta(j) in K''
    delta = len(Kpp) - n * m
    gam = len(Kpp) - len(S)           # delta - g
    M = list(Kpp)
    while True:
        M2 = g.basis(M + [g.mul(a[i], x) for i in range(1, n) for x in M], r)
        if len(M2) == len(M): break
        M = M2
    eta = len(M) - len(Kpp)
    return dict(dimJ0=dimJ0, direct=direct, one=one, delta=delta, codim=gam, eta=eta)
import d1test_cases as dc
rng = random.Random(11); tot = 0; bad1 = bad2 = bad3 = 0; eq = 0; t0 = time.time()
for name, n, m, P in dc.cases:
    r = len(P); done = att = 0
    while done < 3 and att < 60:
        att += 1
        S, T = g.rand_inv(n, rng, -3, 3), g.rand_inv(2, rng, -3, 3)
        Q = g.change(P, S, T)
        if any(u[0][0] == 0 for u, _, _ in Q): continue
        Q = g.scale(Q); x = check(n, m, r, Q); tot += 1; done += 1
        if not x["direct"]: bad1 += 1
        if not x["one"]: bad2 += 1
        if x["codim"] == 0:
            eq += 1
            if x["eta"] != 0: bad3 += 1
        if done == 1: print(name, n, m, r, x)
print("Normalformen", tot, "| Summe nicht direkt:", bad1, "| (1) verletzt:", bad2, "| Faelle delta=g:", eq, "davon eta>0:", bad3, "| s", round(time.time() - t0))
