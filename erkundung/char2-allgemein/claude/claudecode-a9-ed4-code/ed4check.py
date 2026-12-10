"""ed4check.py -- verify solutions of ed4gen (m = 1) from scratch and measure the Jacobi rank.
usage: python3 ed4check.py solfile [maxlines]"""
import sys
from ed4lib import *

def parse(line):
    v = list(map(int, line.split()[1:])); k = v[0]; v = v[1:]
    pts = [(v[2 * i], v[2 * i + 1]) for i in range(7)]; n1, n2 = v[14], v[15]
    c = v[16:25]; t = v[25:33]
    return k, pts, n1, n2, c, t

def mkparams(f, pts, hn, c, t):
    c0 = f.inv(c[0]); c = [f.mul(x, c0) for x in c]            # normalise c[0] = 1
    th = [t[5], t[4], t[7], t[6]]
    return Params([(N(x), N(y)) for x, y in pts], N(t[1]), [N(x) for x in th], [N(x) for x in c],
                  [(N(a), N(b)) for a, b in hn])

def varlist(p):
    """list of (container, index) for all unknowns: points(14), b, th(4), c[1..8], n's"""
    v = []
    for i in range(7): v.append(("pts", i, 0)); v.append(("pts", i, 1))
    v.append(("b", 0, 0))
    for i in range(4): v.append(("th", i, 0))
    for i in range(1, 9): v.append(("c", i, 0))
    for j in range(len(p.hn)): v.append(("hn", j, 0)); v.append(("hn", j, 1))
    return v

def setdual(p, var, val):
    kind, i, s = var
    if kind == "pts": x = list(p.pts[i]); x[s] = Num(x[s].a, val); p.pts[i] = tuple(x)
    elif kind == "b": p.b = Num(p.b.a, val)
    elif kind == "th": p.th[i] = Num(p.th[i].a, val)
    elif kind == "c": p.c[i] = Num(p.c[i].a, val)
    elif kind == "hn": x = list(p.hn[i]); x[s] = Num(x[s].a, val); p.hn[i] = tuple(x)

def jacobian(f, pts, hn, c, t):
    base = mkparams(f, pts, hn, c, t)
    vs = varlist(base); cols = []
    for var in vs:
        p = mkparams(f, pts, hn, c, t); setdual(p, var, 1)
        r = residuals(p); cols.append([x.b for x in r])
    r0 = residuals(mkparams(f, pts, hn, c, t))
    assert all(x.a == 0 for x in r0), "residual not zero"
    J = [[cols[j][i] for j in range(len(vs))] for i in range(len(r0))]
    return J, len(vs), len(r0)

