"""Gegenprobe zur Vermutung (M3): eta <= d fuer Verfahren fuer <3,2,m> mit (SC).

d   := dim K'' - dim K' - dim J^3_0   (im Programm m0test.py: 'codim')
eta := dim(A K') - dim K''            (Moduldefekt, wie in Ungleichung (B))

Erzeugt Verfahren aus Standard-, Hopcroft-Kerr- und Lagrange-Verfahren durch zufaellige
Aufspaltungen (in alpha, beta oder C) und Flips, prueft jedes mit den Brent-Gleichungen,
bringt es durch einen zufaelligen Basiswechsel auf (SC) und rechnet exakt ueber Q.
Beweist nichts. Aufruf: python3 m3probe.py [Anzahl je Ausgangsverfahren] [Startwert]
"""
import sys, random, time, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "s10-01"))
import gegenprobe as g
from fractions import Fraction as Fr

def check(n, m, r, P):
    a = [[u[i][0] for u, _, _ in P] for i in range(n)]
    b = [[u[i][1] for u, _, _ in P] for i in range(n)]
    Wrows = [[w[i][l] for _, _, w in P] for i in range(n) for l in range(m)]
    Kp = g.nullspace(Wrows, r)
    q = [[v[1][k] for _, v, _ in P] for k in range(m)]
    Kpp = g.basis(Kp + [g.mul(a[i], x) for i in range(1, n) for x in Kp], r)
    cols = [g.mul(a[i], q[k]) for i in range(n) for k in range(m)]
    rows = [[cols[c][t] for c in range(n * m)] for t in range(r)]
    syz = g.nullspace(rows, n * m)
    th = []
    for y in syz:
        v = [Fr(0)] * r
        for i in range(n):
            for k in range(m):
                if y[i * m + k] != 0:
                    bq = g.mul(b[i], q[k]); v = [x + y[i * m + k] * z for x, z in zip(v, bq)]
        th.append(v)
    S = g.basis(Kp + th, r)
    M = list(Kpp)
    while True:
        M2 = g.basis(M + [g.mul(a[i], x) for i in range(1, n) for x in M], r)
        if len(M2) == len(M): break
        M = M2
    rk = [g.rank([list(row) for row in u], 2) for u, _, _ in P]
    return dict(dimKp=len(Kp), dimJ0=len(syz), direct=(len(S) == len(Kp) + len(syz)),
                delta=len(Kpp) - n * m, d=len(Kpp) - len(S), eta=len(M) - len(Kpp),
                Y=sum(1 for x in rk if x == 1))

def flat(M): return [x for row in M for x in row]
def prop(A, B):
    """Skalar c mit A = c*B, sonst None (A, B ungleich null)."""
    fa, fb = flat(A), flat(B); c = None
    for x, y in zip(fa, fb):
        if y != 0: c = x / y; break
    if c is None or c == 0: return None
    return c if all(x == c * y for x, y in zip(fa, fb)) else None
def add(A, B, lam=1): return [[x + lam * y for x, y in zip(ra, rb)] for ra, rb in zip(A, B)]
def smul(c, A): return [[c * x for x in row] for row in A]

def split_any(P, rng):
    P = list(P); t = rng.randrange(len(P)); u, v, w = P[t]; pos = rng.randrange(3)
    X = (u, v, w)[pos]
    G = [[Fr(rng.randint(-2, 2)) for _ in row] for row in X]
    if all(x == 0 for x in flat(G)): return P
    A, B = add(X, G), smul(-1, G)
    P[t] = tuple(A if i == pos else Z for i, Z in enumerate((u, v, w)))
    P.append(tuple(B if i == pos else Z for i, Z in enumerate((u, v, w))))
    return P

