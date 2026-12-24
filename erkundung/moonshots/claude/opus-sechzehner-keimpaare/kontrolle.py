"""Positive control (report, section 5.3): the real binary schemes with a saving.

The four known binary schemes of length 5m - 1 (two 79s, the 84 and the 89) are tight and
point-direct and have b = 2.  Their relation pairs must pass every test of paare.py: the merged
configuration has the group rank the price balance allows, the real right values satisfy the
group equations, the classes are independent in the universal space and in the real space E / V_0.
A test that killed one of them would be wrong.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fano import FRAMES, FRAME_INDEX, popcount, rank, universal
from typen import enumerate_types, type_names, groups
from paare import equations

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMES = os.path.normpath(os.path.join(HERE, "..", "..", "..", "steigung-fuenf", "pappus"))
NAMES = ["3x2x16-r79-gf2.json", "3x2x16-r79-gf2-codex.json", "3x2x17-r84-gf2.json", "3x2x18-r89-gf2.json"]
COLOURS = [(1, 0), (0, 1), (1, 1)]


def load(name):
    with open(os.path.join(SCHEMES, name)) as fh:
        d = json.load(fh)
    conv = lambda M: [[int(x) & 1 for x in row] for row in M]
    prods = d["products"]
    return d["m"], [conv(p["u"]) for p in prods], [conv(p["v"]) for p in prods], [conv(p["w"]) for p in prods]


def brent(m, A, B, C):
    for i in range(3):
        for a in range(2):
            for b in range(2):
                for j in range(m):
                    acc = [0, 0, 0]
                    for t in range(len(A)):
                        if A[t][i][a] and B[t][b][j]:
                            for ii in range(3):
                                acc[ii] ^= sum(C[t][ii][jj] << jj for jj in range(m))
                    if acc != [((1 << j) if (a == b and ii == i) else 0) for ii in range(3)]:
                        return False
    return True


def tensor(P, v, m):
    return sum(v << (a * m) for a in range(3) if (P >> a) & 1)


def nullspace(rows, n):
    piv = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v
                break
    hs = sorted(piv)
    for h in hs:
        for h2 in hs:
            if h2 != h and (piv[h2] >> h) & 1:
                piv[h2] ^= piv[h]
    out = []
    for f in range(n):
        if f not in piv:
            x = 1 << f
            for h, row in piv.items():
                if (row >> f) & 1:
                    x |= 1 << h
            out.append(x)
    return out


def analyse(name, orbit, names):
    m, A, B, C = load(name)
    r = len(A)
    L = [[sum((((A[t][i][0] & c[0]) ^ (A[t][i][1] & c[1])) << i) for i in range(3)) for c in COLOURS] for t in range(r)]
    R = [[sum((((B[t][0][j] & c[1]) ^ (B[t][1][j] & c[0])) << j) for j in range(m)) for c in COLOURS] for t in range(r)]
    omega = [t for t in range(r) if all(L[t])]
    V0 = [tensor(L[t][c], R[t][c], m) for t in range(r) for c in range(3) if L[t][c]]
    dV0 = rank(V0)
    tight = len(omega) == 6 * m - r and dV0 == 3 * m - len(omega)
    gpc = {}
    for t in omega:
        for c in range(3):
            gpc.setdefault((L[t][c], c), []).append(R[t][c])
    e_tot = sum(rank(v) for v in gpc.values()) - sum(rank([tensor(L[t][c], R[t][c], m) for t in omega]) for c in range(3))
    slots = {key: k for k, key in enumerate(gpc)}
    cols = [sum(R[t][c] << (slots[(L[t][c], c)] * m) for c in range(3)) for t in omega]
    lam = nullspace([sum(((cols[i] >> b) & 1) << i for i in range(len(omega))) for b in range(len(slots) * m)], len(omega))
    print("%s: m=%d r=%d Brent=%s |Omega|=%d tight=%s e_tot=%d dim Lambda=%d"
          % (name, m, r, brent(m, A, B, C), len(omega), tight, e_tot, len(lam)))
    ok = len(lam) == 2 and tight and e_tot == 0
    words = sorted([lam[0], lam[1], lam[0] ^ lam[1]], key=lambda w: (popcount(w), w))
    T1, T2 = words[0], words[1]
    merged = {}
    for i, t in enumerate(omega):
        a, b = (T1 >> i) & 1, (T2 >> i) & 1
        if a or b:
            pat = "C" if a and b else ("A" if a else "B")
            merged.setdefault((FRAME_INDEX[tuple(L[t])], pat), []).append(t)
    typed = sorted(merged)
    vals = []
    for key in typed:
        v1 = v2 = 0
        for t in merged[key]:
            v1 ^= R[t][0]
            v2 ^= R[t][1]
        vals.append((v1, v2, v1 ^ v2))
    eqs = equations(typed)
    rho = rank(eqs)
    satisfied = True
    for e in eqs:
        s = 0
        for p in range(len(typed)):
            for c, bit in ((0, 1), (1, 2)):
                if (e >> (2 * p)) & bit:
                    s ^= vals[p][c]
        satisfied &= s == 0
    u = universal([FRAMES[f] for f, _ in typed], eqs)
    real_classes = [tensor(FRAMES[f][0], vals[p][1], m) for p, (f, _) in enumerate(typed)]
    real_indep = rank(V0 + real_classes) - dV0 == len(typed)
    info = []
    for w in words:
        fs = 0
        for i, t in enumerate(omega):
            if (w >> i) & 1:
                fs |= 1 << FRAME_INDEX[tuple(L[t])]
        nm = names[orbit[fs]] if fs in orbit else "not in the list (groups %d, frames %d)" % (len(groups(fs)), popcount(fs))
        info.append("%d places, type %s" % (popcount(w), nm))
    print("   relations: " + "; ".join(info))
    print("   merged places %d, group rank %d, 2|Omega| - group rank = %d, real values satisfy the equations: %s"
          % (len(typed), rho, 2 * len(omega) - rho, satisfied))
    print("   universal m %d, classes independent %s, R injective %s; real classes independent mod V0: %s"
          % (u["dim"], u["classes"] == len(typed), u["injective"], real_indep))
    ok &= satisfied and u["classes"] == len(typed) and u["injective"] and real_indep and m <= 2 * len(omega) - rho
    return ok


def main():
    reps, orbit = enumerate_types()
    names = type_names(reps)
    ok = all([analyse(n, orbit, names) for n in NAMES])
    print("all checks passed" if ok else "CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
