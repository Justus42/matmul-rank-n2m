"""Pure linear-algebra test of (2) and of the chain in (3) for random maps
F_1..F_4 : U -> Q (dim U = 5, dim Q = 7) of low rank, so that N = ker F_1 != 0 and
delta > 0 occur.  Here rho := rk F_1 (the chain (2)-(3) does not use maximality)."""
import random
from felder import GFp, GF2k, gf2_irreducible, rank, nullspace, transpose, matmul, dot


def rnd_map(F, rnd, q, u, k):
    X = [[F.random(rnd) for _ in range(k)] for _ in range(q)]
    Y = [[F.random(rnd) for _ in range(u)] for _ in range(k)]
    return matmul(F, X, Y)


def test(F, rnd, ranks):
    q, u = 7, 5
    Fs = [rnd_map(F, rnd, q, u, k) for k in ranks]
    F1 = Fs[0]
    rho = rank(F, F1)
    l = rank(F, [sum((Fs[i][row] for i in range(4)), []) for row in range(q)])
    pairs = [(a, b) for a in range(4) for b in range(a + 1, 4)]
    Hcols = []
    for a, b in pairs:
        for k in range(u):
            col = []
            for blk in range(4):
                col += ([Fs[b][r][k] for r in range(q)] if blk == a else
                        [F.neg(Fs[a][r][k]) for r in range(q)] if blk == b else [F.zero] * q)
            Hcols.append(col)
    h = rank(F, transpose(Hcols))
    N = nullspace(F, F1)
    FN = [[dot(F, row, nv) for row in Fj] for Fj in Fs[1:] for nv in N]
    delta = rank(F, FN) if FN else 0
    G = []
    for j in (1, 2, 3):
        for k in range(u):
            col = [Fs[j][r][k] for r in range(q)]
            for blk in (1, 2, 3):
                col += [F.neg(F1[r][k]) for r in range(q)] if blk == j else [F.zero] * q
            G.append(col)
    dHG = rank(F, transpose(G))
    pi = nullspace(F, transpose(F1))
    piF = [matmul(F, pi, Fj) for Fj in Fs[1:]]
    rkLbar = rank(F, [sum((piF[i][r] for i in range(3)), []) for r in range(len(pi))])
    Hb = []
    for a, b in ((0, 1), (0, 2), (1, 2)):
        for k in range(u):
            col = []
            for blk in range(3):
                col += ([piF[b][r][k] for r in range(len(pi))] if blk == a else
                        [F.neg(piF[a][r][k]) for r in range(len(pi))] if blk == b else
                        [F.zero] * len(pi))
            Hb.append(col)
    rkHbar = rank(F, transpose(Hb))
    ok = (dHG == 3 * rho + delta and rkLbar == l - rho and rkHbar >= rkLbar and
          h >= dHG + rkHbar)
    return ok, (rho, len(N), delta, dHG, l, h, rkLbar, rkHbar)


if __name__ == "__main__":
    rnd = random.Random(7)
    out = open("synthetisch-ausgabe.txt", "w")
    for F in (GFp(1000003), GF2k(31, gf2_irreducible(31)), GFp(2), GFp(3)):
        seen, allok = set(), True
        for trial in range(300):
            ranks = [rnd.choice([1, 2, 3, 4]) for _ in range(4)]
            ok, inv = test(F, rnd, ranks)
            allok &= ok
            seen.add(inv)
        line = (f"{F.name}: 300 trials, all checks hold: {allok}; profiles "
                f"(rho, dim N, delta, dim H(Gamma), l, h, rk Lbar, rk Hbar) seen: "
                f"{len(seen)}, with delta > 0: {sum(1 for s in seen if s[2] > 0)}")
        print(line, flush=True)
        out.write(line + "\n")
    out.close()