def flip_any(P, rng, tries=200):
    """a(x)b(x)c + a(x)b'(x)c' = a(x)(b + lam b')(x)c + a(x)b'(x)(c' - lam c), an zufaelliger Stelle."""
    P = list(P); r = len(P)
    for _ in range(tries):
        s, t = rng.sample(range(r), 2); pos = rng.randrange(3)
        c = prop(P[s][pos], P[t][pos])
        if c is None: continue
        o1, o2 = [i for i in range(3) if i != pos]
        if rng.random() < 0.5: o1, o2 = o2, o1
        lam = Fr(rng.choice([-2, -1, 1, 2]))
        Xs = list(P[s]); Xt = list(P[t])
        Xs[o1] = smul(c, Xs[o1])                 # nun gemeinsamer Faktor P[t][pos]
        Xs[pos] = P[t][pos]
        ns = list(Xs); nt = list(Xt)
        ns[o1] = add(Xs[o1], Xt[o1], lam)        # b + lam b'
        nt[o2] = add(Xt[o2], Xs[o2], -lam)       # c' - lam c
        if all(x == 0 for x in flat(ns[o1])) or all(x == 0 for x in flat(nt[o2])): continue
        P[s] = tuple(ns); P[t] = tuple(nt)
        return P
    return P

def main():
    per = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    bases = []
    for mm in (1, 2, 3):
        bases.append((f"standard-m{mm}", mm, g.standard(3, mm)))
    for name in ("3x2x5-r25-hk71.json",):
        n, m, r, P = g.load(g.REPO / "verfahren" / name); bases.append((name, m, P))
    for mm, roots in ((1, range(6)), (1, (0, 1, 2, 3, 5, 8)), (2, range(6))):
        bases.append((f"lagrange-m{mm}", mm, g.lagrange(mm, [Fr(x) for x in roots])))
    hist = collections.Counter(); histFE = collections.Counter(); v0pos = 0; bad = []; n = 3; tot = 0; notdirect = 0; t0 = time.time()
    for name, m, P0 in bases:
        for it in range(per):
            P = list(P0)
            for _ in range(rng.randint(0, 6)):
                P = split_any(P, rng) if rng.random() < 0.4 else flip_any(P, rng)
            P = [T for T in P if all(any(x != 0 for x in flat(Z)) for Z in T)]
            if not g.brent_ok(n, m, P): raise SystemExit(f"Brent verletzt bei {name}: Fehler im Erzeuger")
            for _ in range(30):
                S, T = g.rand_inv(n, rng, -3, 3), g.rand_inv(2, rng, -3, 3)
                Q = g.change(P, S, T)
                if all(u[0][0] != 0 for u, _, _ in Q): break
            else: continue
            Q = g.scale(Q); x = check(n, m, len(Q), Q); inv = g.invariants(n, m, len(Q), Q); tot += 1
            assert inv["eta"] == x["eta"] and inv["delta"] == x["delta"]
            x["FE"] = inv["FE"]; x["e"] = inv["e"]; x["dimV0"] = inv["dimV0"]
            if not x["direct"]: notdirect += 1
            hist[(x["d"], x["eta"])] += 1
            if x["FE"]: histFE[(x["d"], x["eta"])] += 1
            if x["dimV0"] > 0: v0pos += 1
            if x["eta"] > x["d"]: bad.append((name, m, len(Q), x))
    print("Verfahren", tot, "| K' + Theta(J30) nicht direkt:", notdirect, "| Sekunden", round(time.time() - t0))
    print("Haeufigkeit (d, eta):", sorted(hist.items()))
    print("davon mit (FE):", sum(histFE.values()), "| Haeufigkeit (d, eta) unter (FE):", sorted(histFE.items()))
    print("Verfahren mit dim V_0 > 0:", v0pos)
    print("Verstoesse eta > d:", len(bad), "| davon mit (FE):", sum(1 for b in bad if b[3]["FE"]))
    for b in sorted(bad, key=lambda b: (not b[3]["FE"], b[3]["d"]))[:12]: print("  ", b)

if __name__ == "__main__":
    main()
