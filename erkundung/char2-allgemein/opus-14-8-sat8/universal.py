"""Independent re-implementation of the universal Brent span test (report section 4).

Differences to lift.cpp: works in the original coordinates of the model
(X = ker eq inside F2^n), not in the 14 transformed ones; the Omega products
are parametrised by the A2 form (chatgpt-a2-webs-f2.md section 1)
    G rho(z) = lambda_G ell(z) + L_1(G;z) u_1 + L_2(G;z) u_2,  u_i in A, lambda in V_H^*,
instead of solving ell x G rho = L_1 T_1 + L_2 T_2 with ell . T_i = 0 directly.
Products ell (x) rho are tensors in (A (x) P1) (x) (F2^n (x) P1); the targets are
tau_{i,x} = e_i z0 (x) x z1 + e_i z1 (x) x z0 for a basis x of X.

Output per table: rank of the span, number of basis targets outside, codimension
of the reachable target space, and (dim V_sat = 8 models only) the number of i
with e_i (x) J outside the phi projection of the span (-1 otherwise).
Usage: universal.py MODEL YTABLES [LIMIT] [-part=R/K] [-twist] [-fault=noomega|noblocks|nolambda]
  -part=R/K: only tables with index = R mod K (the index is printed first)
  -twist: replace every table by an equivalent one (row GL2, inner GL2, model shift)
"""
import os
import runpy
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FAULT = next((a[7:] for a in sys.argv[1:] if a.startswith("-fault=")), "")
PART = next((tuple(map(int, a[6:].split("/"))) for a in sys.argv[1:] if a.startswith("-part=")), (0, 1))
GL2 = [(1, 0, 0, 1), (0, 1, 1, 0), (1, 1, 0, 1), (1, 0, 1, 1), (0, 1, 1, 1), (1, 1, 1, 0)]


def basis(vs):
    b = {}
    for x in vs:
        while x:
            i = x.bit_length() - 1
            if i in b:
                x ^= b[i]
            else:
                b[i] = x
                break
    return b


def member(x, b):  # True iff x lies in the span with pivot dictionary b
    while x:
        i = x.bit_length() - 1
        if i not in b:
            return False
        x ^= b[i]
    return True


def kernel(rows, n):
    b = basis(rows)
    for i in sorted(b, reverse=True):
        for j in b:
            if j != i and b[j] >> i & 1:
                b[j] ^= b[i]
    out = []
    for i in range(n):
        if i in b:
            continue
        x = 1 << i
        for j in b:
            if b[j] >> i & 1:
                x |= 1 << j
        out.append(x)
    return out


def xsum(it):
    r = 0
    for x in it:
        r ^= x
    return r


def dot(a, b):
    return bin(a & b).count("1") & 1


def cross(a, b):
    return sum((((a >> j & 1) & (b >> k & 1)) ^ ((a >> k & 1) & (b >> j & 1))) << i
               for i, (j, k) in enumerate(((1, 2), (2, 0), (0, 1))))


MODELS = {}
for path in (os.path.join(HERE, "models8.py"), os.path.join(HERE, "..", "opus-14-8-siebener", "models.py")):
    if os.path.exists(path):
        MODELS.update(dict(runpy.run_path(path, run_name="models")["MODELS"]))


