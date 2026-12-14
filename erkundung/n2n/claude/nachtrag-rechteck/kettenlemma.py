"""Synthetic tests of the chain lemma (section 3.3 of chatgpt-rechteck-dreierkette.md).

Lemma: M diagonal over a field F, C a subspace of dimension n >= 3 with
  (11) dim(C + M C) <= n + 1   and   (12) C contains no eigenvector of M (eigenvalue in F).
Then C_1 = {c in C : Mc in C} has dim >= n-1, C_2 = {c in C_1 : Mc in C_1} has dim >= n-2,
and for every nonzero c in C_2 the vectors c, Mc, M^2 c lie in C and are independent.

(a) exhaustive over GF(2) and GF(3) for small (n, N) (all subspaces C, all diagonal M up to
    a joint permutation of coordinates);
(b) random instances over GF(1000003), GF(2^31), GF(3^13), GF(2), GF(3) from two
    generators: Krylov spaces C = <c, Mc, ..., M^{n-1} c> and C inside {c in V : Mc in V}
    for a random (n+1)-dimensional V; M with repeated and zero diagonal entries allowed.
The dimension statements for C_1, C_2 need only (11) and are checked in every instance.
"""
import itertools
import os
import random
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "nachtrag-allgemein"))
from felder import GFp, GF2k, gf2_irreducible, GF3k, gf3_irreducible, rank, nullspace, rref  # noqa


def span_basis(F, vecs):
    return rref(F, vecs)[0] if vecs else []


def preimage_in(F, Cb, Mdiag, Tb):
    """{c in span(Cb) : M c in span(Tb)} as a basis (Cb, Tb bases)."""
    n = len(Cb)
    N = len(Mdiag)
    MC = [[F.mul(Mdiag[k], c[k]) for k in range(N)] for c in Cb]
    # coefficients x (len n), y (len |Tb|) with sum x_i M c_i - sum y_j t_j = 0
    cols = MC + [[F.neg(t[k]) for k in range(N)] for t in Tb]
    rows = [[col[k] for col in cols] for k in range(N)]
    ns = nullspace(F, rows, ncols=len(cols))
    out = []
    for v in ns:
        x = v[:n]
        out.append([sum_(F, [F.mul(x[i], Cb[i][k]) for i in range(n)]) for k in range(N)])
    return span_basis(F, out)


def sum_(F, xs):
    s = F.zero
    for x in xs:
        s = F.add(s, x)
    return s


def analyse(F, Cb, Mdiag, rnd, samples=6, all_c=None):
    n, N = len(Cb), len(Mdiag)
    M = lambda c: [F.mul(Mdiag[k], c[k]) for k in range(N)]
    h11 = rank(F, Cb + [M(c) for c in Cb]) <= n + 1
    eig = False
    for lam in set(Mdiag):
        rows = [[F.mul(F.sub(Mdiag[k], lam), Cb[i][k]) for i in range(n)] for k in range(N)]
        if nullspace(F, rows, ncols=n):
            eig = True
            break
    h12 = not eig
    C1 = preimage_in(F, Cb, Mdiag, Cb)
    C2 = preimage_in(F, C1, Mdiag, C1) if C1 else []
    dims_ok = (not h11) or (len(C1) >= n - 1 and len(C2) >= n - 2)
    chain_ok = True
    if h11 and h12:
        cands = []
        if all_c is not None:
            cands = all_c(C2)
        else:
            for _ in range(samples):
                coef = [F.random(rnd) for _ in C2]
                c = [sum_(F, [F.mul(coef[i], C2[i][k]) for i in range(len(C2))]) for k in range(N)]
                cands.append(c)
            cands += C2
        for c in cands:
            if all(F.is_zero(x) for x in c):
                continue
            ch = [c, M(c), M(M(c))]
            in_C = all(rank(F, Cb + [v]) == n for v in ch)
            chain_ok &= in_C and rank(F, ch) == 3
    return h11, h12, dims_ok, chain_ok


