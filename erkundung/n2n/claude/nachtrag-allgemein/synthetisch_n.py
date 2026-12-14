"""(a) Lemma 11 map mu(C, C') = (C_{i,:} + C'_{i+1,:})_{i<k} is bijective for k = 2..7
    (scalar entries, i.e. dim U = 1; the U-valued case is a direct sum of copies),
    over GF(2), GF(3), GF(1000003).
(b) Pure linear-algebra test of (2), rk Lbar = l - rho, (3) for n-2 components and the
    chain h >= dim H(Gamma) + rk Hbar >= ... (4) with rho := rk F_1, for random low-rank
    maps F_1..F_{n-1}: U -> F^q, n = 6, 7, so that delta > 0 occurs."""
import random
from felder import GFp, GF2k, gf2_irreducible, rank, nullspace, transpose, matmul, dot


def mu_matrix(F, k):
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    idx = {p: t for t, p in enumerate(pairs)}
    npar = len(pairs)

    def entry(which, i, j):  # coefficient vector of c_ij (which = 0: C, 1: C')
        v = [F.zero] * (2 * npar)
        if i == j:
            return v
        if i < j:
            v[which * npar + idx[(i, j)]] = F.one
        else:
            v[which * npar + idx[(j, i)]] = F.neg(F.one)
        return v
    rows = []
    for i in range(k - 1):
        for j in range(k):
            a, b = entry(0, i, j), entry(1, i + 1, j)
            rows.append([F.add(x, y) for x, y in zip(a, b)])
    return rows, 2 * npar


def chain_test(F, rnd, n, q, ranks):
    d = n - 1
    Fs = [matmul(F, [[F.random(rnd) for _ in range(k)] for _ in range(q)],
                 [[F.random(rnd) for _ in range(n)] for _ in range(k)]) for k in ranks]

    def skew(Fs, rs):
        k = len(Fs)
        cols = []
        for a in range(k):
            for b in range(a + 1, k):
                for c in range(n):
                    col = []
                    for blk in range(k):
                        col += ([Fs[b][x][c] for x in range(rs)] if blk == a else
                                [F.neg(Fs[a][x][c]) for x in range(rs)] if blk == b else
                                [F.zero] * rs)
                    cols.append(col)
        return cols
    F1 = Fs[0]
    rho = rank(F, F1)
    l = rank(F, [sum((Fs[i][x] for i in range(d)), []) for x in range(q)])
    h = rank(F, transpose(skew(Fs, q)))
    N = nullspace(F, F1)
    FN = [[dot(F, row, nv) for row in Fj] for Fj in Fs[1:] for nv in N]
    delta = rank(F, FN) if FN else 0
    G = []
    for j in range(1, d):
        for c in range(n):
            col = [Fs[j][x][c] for x in range(q)]
            for blk in range(1, d):
                col += [F.neg(F1[x][c]) for x in range(q)] if blk == j else [F.zero] * q
            G.append(col)
    dHG = rank(F, transpose(G))
    pi = nullspace(F, transpose(F1))
    piF = [matmul(F, pi, Fj) for Fj in Fs[1:]]
    rkLb = rank(F, [sum((piF[i][x] for i in range(d - 1)), []) for x in range(len(pi))])
    rkHb = rank(F, transpose(skew(piF, len(pi))))
    ok = (dHG == (n - 2) * rho + delta and rkLb == l - rho and
          2 * rkHb >= (n - 3) * (l - rho) and h >= dHG + rkHb and
          2 * (h - l) >= 2 * (n - 3) * rho + 2 * delta + (n - 5) * (l - rho))
    return ok, (rho, len(N), delta, dHG, l, h, rkLb, rkHb)


if __name__ == "__main__":
    out = open("synthetisch-n-ausgabe.txt", "w")
    fields = [GFp(2), GFp(3), GFp(1000003), GF2k(31, gf2_irreducible(31))]
    for F in fields[:3]:
        line = F.name + ": mu bijective for k = 2..7: " + str(
            [(k, rank(F, mu_matrix(F, k)[0]) == mu_matrix(F, k)[1] == k * (k - 1))
             for k in range(2, 8)])
        print(line); out.write(line + "\n")
    rnd = random.Random(11)
    for F in fields:
        for n, q in ((6, 9), (7, 11)):
            seen, allok = set(), True
            for _ in range(60):
                ranks = [rnd.choice(range(1, n)) for _ in range(n - 1)]
                ok, inv = chain_test(F, rnd, n, q, ranks)
                allok &= ok
                seen.add(inv)
            line = (f"{F.name}, n = {n}, q = {q}: 60 trials, all checks hold: {allok}; "
                    f"profiles {len(seen)}, with delta > 0: {sum(1 for s in seen if s[2] > 0)}")
            print(line, flush=True); out.write(line + "\n")
    out.close()