def twist(M, idx, shifts):
    q = [[[(M >> (k * 14 + r * 7 + g)) & 1 for k in range(2)] for g in range(7)] for r in range(2)]
    a, b, c, d = GL2[idx % 6]
    q = [[[(a & q[0][g][k]) ^ (b & q[1][g][k]) for k in range(2)] for g in range(7)],
         [[(c & q[0][g][k]) ^ (d & q[1][g][k]) for k in range(2)] for g in range(7)]]
    s00, s01, s10, s11 = GL2[(idx // 6) % 6]
    q = [[[(f[0] & s00) ^ (f[1] & s10), (f[0] & s01) ^ (f[1] & s11)] for f in row] for row in q]
    for t, sh in enumerate(shifts):
        if (idx // 36) >> t & 1:
            for i, j in sh:
                for r in range(2):
                    for k in range(2):
                        q[r][i][k] ^= q[r][5 + j][k]
    return sum(q[r][g][k] << (k * 14 + r * 7 + g) for r in range(2) for g in range(7) for k in range(2))


def run(name, tfile, limit, twisted=False):
    n, eq, G, shifts, pts = MODELS[name]
    X = kernel(eq, n)
    assert len(X) == 14
    W = n
    phi_bit = 15 if n == 16 else None
    Gx = lambda g, x: sum(dot(G[g][j], x) << j for j in range(3))

    def tens(l0, l1, r0, r1):
        t = 0
        for k, l in ((0, l0), (1, l1)):
            for a in range(3):
                if l >> a & 1:
                    t ^= r0 << (2 * W * (3 * k + a))
                    t ^= r1 << (2 * W * (3 * k + a) + W)
        return t

    targets = [tens(1 << i, 0, 0, x) ^ tens(0, 1 << i, x, 0) for i in range(3) for x in X]
    pure_products = []
    for p in range(1, 8):
        rows = [sum(((cross(p, Gx(g, X[b])) >> j) & 1) << b for b in range(14)) for g in range(7) for j in range(3)]
        for c in kernel(rows, 14):
            x = xsum(X[b] for b in range(14) if c >> b & 1)
            for k in range(2):
                for m in range(2):
                    l, r = [0, 0], [0, 0]
                    l[k], r[m] = p, x
                    pure_products.append((l[0], l[1], r[0], r[1]))
    out = []
    for count, line in enumerate(open(tfile)):
        if count >= limit:
            break
        if count % PART[1] != PART[0]:
            continue
        M = int(line.split()[0])
        if twisted:
            M = twist(M, count, shifts)
        L = lambda i, k, g: (M >> (k * 14 + i * 7 + g)) & 1  # row i, coefficient of z_k
        prods = list(pure_products)
        if FAULT != "noblocks":  # extra Y blocks: p x G rho(z) = L_1(G;z) d_1 + L_2(G;z) d_2
            for p in range(1, 8):
                rows = []
                for g in range(7):
                    for k in range(2):
                        for j in range(3):
                            r = sum(((cross(p, Gx(g, X[b])) >> j) & 1) << (14 * k + b) for b in range(14))
                            for i in range(2):
                                if L(i, k, g):
                                    r |= 1 << (28 + 3 * i + j)
                            rows.append(r)
                for s in kernel(rows, 34):
                    r0 = xsum(X[b] for b in range(14) if s >> b & 1)
                    r1 = xsum(X[b] for b in range(14) if s >> (14 + b) & 1)
                    prods += [(p, 0, r0, r1), (0, p, r0, r1)]
        if FAULT != "noomega":  # Omega: rank-two left, A2 form
            for A0 in range(8):
                for A1 in range(8):
                    if not cross(A0, A1):
                        continue
                    rows = []
                    for g in range(7):
                        for k, Ak in ((0, A0), (1, A1)):
                            for j in range(3):
                                r = sum(((Gx(g, X[b]) >> j) & 1) << (14 * k + b) for b in range(14))
                                if Ak >> j & 1 and FAULT != "nolambda":
                                    r |= 1 << (28 + g)
                                for i in range(2):
                                    if L(i, k, g):
                                        r |= 1 << (35 + 3 * i + j)
                                rows.append(r)
                    for s in kernel(rows, 41):
                        r0 = xsum(X[b] for b in range(14) if s >> b & 1)
                        r1 = xsum(X[b] for b in range(14) if s >> (14 + b) & 1)
                        prods.append((A0, A1, r0, r1))
        B = basis(tens(*q) for q in prods)
        bad = sum(1 for t in targets if not member(t, B))
        codim = len(basis(list(B.values()) + targets)) - len(B)
        phimiss = -1
        if phi_bit is not None:  # projection rho -> phi(rho): tensors in A (x) F2^(2x2)
            proj = []
            for A0, A1, r0, r1 in prods:
                v = 0
                for a in range(3):
                    for k, Ak in ((0, A0), (1, A1)):
                        if Ak >> a & 1:
                            for m, r in ((0, r0), (1, r1)):
                                if r >> phi_bit & 1:
                                    v ^= 1 << (4 * a + 2 * k + m)
                proj.append(v)
            pb = basis(proj)
            phimiss = sum(1 for a in range(3) if not member(0b0110 << (4 * a), pb))
        out.append((count, M, len(B), bad, codim, phimiss))
    return out


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    name, tfile = args[0], args[1]
    limit = int(args[2]) if len(args) > 2 else 10 ** 9
    for count, M, rk, bad, codim, phimiss in run(name, tfile, limit, "-twist" in sys.argv):
        if "-twist" in sys.argv:
            print(count, rk, codim)
        else:
            print(count, M, rk, bad, codim, phimiss)
