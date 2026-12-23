"""Independent recomputation for the review of chatgpt-f2-kopplungspreis-44-9.md.

Exact integer / GF(2^8) arithmetic only. Written without using the author's checker.
Sections:
  A  elimination DIM1/DIM2 -> n, h*, dim S (symbolic, linear forms)
  B  chain (K) as an identity of linear forms
  C  bound (B): maximal k per m from the case analysis of Sec. 5, versus the closed formula
  D  table of Sec. 5 (old / new / construction)
  E  boundary m = 9k+2, k >= 5 (Sec. 6) by enumeration of the integer budget
  F  Fano cubic kernel over F_2 (Sec. 3)
  G  GF(2^8) identities used in Sec. 2 and Sec. 3
"""
from fractions import Fraction
from itertools import product
import random

# ---------------------------------------------------------------- A
VARS = ["m", "k", "g", "d", "e", "s", "v", "hs", "x", "n", "r"]


def lf(**kw):
    return {key: Fraction(val) for key, val in kw.items() if val}


def add(*fs):
    out = {}
    for f in fs:
        for key, val in f.items():
            out[key] = out.get(key, 0) + val
    return {key: val for key, val in out.items() if val}


def scale(c, f):
    return {key: c * val for key, val in f.items() if c * val}


def subst(f, var, expr):
    if var not in f:
        return dict(f)
    c = f[var]
    rest = {key: val for key, val in f.items() if key != var}
    return add(rest, scale(c, expr))


# r = 5m - k, x = 5r - 24m, v = n - s (Lean: v = n - s)
x_expr = lf(m=1, k=-5)                      # x = 5(5m-k) - 24m
# DIM1: x = v + g + 2d + 2e + h*  ->  h* = x - v - g - 2d - 2e
hs_expr = add(x_expr, lf(v=-1, g=-1, d=-2, e=-2))
# DIM2: 5s = 3m - 8x + 10g + 15d + 15e + 5h*   ->   0 = rhs - 5s
dim2 = add(lf(m=3), scale(-8, x_expr), lf(g=10, d=15, e=15), scale(5, hs_expr), lf(s=-5))
dim2 = subst(dim2, "v", lf(n=1, s=-1))
# dim2 == 0 solved for n
cn = dim2["n"]
n_expr = scale(Fraction(-1) / cn, {key: val for key, val in dim2.items() if key != "n"})
print("A  n =", {key: str(val) for key, val in sorted(n_expr.items())})
assert n_expr == lf(k=3, g=1, d=1, e=1), "n = 3k+g+d+e fails"
hs_n = subst(subst(hs_expr, "v", lf(n=1, s=-1)), "n", n_expr)
print("A  h* =", {key: str(val) for key, val in sorted(hs_n.items())})
assert hs_n == lf(m=1, k=-8, g=-2, d=-3, e=-3, s=1)
# dim K' = r - 3m (Lean decomp_finrank_Kprime), g = dim K' - dim S
dimS = add(lf(m=5, k=-1), lf(m=-3), lf(g=-1))
print("A  dim S =", {key: str(val) for key, val in sorted(dimS.items())})
assert dimS == lf(m=2, k=-1, g=-1)
print("A  s enters only h*: n and dim S do not depend on s")

# ---------------------------------------------------------------- B
# m >= 3n - rho_H >= 3n - u_S >= 3n - (d + q - nu)
lhs = add(scale(3, n_expr), lf(d=-1, q=-1, nu=1))
rhs = add(lf(k=9, g=2, d=1, e=3, nu=1), lf(g=1, d=1, q=-1))
assert add(lhs, scale(-1, rhs)) == {}
print("B  3n - d - q + nu == 9k + 2g + d + 3e + nu + (g+d-q): identity holds")
# the same chain with u instead of u_S (rho_H <= u, u + nu <= g + d + q)
lhs_u = add(scale(3, n_expr), lf(g=-1, d=-1, q=-1, nu=1))
print("B  variant with u: 3n - g - d - q + nu =", {key: str(val) for key, val in sorted(lhs_u.items())},
      " (>= 9k + g + d + 3e + nu with q <= g + d)")
