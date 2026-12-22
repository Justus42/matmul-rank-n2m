"""Independent rebuild of the finite test in chatgpt-a13-restfall.md (Python 3.10+, stdlib).

Written without reusing code from a13verify.py.  Differences in method:
  * frame sets are enumerated as bitmasks over the 18 candidate frames;
  * optionally over ALL 35 three-point sets H (no GL3 reduction), option --allH;
  * the universal right space is F2^(2N) modulo the group sums, realised by an explicit
    complement basis; a one-dimensional kernel <u> is applied by adding u to the relation
    list and recomputing a reduced row echelon form;
  * every rank is computed by one helper `rank`, tensors are 3 x w bit-matrices
    flattened column-wise (left index outer), not shifted blocks of the same layout.
Necessary conditions are restated from the report text, not copied from the program.
"""
import sys
from itertools import combinations, permutations
from collections import Counter

PTS = range(1, 8)
LINES = sorted({frozenset((a, b, a ^ b)) for a in PTS for b in PTS if a != b}, key=sorted)
FRAMES = [fr for L in LINES for fr in permutations(sorted(L))]  # fr[c] = point of colour c


def rank(vecs):
    piv = {}
    r = 0
    for v in vecs:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v
                r += 1
                break
    return r


def rref(vecs):
    piv = {}
    for v in vecs:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v
                break
    # full reduction
    for h in sorted(piv):
        for g in piv:
            if g != h and (piv[g] >> h) & 1:
                piv[g] ^= piv[h]
    return piv


def project(piv, v):
    """coordinates of v in F2^M / span(piv), as integer over the free (non-pivot) bits"""
    for h, p in piv.items():
        if (v >> h) & 1:
            v ^= p
    return v  # pivots cleared: representative with support on free bits


def tensor(P, u, width):
    # P in F2^3 (bits), u in F2^width; result bits: index j*width + i for P_j u_i
    x = 0
    for j in range(3):
        if (P >> j) & 1:
            x |= u << (j * width)
    return x


def main():
    allH = "--allH" in sys.argv
    Hs = [tuple(h) for h in combinations(PTS, 3)] if allH else [(1, 2, 3), (1, 2, 4)]
    tally = Counter()
    prof = Counter()
    survivors = []
    for H in Hs:
        col = H[0] ^ H[1] == H[2]
        cand = [f for f in FRAMES if f[0] in H]
        assert len(cand) == 18
        for mask in range(1, 1 << 18):
            N = bin(mask).count("1")
            if N < 6 or N > 14:
                continue
            F = [cand[i] for i in range(18) if (mask >> i) & 1]
            groups = {}
            for t, f in enumerate(F):
                for c in range(3):
                    groups.setdefault((f[c], c), []).append(t)
            if any(len(g) < 2 for g in groups.values()):
                continue
            if len({frozenset(f) for f in F}) < 6:
                continue
            S = [sum(1 for (P, c) in groups if c == i) for i in range(3)]
            if S[0] != 3 or S[2] > 6 or sum(S) > N + 2:
                continue
            tally[col, "opus"] += 1
            if N > 11:
                tally[col, "N>11"] += 1
                continue
            M = 2 * N
            val = lambda t, c: (1 << (2 * t)) if c == 0 else (1 << (2 * t + 1)) if c == 1 else (3 << (2 * t))
            base_rel = []
            for (P, c), g in groups.items():
                s = 0
                for t in g:
                    s ^= val(t, c)
                base_rel.append(s)
            piv0 = rref(base_rel)
            n = M - len(piv0)
            free0 = [i for i in range(M) if i not in piv0]

            def run(piv, wdim):
                # coordinates: compress free bits of this rref to 0..wdim-1
                free = [i for i in range(M) if i not in piv]
                assert len(free) == wdim
                idx = {b: k for k, b in enumerate(free)}

                def coord(v):
                    v = project(piv, v)
                    out = 0
                    for b, k in idx.items():
                        if (v >> b) & 1:
                            out |= 1 << k
                    return out
                U = [[coord(val(t, c)) for c in range(3)] for t in range(N)]
                ends = [tensor(F[t][c], U[t][c], wdim) for t in range(N) for c in range(3)]
                cls = [tensor(F[t][1], U[t][0], wdim) for t in range(N)]
                rE = rank(ends)
                rEC = rank(ends + cls)
                return U, rE, rEC - rE

            U, rE, rc = run(piv0, n)
            if rc != N:
                tally[col, "universal class test"] += 1
                continue
            assert n in (N, N + 1), n
            tally[col, "quotient test"] += 1
            kernels = [None] if n == N else [None] + list(range(1, 1 << n))
            for k in kernels:
                if k is None:
                    piv, wdim = piv0, n
                else:
                    # lift k (coords on free0) to F2^M and add as relation
                    lift = 0
                    for j, b in enumerate(free0):
                        if (k >> j) & 1:
                            lift |= 1 << b
                    piv = rref(base_rel + [lift])
                    wdim = n - 1
                Uq, rE, rc = run(piv, wdim)
                dims = {gp: rank([Uq[t][gp[1]] for t in g]) for gp, g in groups.items()}
                # (i) a group with s positions has independent classes in (A/P) (x) D_P
                if any(len(g) > 2 * dims[gp] for gp, g in groups.items()):
                    continue
                # (ii) colour-0 groups: exactly one local relation
                if any(dims[gp] != len(g) - 1 for gp, g in groups.items() if gp[1] == 0):
                    continue
                d = [sum(x for (P, c), x in dims.items() if c == i) for i in range(3)]
                w = [rank([Uq[t][i] for t in range(N)]) for i in range(3)]
                # (iii) colour 1 is right-direct
                if d[1] != w[1]:
                    continue
                # (iv) colour budgets sum_P dim D_Pc = (11,7,8), w = (8,7,8)
                if any(d[i] > (11, 7, 8)[i] for i in range(3)):
                    continue
                if any(w[i] + (14 - N) < (8, 7, 8)[i] for i in range(3)):
                    continue
                # (v) endpoint tensors have rank D^T, classes independent modulo them
                if rE != sum(d) or rc != N:
                    continue
                key = (col, N, wdim, tuple(d), tuple(w))
                prof[key] += 1
                if wdim + (8 - w[0]) + (7 - w[1]) >= 13:
                    survivors.append((H, F, k))
    for k, v in sorted(tally.items()):
        print("tally", k, v)
    for k, v in sorted(prof.items()):
        cols, N, W, d, w = k
        best = min(W + (8 - w[0]) + (7 - w[1]),
                   W + (8 - w[0]) + (8 - w[2]),
                   W + (7 - w[1]) + (8 - w[2]))
        print("profile", "collinear" if cols else "noncollinear", N, W, d, w, v,
              "bound01", W + (8 - w[0]) + (7 - w[1]), "min over pairs", best)
    print("survivors (bound >= 13):", len(survivors))
    for H, F, k in survivors:
        print(" H", H, "kernel", k, "frames", F)


if __name__ == "__main__":
    main()