def subspaces(q, n, N):
    """All n-dim subspaces of GF(q)^N as RREF bases (tuples)."""
    for piv in itertools.combinations(range(N), n):
        free = [(i, j) for i in range(n) for j in range(N) if j > piv[i] and j not in piv]
        for vals in itertools.product(range(q), repeat=len(free)):
            B = [[0] * N for _ in range(n)]
            for i in range(n):
                B[i][piv[i]] = 1
            for (i, j), v in zip(free, vals):
                B[i][j] = v
            yield B


def exhaustive(q, n, N, out):
    F = GFp(q)
    rnd = random.Random(0)
    diags = list(itertools.combinations_with_replacement(range(q), N))

    def all_c(C2):
        res = []
        for coef in itertools.product(range(q), repeat=len(C2)):
            res.append([sum(coef[i] * C2[i][k] for i in range(len(C2))) % q for k in range(N)])
        return res
    cnt = {"instances": 0, "(11)": 0, "(11)&(12)": 0, "dims fail": 0, "chain fail": 0}
    for Cb in subspaces(q, n, N):
        for Md in diags:
            h11, h12, dok, cok = analyse(F, Cb, list(Md), rnd, all_c=all_c)
            cnt["instances"] += 1
            cnt["(11)"] += h11
            cnt["(11)&(12)"] += h11 and h12
            cnt["dims fail"] += not dok
            cnt["chain fail"] += not cok
    line = f"exhaustive GF({q}), n = {n}, N = {N}: {cnt}"
    print(line, flush=True)
    out.write(line + "\n")


def random_tests(F, rnd, n, N, trials, out, label):
    cnt = {"instances": 0, "(11)": 0, "(11)&(12)": 0, "dims fail": 0, "chain fail": 0}
    for t in range(trials):
        # diagonal with repeats and zeros
        pool = [F.random(rnd) for _ in range(rnd.randint(2, N))] + [F.zero]
        Md = [rnd.choice(pool) if rnd.random() < 0.3 else F.random(rnd) for _ in range(N)]
        M = lambda c: [F.mul(Md[k], c[k]) for k in range(N)]
        if t % 2 == 0:
            c = [F.random(rnd) for _ in range(N)]
            vecs = [c]
            for _ in range(n - 1):
                vecs.append(M(vecs[-1]))
            Cb = span_basis(F, vecs)
            if t % 4 == 2 and len(Cb) == n:      # perturb: replace last vector randomly in V
                pass
        else:
            V = span_basis(F, [[F.random(rnd) for _ in range(N)] for _ in range(n + 1)])
            W = preimage_in(F, V, Md, V)
            if len(W) < n:
                continue
            coefs = [[F.random(rnd) for _ in W] for _ in range(n)]
            Cb = span_basis(F, [[sum_(F, [F.mul(cf[i], W[i][k]) for i in range(len(W))])
                                 for k in range(N)] for cf in coefs])
        if len(Cb) != n:
            continue
        h11, h12, dok, cok = analyse(F, Cb, Md, rnd)
        cnt["instances"] += 1
        cnt["(11)"] += h11
        cnt["(11)&(12)"] += h11 and h12
        cnt["dims fail"] += not dok
        cnt["chain fail"] += not cok
    line = f"random {label}, n = {n}, N = {N}: {cnt}"
    print(line, flush=True)
    out.write(line + "\n")


if __name__ == "__main__":
    out = open("kettenlemma-ausgabe.txt", "w")
    for q, n, N in ((2, 3, 4), (2, 3, 5), (2, 3, 6), (2, 4, 5), (2, 4, 6), (3, 3, 4), (3, 3, 5),
                    (3, 4, 5)):
        exhaustive(q, n, N, out)
    rnd = random.Random(5)
    f3 = gf3_irreducible(13, random.Random(1))
    for F, label in ((GFp(1000003), "GF(1000003)"), (GF2k(31, gf2_irreducible(31)), "GF(2^31)"),
                     (GF3k(13, f3), "GF(3^13)"), (GFp(2), "GF(2)"), (GFp(3), "GF(3)"),
                     (GFp(7), "GF(7)")):
        for n, N in ((3, 5), (5, 7), (5, 12), (6, 10)):
            random_tests(F, rnd, n, N, 200, out, label)
    out.close()
