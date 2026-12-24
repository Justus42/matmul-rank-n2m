"""Independent check of satisfying models of kopplung.py, standard library only.

Reads lines 'MODELL {json}' from the files given as arguments.  For every model it
recomputes directly from the subspaces:
  * closure under addition of every M[c][P];
  * u_c = dim span{P (x) P (x) alpha : alpha in M[c][P]} in A (x) A (x) M
    (mode 'voll', colour 2: span together with Sym^2(A) (x) <alpha*>, alpha* = 8),
    the formula sum dim - dim of the common intersection, and the bound;
  * the rank of the normals n(p,q) (x) alpha of all admissible triples (must be 12);
  * per colour the rank of sum_P P^perp (x) M[c][P].
Prints one line per model and exits 1 if any check fails.
"""
import sys
import json


def dot3(a, b):
    return bin(a & b).count("1") & 1


def cross(p, q):
    for n in range(1, 8):
        if not dot3(n, p) and not dot3(n, q):
            return n
    raise ValueError


def rank(vectors):
    basis = []
    for v in vectors:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    return len(basis)


def tensor_bits(vs, dims):
    flats = [0]
    mult = 1
    for v, d in zip(vs, dims):
        flats = [f + mult * j for f in flats for j in range(d) if v >> j & 1]
        mult *= d
    bits = 0
    for f in flats:
        bits ^= 1 << f
    return bits


def f_bound(j):
    """Lemma S at m = 14, r = 69 with R(n) = 5n (3 <= n < 14), R(2) = 11, R(1) = 6."""
    if j == 14:
        return 27
    n = 14 - j
    return 69 - 3 * j - {1: 6, 2: 11}.get(n, 5 * n)


def subspace_rank_cap(B1, B2):
    return rank(B1) + rank(B2) - rank(B1 + B2)


def lemma_s_families(M):
    U = [[tensor_bits([P, P, a], [3, 3, 4]) for P in range(1, 8) for a in M[c][P - 1]] for c in range(3)]
    subsM = []
    for mask in range(1, 1 << 16, 2):
        el = [v for v in range(16) if mask >> v & 1]
        if all(mask >> (x ^ y) & 1 for x in el for y in el) and len(el) > 1:
            subsM.append([v for v in el if v])
    pts = list(range(1, 8))
    lines = [(p, q, p ^ q) for p in pts for q in pts if p < q < (p ^ q)]
    families = [(P,) for P in pts] + lines + [tuple(pts)]
    viol = tight = total = 0
    worst = -99
    for N in subsM:
        for Q in families:
            S = [tensor_bits([P, a], [3, 4]) for P in Q for a in N]
            sdim = rank(S)
            # A (x) S inside A (x) A (x) M: first factor index i, flat index i + 3 * (flat of S)
            AS = []
            for i in range(3):
                for v in S:
                    w = 0
                    for f in range(12):
                        if v >> f & 1:
                            w |= 1 << (i + 3 * f)
                    AS.append(w)
            tot = sum(subspace_rank_cap(U[c], AS) for c in range(3))
            lim = f_bound(2 + sdim) - 3
            total += 1
            worst = max(worst, tot - lim)
            if tot > lim:
                viol += 1
            elif tot == lim:
                tight += 1
    return viol, tight, total, worst


def check(model):
    full = model["modus"] == "voll"
    M = model["M"]
    bounds = model["schranken"]
    ok = True
    dms = [4, 4, 3 if full else 4]
    report = []
    for c in range(3):
        for P in range(7):
            s = set(M[c][P]) | {0}
            if any((a ^ b) not in s for a in s for b in s):
                ok = False
                report.append("not closed c=%d P=%d" % (c, P + 1))
    us = []
    for c in range(3):
        dm = dms[c]
        sumdim = sum(rank(M[c][P]) for P in range(7))
        common = set(range(1, 1 << dm))
        for P in range(7):
            common &= set(M[c][P])
        capdim = rank(list(common))
        vecs = []
        for P in range(1, 8):
            for a in M[c][P - 1]:
                vecs.append(tensor_bits([P, P, a], [3, 3, dm]))
        u_direct = rank(vecs)
        if u_direct != sumdim - capdim:
            ok = False
            report.append("formula fails c=%d" % c)
        if sumdim > bounds[c]:
            ok = False
            report.append("bound fails c=%d" % c)
        if full and c == 2:
            # in M = F_2^4 with alpha* = 8: preimages of Mbar_P, plus Sym^2 A (x) alpha*
            vecs4 = []
            for P in range(1, 8):
                for a in list(M[2][P - 1]) + [0]:
                    vecs4.append(tensor_bits([P, P, a | 8], [3, 3, 4]))
                    if a:
                        vecs4.append(tensor_bits([P, P, a], [3, 3, 4]))
            us.append((sumdim, capdim, u_direct, rank(vecs4)))
        else:
            us.append((sumdim, capdim, u_direct))
        per = []
        for P in range(1, 8):
            for a in M[c][P - 1]:
                for n in range(1, 8):
                    if not dot3(n, P):
                        per.append(tensor_bits([n, a], [3, dm]))
        us[-1] = us[-1] + (rank(per),)
    normals = []
    count = 0
    for p in range(1, 8):
        for q in range(1, 8):
            if p == q:
                continue
            for a in range(1, 16):
                adm = a in M[0][p - 1] and a in M[1][q - 1]
                if full:
                    adm = adm and (not (a & 7) or (a & 7) in M[2][(p ^ q) - 1])
                else:
                    adm = adm and a in M[2][(p ^ q) - 1]
                if adm:
                    count += 1
                    normals.append(tensor_bits([cross(p, q), a], [3, 4]))
    if not full:
        # Lemma S at the preimages E^{-1}(S), S = Q (x) N for Q in {point, line, A}
        # and N a nonzero subspace of M (exact: dim(U_c cap A (x) A (x) S) with U_c as
        # above).  Bound: sum_c dim(U_c cap A (x) S) <= f(2 + dim S) - 3.
        viol, tight, total, worst = lemma_s_families(M)
        report.append("lemma-S familien: %d Teilraeume, %d mit Gleichheit, %d verletzt, max Ueberschuss %d"
                      % (total, tight, viol, worst))
        if model.get("lemma_s") and viol:
            ok = False
    nr = rank(normals)
    if nr != 12:
        ok = False
        report.append("normal rank %d" % nr)
    return ok, us, count, nr, report


def main(argv):
    allok = True
    n = 0
    for fn in argv:
        for line in open(fn):
            if not line.startswith("MODELL "):
                continue
            model = json.loads(line[len("MODELL "):])
            ok, us, count, nr, report = check(model)
            n += 1
            allok &= ok
            print("modell", model["modus"], "schranken", model["schranken"],
                  "farben (sumdim, schnitt, u, [u in M,] normalenrang je farbe)", us,
                  "zulaessige tripel", count, "normalenrang", nr, "ok" if ok else "FEHLER", report)
    print("geprueft:", n, "modelle")
    if not allok or n == 0:
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