assert add(lhs_u, scale(-1, lf(k=9, g=2, d=2, e=3, q=-1, nu=1))) == {}
# Fable (3'): m >= 9k + 3(g+d+e) - rho_H ; needs rho_H <= 3(g+d+e)
print("B  Fable (3'): 3n - rho_H =", {key: str(val) for key, val in sorted(add(scale(3, n_expr), lf(rho=-1)).items())})


# ---------------------------------------------------------------- C
def kmax_cases(m):
    """Largest k >= 0 admitted by the Sec. 5 case analysis (s = 0, h* >= 0)."""
    best = 0
    for k in range(0, m // 8 + 2):
        ok = False
        for g in range(0, m + 1):
            if 2 * g > m - 8 * k:
                break
            for d in range(0, (m - 8 * k - 2 * g) // 3 + 1):
                for e in range(0, (m - 8 * k - 2 * g - 3 * d) // 3 + 1):
                    if d == 0:
                        if 2 * m >= 19 * k + 7 * g + 6 * e:
                            ok = True
                    elif g == 0:
                        # rho_H = 0 branch or rho_H > 0 branch
                        if m >= 9 * k + 3 * d + 3 * e or m >= 9 * k + d + 3 * e + 1:
                            ok = True
                    else:
                        if m >= 9 * k + 2 * g + d + 3 * e:
                            ok = True
                    if ok:
                        break
                if ok:
                    break
            if ok:
                break
        if ok:
            best = k
    return best


def kmax_formula(m):
    return max((2 * m) // 19, (m - 2) // 9, 0)


bad = [m for m in range(1, 401) if kmax_cases(m) != kmax_formula(m)]
print("C  case analysis vs. formula (B), m = 1..400, mismatches:", bad)
assert not bad
for m in range(1, 4001):
    k = kmax_formula(m)
    R = 5 * m - k
    assert 9 * R >= 44 * m + 1, m
    if m >= 20:
        assert 9 * R >= 44 * m + 2, m
print("C  9R >= 44m+1 for 1 <= m <= 4000, and 9R >= 44m+2 for 20 <= m <= 4000")
fails2 = [m for m in range(1, 20) if 9 * (5 * m - kmax_formula(m)) < 44 * m + 2]
print("C  m < 20 where (B) gives only 44m+1:", fails2)
# from Sec. 2 alone (m >= 9k): R >= ceil(44m/9)
print("C  slope gaps: 44/9 - 327/67 =", Fraction(44, 9) - Fraction(327, 67),
      "; 54/11 - 44/9 =", Fraction(54, 11) - Fraction(44, 9))


# ---------------------------------------------------------------- D
def cdiv(a, b):
    return -(-a // b)


def old_bound(m):
    vals = [cdiv(327 * m, 67), 5 * m - max((2 * m) // 19, (m - 3) // 8, 0)]
    if m >= 12:
        vals.append(cdiv(24 * m + 7, 5))
    return max(vals)


def new_bound(m):
    return max(old_bound(m), 5 * m - kmax_formula(m), cdiv(44 * m + 1, 9))


rows = [27, 28, 35, 36, 37, 44, 45, 46, 64, 99]
dot_table = {27: (132, 133, 134), 28: (137, 138, 139), 35: (171, 172, 173), 36: (176, 177, 178),
             37: (181, 182, 183), 44: (215, 216, 218), 45: (220, 221, 223), 46: (225, 226, 228),
             64: (313, 314, 316), 99: (484, 485, 489)}
print("D  m | old | new | 5m - floor(m/16) | as in report")
for m in rows:
    mine = (old_bound(m), new_bound(m), 5 * m - m // 16)
    print("D ", m, *mine, mine == dot_table[m])
    assert mine == dot_table[m]
improved = [m for m in range(13, 201) if new_bound(m) > old_bound(m)]
print("D  13 <= m <= 200 with new > old:", len(improved), "first:", improved[:12])
print("D  is the new bound ever = construction bound (m <= 200)?",
      [m for m in range(13, 201) if new_bound(m) == 5 * m - m // 16][:20])

# ---------------------------------------------------------------- E
found = {}
for k in range(5, 61):
    m = 9 * k + 2
    sols = set()
    for g in range(0, 4):
        for d in range(0, 4):
            for e in range(0, 4):
                n = 3 * k + g + d + e
                h = m - 8 * k - 2 * g - 3 * d - 3 * e
                if h < 0:
                    continue
                if d == 0 and 2 * m < 19 * k + 7 * g + 6 * e:
                    continue
                for q in range(0, g + d + 1):                      # q <= g + d
                    for dOm in range(0, d + 1):                    # 0 <= d_Om <= d
                        for uS in range(0, d + q + 1):             # u_S <= d + q
                            for nu in range(0, d + q - uS + 1):    # u_S + nu <= d + q
                                for u in range(uS, uS + g + 1):    # u_S <= u <= u_S + g
                                    if u > g + dOm + q:            # ell_0 >= 0
                                        continue
                                    for rho in range(max(0, 3 * n - m), uS + 1):   # rho_H <= u_S
                                        if g == 0 and rho > 0 and not rho < dOm + q:   # (K+)
                                            continue
                                        sols.add((g, d, e, rho, 3 * n - rho, h, dOm, q, u))
    found[k] = sols
    shape = {(g, d, e, rho, kH - m, h - (k - 1), dOm, q) for (g, d, e, rho, kH, h, dOm, q, u) in sols}
    us = sorted({s[-1] for s in sols})
    assert shape == {(0, 1, 0, 1, 0, 0, 1, 1)}, (k, shape)
    assert us == [1, 2], (k, us)
print("E  m = 9k+2, 5 <= k <= 60: only g=e=0, d=1, rho_H=1, k_H=m, h*=k-1, d_Om=q=1, u in {1,2}")
# without (K+) the boundary is wider:
k = 5
m = 9 * k + 2
wide = set()
for g in range(0, 4):
    for d in range(0, 4):
        for e in range(0, 4):
            n = 3 * k + g + d + e
            if m - 8 * k - 2 * g - 3 * d - 3 * e < 0:
                continue
            if d == 0 and 2 * m < 19 * k + 7 * g + 6 * e:
                continue
            if 3 * n - m <= g + 2 * d:     # only Sec. 2: rho_H <= u_S <= d + q <= g + 2d
                wide.add((g, d, e))
print("E  k = 5, only Sec. 2 (no (K+)): admissible (g,d,e):", sorted(wide))

# ---------------------------------------------------------------- F
mons = [(a, b, c) for a in range(4) for b in range(4) for c in range(4) if a + b + c == 3]
pts = [p for p in product((0, 1), repeat=3) if any(p)]


def ev(mon, p):
    out = 1
    for exp, val in zip(mon, p):
        out *= val ** exp
    return out % 2


rowsF = [[ev(mon, p) for mon in mons] for p in pts]


def rank_gf2(rowsM):
    rowsM = [r[:] for r in rowsM]
    rk = 0
    ncol = len(rowsM[0])
    for col in range(ncol):
        piv = next((i for i in range(rk, len(rowsM)) if rowsM[i][col]), None)
        if piv is None:
            continue
        rowsM[rk], rowsM[piv] = rowsM[piv], rowsM[rk]
        for i in range(len(rowsM)):
            if i != rk and rowsM[i][col]:
                rowsM[i] = [(u ^ w) for u, w in zip(rowsM[i], rowsM[rk])]
        rk += 1
    return rk


rk = rank_gf2(rowsF)
kern = []
for i in range(3):
    for j in range(i + 1, 3):
        vec = [0] * len(mons)
        m1 = [0, 0, 0]; m1[i] += 2; m1[j] += 1
        m2 = [0, 0, 0]; m2[i] += 1; m2[j] += 2
        vec[mons.index(tuple(m1))] = 1
        vec[mons.index(tuple(m2))] = 1
        kern.append(vec)
for vec in kern:
    assert all(sum(a * b for a, b in zip(row, vec)) % 2 == 0 for row in rowsF)
assert rank_gf2(kern) == 3 and rk == 7 and len(mons) - rk == 3
print("F  cubic monomials:", len(mons), " rank of evaluation at F2^3\\0:", rk,
      " kernel = span{X_i^2 X_j + X_i X_j^2} (dim 3)")

# ---------------------------------------------------------------- G
POLY = 0x11B


def gmul(a, b):
    s = 0
    while b:
        if b & 1:
            s ^= a
        b >>= 1
        a <<= 1
        if a & 0x100:
            a ^= POLY
    return s


def ginv(a):
    for b in range(1, 256):
        if gmul(a, b) == 1:
            return b
    raise ZeroDivisionError


def cross(u, w):
    return [gmul(u[1], w[2]) ^ gmul(u[2], w[1]),
            gmul(u[2], w[0]) ^ gmul(u[0], w[2]),
            gmul(u[0], w[1]) ^ gmul(u[1], w[0])]


def det3(M):
    a = M
    t1 = gmul(a[0][0], gmul(a[1][1], a[2][2]) ^ gmul(a[1][2], a[2][1]))
    t2 = gmul(a[0][1], gmul(a[1][0], a[2][2]) ^ gmul(a[1][2], a[2][0]))
    t3 = gmul(a[0][2], gmul(a[1][0], a[2][1]) ^ gmul(a[1][1], a[2][0]))
    return t1 ^ t2 ^ t3


rnd = random.Random(20261223)
binv = list(product((0, 1), repeat=3))
# G1: a x a^[2] = v0 v1 (v0+v1) lam^-3 (A0 x A1) for binary A0, A1
cnt = 0
for A0 in binv:
    for A1 in binv:
        for _ in range(20):
            v0, v1, lam = rnd.randrange(256), rnd.randrange(256), rnd.randrange(1, 256)
            li = ginv(lam)
            a = [gmul(li, gmul(v0, A0[i]) ^ gmul(v1, A1[i])) for i in range(3)]
            a2 = [gmul(x, x) for x in a]
            lhs = cross(a, a2)
            fac = gmul(gmul(v0, v1), v0 ^ v1)
            fac = gmul(fac, gmul(li, gmul(li, li)))
            rhs = [gmul(fac, c) for c in cross(list(A0), list(A1))]
            assert lhs == rhs
            cnt += 1
print("G1 a x a^[2] = v0 v1 (v0+v1) lam^-3 (A0 x A1):", cnt, "random cases ok")
# G2: det(C^[2]) = det(C)^2
for _ in range(2000):
    C = [[rnd.randrange(256) for _ in range(3)] for _ in range(3)]
    C2 = [[gmul(x, x) for x in row] for row in C]
    dd = det3(C)
    assert det3(C2) == gmul(dd, dd)
print("G2 det(C^[2]) = det(C)^2: 2000 random cases ok")
# G3: Sum_i (Sum_j C_ij a_j)^2 h_i = Sum_j a_j^2 (Sum_i C_ij^2 h_i)  (Frobenius turn, Sec. 2 step 1/3)
for _ in range(2000):
    C = [[rnd.randrange(256) for _ in range(3)] for _ in range(3)]
    aa = [rnd.randrange(256) for _ in range(3)]
    hh = [rnd.randrange(256) for _ in range(3)]
    an = [gmul(C[i][0], aa[0]) ^ gmul(C[i][1], aa[1]) ^ gmul(C[i][2], aa[2]) for i in range(3)]
    lhs = 0
    for i in range(3):
        lhs ^= gmul(gmul(an[i], an[i]), hh[i])
    rhs = 0
    for j in range(3):
        inner = 0
        for i in range(3):
            inner ^= gmul(gmul(C[i][j], C[i][j]), hh[i])
        rhs ^= gmul(gmul(aa[j], aa[j]), inner)
    assert lhs == rhs
print("G3 Frobenius turn under a constant change of outer basis: 2000 cases ok")
# G4: on a Y-place a = mu * P (P binary): Sum a_i^2 h_i = mu * Sum a_i h_i
for P in binv:
    for _ in range(200):
        mu = rnd.randrange(256)
        hh = [rnd.randrange(256) for _ in range(3)]
        a = [gmul(mu, P[i]) for i in range(3)]
        lhs = 0
        s1 = 0
        for i in range(3):
            lhs ^= gmul(gmul(a[i], a[i]), hh[i])
            s1 ^= gmul(a[i], hh[i])
        assert lhs == gmul(mu, s1)
print("G4 Y-place vanishing (binary P): ok")
# G5: Sec. 3 algebra.  For random D (rho x 3) and R (rho x 3) with scalar 'H-coefficients',
# coefficient of X_i X_j^2 in P = sum_l [D_l Q(R_l) + D_l^[2] R_l] equals M_ij + M_ji.
for _ in range(300):
    rho = rnd.randrange(1, 5)
    D = [[rnd.randrange(256) for _ in range(3)] for _ in range(rho)]
    R = [[rnd.randrange(256) for _ in range(3)] for _ in range(rho)]
    coef = {}
    for l in range(rho):
        for i in range(3):
            for j in range(3):
                mon1 = [0, 0, 0]; mon1[i] += 1; mon1[j] += 2      # D_l X_i * X_j^2 h_lj
                mon2 = [0, 0, 0]; mon2[i] += 2; mon2[j] += 1      # d_li X_i^2 * X_j h_lj
                c = gmul(D[l][i], R[l][j])
                for mon in (tuple(mon1), tuple(mon2)):
                    coef[mon] = coef.get(mon, 0) ^ c
    M = [[0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            for l in range(rho):
                M[i][j] ^= gmul(D[l][i], R[l][j])
    for i in range(3):
        assert coef.get(tuple(3 if t == i else 0 for t in range(3)), 0) == 0
        for j in range(3):
            if i != j:
                mon = [0, 0, 0]; mon[i] += 1; mon[j] += 2
                assert coef.get(tuple(mon), 0) == M[i][j] ^ M[j][i]
print("G5 coefficient comparison in Sec. 3 (P formally zero <=> M symmetric): ok")
# G6: symmetric M: a^T M a = sum a_i^2 M_ii; alternating M: M a = a x z, z = (M12, M02, M01)
for _ in range(2000):
    M = [[0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(i, 3):
            M[i][j] = M[j][i] = rnd.randrange(256)
    a = [rnd.randrange(256) for _ in range(3)]
    Ma = [gmul(M[i][0], a[0]) ^ gmul(M[i][1], a[1]) ^ gmul(M[i][2], a[2]) for i in range(3)]
    q = gmul(a[0], Ma[0]) ^ gmul(a[1], Ma[1]) ^ gmul(a[2], Ma[2])
    assert q == gmul(gmul(a[0], a[0]), M[0][0]) ^ gmul(gmul(a[1], a[1]), M[1][1]) ^ gmul(gmul(a[2], a[2]), M[2][2])
    for i in range(3):
        M[i][i] = 0
    Ma = [gmul(M[i][0], a[0]) ^ gmul(M[i][1], a[1]) ^ gmul(M[i][2], a[2]) for i in range(3)]
    z = [M[1][2], M[0][2], M[0][1]]
    assert Ma == cross(a, z)
print("G6 a^T M a = sum a_i^2 M_ii (M symmetric), M a = a x z (M alternating): ok")
# G7: (a x b).h = b.(a x h) in char 2 (Theta o Delta); a.E = 0, a.E' = b.E (Sec. 4)
for _ in range(2000):
    a = [rnd.randrange(256) for _ in range(3)]
    b = [rnd.randrange(256) for _ in range(3)]
    h = [rnd.randrange(256) for _ in range(3)]
    p = [rnd.randrange(256) for _ in range(3)]
    hs_ = rnd.randrange(256)
    dot = lambda u, w: gmul(u[0], w[0]) ^ gmul(u[1], w[1]) ^ gmul(u[2], w[2])
    assert dot(cross(a, b), h) == dot(b, cross(a, h))
    E = [x ^ gmul(y, hs_) for x, y in zip(cross(a, p), cross(a, b))]
    Ep = cross(b, p)
    assert dot(a, E) == 0 and dot(a, Ep) == dot(b, E)
print("G7 (a x b).h = b.(a x h); a.E = 0 and a.E' = b.E: ok")
print("done")