def step123_checks(f, pts, hn, c, t):
    """independent checks of steps 1-4 (m = len(hn)) with plain integers"""
    Num.f = f
    P = [[1, 1, 0]] + [[1, x, y] for x, y in pts]
    cr = lambda u, v: [f.mul(u[1], v[2]) ^ f.mul(u[2], v[1]), f.mul(u[2], v[0]) ^ f.mul(u[0], v[2]), f.mul(u[0], v[1]) ^ f.mul(u[1], v[0])]
    dt = lambda u, v: f.mul(u[0], v[0]) ^ f.mul(u[1], v[1]) ^ f.mul(u[2], v[2])
    out = {}
    nl = [cr(P[a], P[b]) for a, b in LINE_PTS]
    nu = [[f.mul(x, x) for x in n] for n in nl]
    out["E-Schnitte affin"] = all(n[2] != 0 for n in nl)
    out["Aussenpunkte x!=0, verschieden"] = all(P[i][1] for i in range(8)) and len({tuple(p) for p in P}) == 8
    out["Inzidenzen exakt"] = all((dt(nl[L], P[i]) == 0) == (i in LINE_PTS[L]) for L in range(5) for i in range(8))
    Hn = [[1, a, b] for a, b in hn]
    out["n_j(P)!=0"] = all(dt(n, p) for n in Hn for p in P)
    normals = [[0, 1, 0]] + nl + Hn
    out["Normalen verschieden"] = len({tuple(n) for n in [tuple(x) for x in normals]}) == len(normals)
    # normalise projectively for distinctness test
    def nrm(n):
        i = next(i for i in range(3) if n[i]); iv = f.inv(n[i]); return tuple(f.mul(x, iv) for x in n)
    out["Normalen projektiv verschieden"] = len({nrm(n) for n in normals}) == len(normals)
    out["kubischer Rang"] = (cubic_rank(f, normals), len(normals))
    # Y decomposition
    h = [nu[LINE_OF[m + 1]] for m in range(7)] + [[1, 1, 0], [0, 0, 1]]
    own = [m + 1 for m in range(7)] + [0, 0]
    Ym = [[f.mul(P[own[m]][a], h[m][b]) for a in range(3) for b in range(3)] for m in range(9)]
    out["Y direkte Summe (Rang 9)"] = rank(f, Ym) == 9
    tt = t
    gP = lambda i: ([f.mul(c[7], 1) ^ 0, 0, 0] if False else None)
    g = []
    for i in range(8):
        if i == 0: g.append([c[7], c[7], c[8]])
        else: g.append([f.mul(c[i - 1], x) for x in nu[LINE_OF[i]]])
    xs = [P[i][1] for i in range(8)]
    S1 = [0, 0, 0]; S2 = [0, 0, 0]
    for i in range(8):
        for r in range(3): S1[r] ^= f.mul(xs[i], g[i][r]); S2[r] ^= f.mul(f.mul(tt[i], xs[i]), g[i][r])
    out["Sum n_E g = 0, Sum t n_E g = 0"] = (S1 == [0, 0, 0] and S2 == [0, 0, 0])
    def tens(i):
        return [f.mul(f.mul(xs[i], P[i][a]), g[i][b]) for a in range(3) for b in range(3)]
    K = [tens(i) for i in range(8)]
    k1 = [0] * 9; k2 = [0] * 9
    for i in range(8):
        for r in range(9): k1[r] ^= K[i][r]; k2[r] ^= f.mul(tt[i], K[i][r])
    out["Sum K, Sum tK unabhaengig"] = rank(f, [k1, k2]) == 2
    fe = []
    for j, n in enumerate(Hn):
        nuj = [f.mul(x, x) for x in n]
        Z = [[0] * 3 for _ in range(3)]; Zp = [[0] * 3 for _ in range(3)]
        for i in range(8):
            ci = f.mul(xs[i], f.inv(dt(n, P[i])))
            for a in range(3):
                for b in range(3):
                    e = f.mul(f.mul(ci, P[i][a]), g[i][b]); Z[a][b] ^= e; Zp[a][b] ^= f.mul(tt[i], e)
        m = next(m for m in range(3) if nuj[m]); iv = f.inv(nuj[m])
        A = [f.mul(Z[a][m], iv) for a in range(3)]; B = [f.mul(Zp[a][m], iv) for a in range(3)]
        pure = all(Z[a][b] == f.mul(A[a], nuj[b]) and Zp[a][b] == f.mul(B[a], nuj[b]) for a in range(3) for b in range(3))
        nE = lambda v: v[1]
        e0 = lambda v: v[0]
        ok = dict(rein=pure, nA=dt(n, A) == 0, nB=dt(n, B) == 0, e0A=e0(A) != 0, nEA=nE(A) != 0, nEB=nE(B) == 0,
                  unabh=rank(f, [A, B]) == 2)
        out["H%d: Z=A(x)nu, Z'=B(x)nu, ..." % (j + 1)] = ok
        if all(ok.values()):
            e0i = f.inv(e0(A)); a_ = [f.mul(x, e0i) for x in A]; b_ = [f.mul(x, e0i) for x in B]
            out["H%d: [a_j] != Aussenpunkt" % (j + 1)] = all(nrm(a_) != nrm(p) for p in P)
    return out

if __name__ == "__main__":
    lines = [l for l in open(sys.argv[1]) if l.startswith("SOL")]
    mx = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    for line in lines[:mx]:
        k, pts, n1, n2, c, t = parse(line)
        f = F(k); Num.f = f
        print("k=%d  pts=%s n=(1,%d,%d)  t=%s" % (k, pts, n1, n2, t))
        for key, v in step123_checks(f, pts, [(n1, n2)], c, t).items(): print("   ", key, v)
        J, nv, ne = jacobian(f, pts, [(n1, n2)], c, t)
        r = rank(f, J)
        print("    Jacobian: %d Gleichungen, %d Unbekannte, Rang %d, lokale Dimension (Tangentialraum) %d" % (ne, nv, r, nv - r))
