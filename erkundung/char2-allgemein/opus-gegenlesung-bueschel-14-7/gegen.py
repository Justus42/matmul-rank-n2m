"""Independent re-checks for the cross-reading of the two pencil reports on
profile 14.7 (chatgpt-bueschel-14-7.md = B, chatgpt-bueschel-r2.md = R).

Own field arithmetic, own encodings, standard library only. No code is
imported from the reports' program folders.

Parts:
  A  Brent identities behind B (2.2), (B), the raw Frobenius vector and the
     error polynomial W_G(z), on genuine binary decompositions over GF(2^16);
     Lemma F and K35a at the fixed non-binary colour (1, w), w^2 + w + 1 = 0
  B  B section 3.1: binary product-space test (R1, rank two), natural indexing
  C  B section 3.2: GF(4) product-space test at v = (1, w), both null-point modes
  D  B section 4: block facts of 4.1/4.3 by brute force; the table of
     dim W_p^* and dim B^* = 24 + rank(a,b,c,d,e) - L (4.4) by direct spans;
     exhaustive rank(a,b,c,d,e) <= L
  E  R section 2.2: the quotient test B_0 >= 24 by direct spans
  F  small facts: GL3(F2)-orbits on PG(2,4), Fano quadrics, binary root pairs
"""
import json, random, itertools
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
LINES = []
def out(s):
    print(s); LINES.append(s)

# ---------------------------------------------------------------- F2 helpers
def f2_basis(vs):
    piv = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    return piv

def f2_rank(vs): return len(f2_basis(vs))

def f2_reduce(v, piv):
    while v:
        h = v.bit_length() - 1
        if h in piv: v ^= piv[h]
        else: break
    return v

def f2_solve(cols, target, n):
    """cols[j] = image (int) of unit vector j, n unknowns.
    Returns (particular or None, kernel basis) of sum x_j cols[j] = target."""
    piv = {}   # leading bit -> (image, combination)
    kern = []
    for j in range(n):
        v, c = cols[j], 1 << j
        while v:
            h = v.bit_length() - 1
            if h in piv:
                pv, pc = piv[h]; v ^= pv; c ^= pc
            else:
                piv[h] = (v, c); break
        if not v: kern.append(c)
    v, c = target, 0
    while v:
        h = v.bit_length() - 1
        if h not in piv: return None, kern
        pv, pc = piv[h]; v ^= pv; c ^= pc
    return c, kern

def bit(x, i): return (x >> i) & 1
def dot2(x, y): return (x & y).bit_count() & 1

# ---------------------------------------------------------------- GF(2^16)
POLY = 0x1100B                  # x^16 + x^12 + x^3 + x + 1
Q1 = (1 << 16) - 1
EXP = [0] * (2 * Q1); LOG = [0] * (1 << 16)
x = 1
for i in range(Q1):
    EXP[i] = x; LOG[x] = i
    x <<= 1
    if x >> 16: x ^= POLY
assert len(set(EXP[:Q1])) == Q1
for i in range(Q1, 2 * Q1): EXP[i] = EXP[i - Q1]
def gm(a, b): return 0 if a == 0 or b == 0 else EXP[LOG[a] + LOG[b]]
def gi(a): return EXP[(Q1 - LOG[a]) % Q1]
OMEGA = EXP[Q1 // 3]                      # element of order 3, inside GF(2^16)
assert gm(OMEGA, OMEGA) ^ OMEGA ^ 1 == 0

def g_rref(rows, ncols):
    M = [list(r) for r in rows]; piv = []; rk = 0
    for c in range(ncols):
        p = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        iv = gi(M[rk][c]); M[rk] = [gm(iv, e) for e in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]; M[i] = [a ^ gm(f, b) for a, b in zip(M[i], M[rk])]
        piv.append(c); rk += 1
        if rk == len(M): break
    return M[:rk], piv

def g_rank(rows, ncols): return len(g_rref(rows, ncols)[0])

def g_null(rows, ncols):
    R, piv = g_rref(rows, ncols)
    out_ = []
    for f in [c for c in range(ncols) if c not in piv]:
        v = [0] * ncols; v[f] = 1
        for r, p in zip(R, piv): v[p] = r[f]
        out_.append(v)
    return out_

def cross(a, b):
    return [gm(a[1], b[2]) ^ gm(a[2], b[1]), gm(a[2], b[0]) ^ gm(a[0], b[2]), gm(a[0], b[1]) ^ gm(a[1], b[0])]

# ---------------------------------------------------------------- Part A
def load(path):
    d = json.load(open(path))
    f = lambda s: int(str(s).strip()) % 2
    A = [[[f(x) for x in row] for row in p['u']] for p in d['products']]
    B = [[[f(x) for x in row] for row in p['v']] for p in d['products']]
    C = [[[f(x) for x in row] for row in p['w']] for p in d['products']]
    return A, B, C

def brent_ok(A, B, C):
    m = len(B[0][0]); T = {}
    for t in range(len(A)):
        for i, j, j2, l, i2, l2 in itertools.product(range(3), range(2), range(2), range(m), range(3), range(m)):
            if A[t][i][j] and B[t][j2][l] and C[t][i2][l2]:
                k = (i, j, j2, l, i2, l2); T[k] = T.get(k, 0) ^ 1
    return {k for k, v in T.items() if v} == {(i, j, j, l, i, l) for i in range(3) for j in range(2) for l in range(m)}

def part_A(name, S, rng):
    A, B, C = S
    r, m = len(A), len(B[0][0])
    lv = lambda t, y: [gm(A[t][i][0], y[0]) ^ gm(A[t][i][1], y[1]) for i in range(3)]
    rv = lambda t, y: [gm(B[t][0][l], y[1]) ^ gm(B[t][1][l], y[0]) for l in range(m)]  # B_t^T J2 y
    Gv = lambda G, x: [sum_x([gm(G[i][l], x[l]) for l in range(m)]) for i in range(3)]
    def det(y, z): return gm(y[0], z[1]) ^ gm(y[1], z[0])
    def acc(coef):  # sum_t coef[t] * C_t (coef[t] scalar)
        M = [[0] * m for _ in range(3)]
        for t in range(r):
            if coef[t]:
                for i in range(3):
                    for l in range(m):
                        if C[t][i][l]: M[i][l] ^= coef[t]
        return M
    def ecross(i, G):  # e_i x G, columnwise
        e = [0, 0, 0]; e[i] = 1
        cols = [cross(e, [G[0][l], G[1][l], G[2][l]]) for l in range(m)]
        return [[cols[l][k] for l in range(m)] for k in range(3)]
    ok1 = ok2 = ok3 = True
    for trial in range(3):
        y = [rng.randrange(1, 1 << 16), rng.randrange(1, 1 << 16)]
        z = [rng.randrange(1, 1 << 16), rng.randrange(1, 1 << 16)]
        G = [[rng.randrange(1 << 16) for _ in range(m)] for _ in range(3)]
        dz = det(y, z)
        # (A1) sum_t ((A_t y) x (G rho_t(z)))_i C_t = det(y,z) (e_i x G)
        cr = [cross(lv(t, y), Gv(G, rv(t, z))) for t in range(r)]
        for i in range(3):
            lhs = acc([cr[t][i] for t in range(r)]); rhs = ecross(i, G)
            ok1 &= all(lhs[k][l] == gm(dz, rhs[k][l]) for k in range(3) for l in range(m))
        # (A2) sum_t ((A_t y) . (G rho_t(z))) C_t = det(y,z) G
        dt = [sum_x([gm(a, b) for a, b in zip(lv(t, y), Gv(G, rv(t, z)))]) for t in range(r)]
        lhs = acc(dt)
        ok2 &= all(lhs[k][l] == gm(dz, G[k][l]) for k in range(3) for l in range(m))
        # (A3) W_G(z) has all coefficients in the raw output kernel: the z-diagonal vanishes
        cr = [cross(lv(t, y), Gv(G, rv(t, y))) for t in range(r)]
        for i in range(3):
            lhs = acc([cr[t][i] for t in range(r)])
            ok3 &= all(e == 0 for row in lhs for e in row)
    # (A4) at a generic v: H(v), normal decoding (2.2) with eta_t, and dims at v = (1, w)
    def Hspace(v):
        rows = []
        for t in range(r):
            l = lv(t, v); rho = rv(t, v)
            # unknown G (3*m entries, index 3*l + i): l x (G rho) = 0
            for k in range(3):
                row = [0] * (3 * m)
                a, b = (k + 1) % 3, (k + 2) % 3   # (l x g)_k = l_a g_b + l_b g_a (char 2)
                for col in range(m):
                    row[3 * col + b] ^= gm(l[a], rho[col])
                    row[3 * col + a] ^= gm(l[b], rho[col])
                rows.append(row)
        return [[[vec[3 * col + i] for col in range(m)] for i in range(3)] for vec in g_null(rows, 3 * m)]
    v = [1, rng.randrange(2, 1 << 16)]
    H = Hspace(v)
    ok4 = True
    for G in H:
        eta = []
        for t in range(r):
            l = lv(t, v); g = Gv(G, rv(t, v))
            k = next((i for i in range(3) if l[i]), None)
            eta.append(gm(g[k], gi(l[k])) if k is not None else 0)
        omega_t = [t for t in range(r) if sum(A[t][i][j] for i in range(3) for j in range(2)) and
                   any(cross([A[t][i][0] for i in range(3)], [A[t][i][1] for i in range(3)]))]
        for i in range(3):
            coef = [0] * r
            for t in omega_t:
                N = cross([A[t][k][0] for k in range(3)], [A[t][k][1] for k in range(3)])
                coef[t] = gm(N[i], eta[t])
            lhs = acc(coef); rhs = ecross(i, G)
            ok4 &= lhs == rhs
    Hw = Hspace([1, OMEGA])
    kH = lambda HH: g_rank([[G[i][l] for l in range(m)] for G in HH for i in range(3)], m)
    out(f"A {name}: r={r}, m={m}; (A1) {ok1}, (A2) {ok2}, (A3) {ok3}; generic n={len(H)}, k_H={kH(H)}, "
        f"(2.2) with eta_t: {ok4}; at v=(1,w): n={len(Hw)}, k_H={kH(Hw)}")
    assert ok1 and ok2 and ok3 and ok4
    # Lemma F and K35a at v = (1, w): J + a1^2 J + a2^2 J direct
    vw = [1, OMEGA]
    J = []
    for col in range(m):
        J.append([rv(t, vw)[col] for t in range(r)])     # J(e_col) up to the stelle factor
    lam = [lv(t, vw) for t in range(r)]
    # outer frame x0 = generic so that lambda_0 != 0 everywhere
    x0 = [rng.randrange(1, 1 << 16) for _ in range(3)]
    lam0 = [sum_x([gm(x0[i], lam[t][i]) for i in range(3)]) for t in range(r)]
    assert all(lam0)
    sq = lambda a: gm(a, a)
    big = []
    for col in range(m):
        big.append(J[col])
        for i in (1, 2):
            big.append([gm(sq(gm(lam[t][i], gi(lam0[t]))), J[col][t]) for t in range(r)])
    rkF = g_rank(big, r)
    out(f"A {name}: Lemma F at v=(1,w): rank of J + a1^2 J + a2^2 J = {rkF} = 3m: {rkF == 3 * m}")
    assert rkF == 3 * m

def sum_x(xs):
    s = 0
    for a in xs: s ^= a
    return s

# ------------------------------------------------- shared: models of six forms
def subspaces6():
    """All subspaces of F2^6 as frozensets (own closure enumeration)."""
    seen = {frozenset([0])}; frontier = [frozenset([0])]
    while frontier:
        new = []
        for S in frontier:
            for v in range(1, 64):
                if v in S: continue
                T = frozenset(S | {s ^ v for s in S})
                if T not in seen: seen.add(T); new.append(T)
        frontier = new
    return seen

def model_forms(Rel):
    """Six vectors in F2^d (d = 6 - dim Rel) whose relation space is exactly Rel."""
    perp = [c for c in range(64) if all(dot2(c, x) == 0 for x in Rel)]
    basis = list(f2_basis(perp).values())
    d = len(basis)
    forms = [sum(bit(b, a) << k for k, b in enumerate(basis)) for a in range(6)]
    rels = {c for c in range(64) if sum_x([forms[a] for a in range(6) if bit(c, a)]) == 0}
    assert rels == set(Rel)
    return forms, d

# --- polynomials in (v0, v1) over F2: dict-free, coefficient lists low v1-degree first
def pmul(p, q):
    out_ = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                if b: out_[i + j] ^= 1
    return out_

def generic_rank3(forms, d):
    """Rank over F2(v) of the 3 x d linear pencils (form0 v0 + form1 v1)."""
    pts = [EXP[17], EXP[1001], EXP[30001], EXP[777]]
    best = 0
    for g in pts:
        rows = [[(bit(forms[2 * i], l)) ^ gm(bit(forms[2 * i + 1], l), g) for l in range(d)] for i in range(3)]
        best = max(best, g_rank(rows, d))
    return best == 3

# ---------------------------------------------------------------- Part B
def part_B(models):
    # unknown right factor Bp in F2^{2 x d}: bit index k*d + col (row k = inner index k)
    DELTA = [0, 1, 1, 0]      # v0^2 v1 + v0 v1^2, coefficients of v0^3, v0^2 v1, v0 v1^2, v1^3
    cnt = {}; surv = 0
    for forms, d in models:
        if not generic_rank3(forms, d): continue
        prods = []
        for a in range(1, 16):
            # A in F2^{2x2}: bit 2*row + k ; rows X, Y
            Arow = [[bit(a, 0), bit(a, 1)], [bit(a, 2), bit(a, 3)]]
            lin = [Arow[0], Arow[1], [Arow[0][0] ^ Arow[1][0], Arow[0][1] ^ Arow[1][1]]]   # x, y, x+y as [c_v0, c_v1]
            def image(bp):
                # rho(v) = Bp^T J2 v: coefficient of v0 is Bp row 1, of v1 is Bp row 0
                r0 = (bp >> d) & ((1 << d) - 1); r1 = bp & ((1 << d) - 1)
                out_ = 0
                for s in range(3):
                    f0, f1 = forms[2 * s], forms[2 * s + 1]
                    quad = [dot2(f0, r0), dot2(f0, r1) ^ dot2(f1, r0), dot2(f1, r1)]   # v0^2, v0v1, v1^2
                    # monomial order v0^(2-i) v1^i ; linear form [c0, c1] = c0 v0 + c1 v1
                    cub = pmul([lin[s][0], lin[s][1]], quad)
                    for e in range(4): out_ |= cub[e] << (4 * s + e)
                return out_
            cols = [image(1 << j) for j in range(2 * d)]
            tgt = sum(DELTA[e] << (4 * s + e) for s in range(3) for e in range(4))
            for t in (0, tgt):
                part, kern = f2_solve(cols, t, 2 * d)
                if part is None: continue
                for bp in ([part] if t else []) + kern:
                    prods.append(sum(bp << (2 * d * j) for j in range(4) if bit(a, j)))
        # target <2,2,d>: sum_k E_{r k} (x) E_{k col}; A bit 2r+k, Bp bit k*d+col
        P = f2_basis(prods)
        miss = 0
        for rr in range(2):
            for col in range(d):
                t = sum(1 << (2 * d * (2 * rr + k) + k * d + col) for k in range(2))
                miss += f2_reduce(t, P) != 0
        cnt[d] = cnt.get(d, 0) + 1
        surv += miss == 0
    out(f"B (binary, B 3.1): rank-three models by d: {sorted(cnt.items())}, total {sum(cnt.values())}; survivors {surv}")
    assert surv == 0

# ---------------------------------------------------------------- Part C
# GF(4): own table, element = c0 + c1 w, encoded c0 | c1 << 1
def f4m(a, b):
    a0, a1, b0, b1 = a & 1, a >> 1, b & 1, b >> 1
    c0 = (a0 & b0) ^ (a1 & b1)                 # w^2 = w + 1
    c1 = (a0 & b1) ^ (a1 & b0) ^ (a1 & b1)
    return c0 | (c1 << 1)
W4 = 2

def f4_rank(rows, n):
    M = [list(r) for r in rows]; rk = 0
    inv = {1: 1, 2: 3, 3: 2}
    for c in range(n):
        p = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        iv = inv[M[rk][c]]; M[rk] = [f4m(iv, e) for e in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]; M[i] = [a ^ f4m(f, b) for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk

def part_C(models):
    res = {}
    for mode in (0, 1):
        X = [1, 0, 0] if mode == 0 else [W4, 1, 0]
        Y = [0, 1, 0] if mode == 0 else [0, 0, 1]
        cnt = {}; surv = 0
        for forms, d in models:
            # F4 forms j = j' + w j'' at the fixed colour; independence over F4
            F = [[bit(forms[2 * s], l) ^ (W4 if bit(forms[2 * s + 1], l) else 0) for l in range(d)] for s in range(3)]
            if f4_rank(F, d) < 3: continue
            # rho(v) at v = (1, w): Bp^T J2 v = 1 * Bp[1] + w * Bp[0]
            def vals(bp):
                r0 = bp & ((1 << d) - 1); r1 = (bp >> d) & ((1 << d) - 1)
                rho = [bit(r1, l) ^ (W4 if bit(r0, l) else 0) for l in range(d)]
                return [sum_x([f4m(F[s][l], rho[l]) for l in range(d)]) for s in range(3)]
            unit = [vals(1 << j) for j in range(2 * d)]
            prods = []
            for a in range(1, 64):
                Am = [[bit(a, 2 * i), bit(a, 2 * i + 1)] for i in range(3)]
                Av = [Am[i][0] ^ (W4 if Am[i][1] else 0) for i in range(3)]       # A v, v = (1, w)
                xv = sum_x([f4m(X[i], Av[i]) for i in range(3)])
                yv = sum_x([f4m(Y[i], Av[i]) for i in range(3)])
                lx = [xv, yv, xv ^ yv]
                cols = []
                for j in range(2 * d):
                    u = unit[j]; c = [f4m(lx[s], u[s]) for s in range(3)]
                    e1, e2 = c[0] ^ c[1], c[0] ^ c[2]
                    cols.append(e1 | (e2 << 2))
                _, kern = f2_solve(cols, 0, 2 * d)
                for bp in kern:
                    prods.append(sum(bp << (2 * d * (2 * i + k)) for i in range(3) for k in range(2) if Am[i][k]))
            P = f2_basis(prods)
            miss = 0
            for i in range(3):
                for col in range(d):
                    t = sum(1 << (2 * d * (2 * i + k) + k * d + col) for k in range(2))
                    miss += f2_reduce(t, P) != 0
            cnt[d] = cnt.get(d, 0) + 1
            surv += miss == 0
        res[mode] = (sorted(cnt.items()), surv)
        out(f"C (GF(4), B 3.2) mode {mode}: F4-rank-three models by d: {sorted(cnt.items())}, total {sum(cnt.values())}; survivors {surv}")
        assert surv == 0

# ---------------------------------------------------------------- Part D
def mat_from_bits(x, nr, nc): return [[bit(x, nc * i + j) for j in range(nc)] for i in range(nr)]
CR = [[[0, 0, 0], [0, 0, 1], [0, 1, 0]], [[0, 0, 1], [0, 0, 0], [1, 0, 0]], [[0, 1, 0], [1, 0, 0], [0, 0, 0]]]  # [e_i]_x, char 2
def mm(P, Q): return [[sum(P[i][k] & Q[k][j] for k in range(len(Q))) & 1 for j in range(len(Q[0]))] for i in range(len(P))]
def madd(P, Q): return [[a ^ b for a, b in zip(r, s)] for r, s in zip(P, Q)]
def alternating(M): return all(M[i][i] == 0 for i in range(3)) and all(M[i][j] == M[j][i] for i in range(3) for j in range(3))

def part_D(rng):
    # D1: e1 x M0 + e2 x M1 alternating  =>  third rows (a,0,*), (0,a,*)
    bad = 0; hits = 0
    for x0 in range(1 << 9):
        M0 = mat_from_bits(x0, 3, 3)
        for x1 in range(1 << 9):
            M1 = mat_from_bits(x1, 3, 3)
            if alternating(madd(mm(CR[0], M0), mm(CR[1], M1))):
                hits += 1
                r0, r1 = M0[2], M1[2]
                if not (r0[1] == 0 and r1[0] == 0 and r0[0] == r1[1]): bad += 1
    out(f"D1 (B 4.1): pairs of 3x3 blocks with e1xM0+e2xM1 alternating: {hits}; violating (a,0),(0,a): {bad}")
    assert bad == 0
    # D2: e3 x M alternating  <=>  M = a I + e3 y^T
    form = set()
    for a in range(2):
        for y in range(8):
            M = [[a if i == j else 0 for j in range(3)] for i in range(3)]
            M[2] = [M[2][j] ^ bit(y, j) for j in range(3)]
            form.add(tuple(map(tuple, M)))
    alt = {tuple(map(tuple, mat_from_bits(x, 3, 3))) for x in range(1 << 9) if alternating(mm(CR[2], mat_from_bits(x, 3, 3)))}
    out(f"D2 (B 4.1, (4.3)): e3 x M alternating for {len(alt)} blocks; equal to {{aI + e3 y^T}}: {alt == form}")
    assert alt == form
    # D3: exhaustive rank(a,b,c,d,e) <= L over F2^4 labels, (a,b,c) != 0 and rank condition
    worst = -99; n = 0
    for a, b, c, d, e in itertools.product(range(16), repeat=5):
        if not (a or b or c): continue
        if not (a or d) or not (b or e) or not ((a ^ b) or (d ^ e)): continue    # rank-three condition
        L = (c ^ a != 0) + (c ^ b != 0) + (c ^ a ^ b != 0) + (f2_rank([a, d]) == 2) + (f2_rank([b, e]) == 2) + (f2_rank([a ^ b, d ^ e]) == 2)
        worst = max(worst, f2_rank([a, b, c, d, e]) - L); n += 1
    out(f"D3 (B 4.4): {n} label tuples under the rank-three condition, max(rank - L) = {worst}")
    assert worst <= 0
    # D4: direct spans in A (x) X for the normal form of B 4.3
    def labels_ok(sample):
        a, b, c, d, e, f, S = sample
        # X = F2^14: block nu coords 3nu..3nu+2, rest 12, 13
        Cnu = [[1 << (3 * nu + i) for i in range(3)] for nu in range(4)]   # row i of C_nu = coordinate 3nu+i
        ystar = sum(((bit(a, nu) << 0) | (bit(b, nu) << 1) | (bit(c, nu) << 2)) << (3 * nu) for nu in range(4))
        r1 = sum(((bit(d, nu) << 0) | (bit(e, nu) << 1) | (bit(f, nu) << 2)) << (3 * nu) for nu in range(4))
        G0 = [0, 0, ystar]
        G1 = [S[0] | (1 << 12), S[1] | (1 << 13), r1]
        maps = [Cnu[nu] for nu in range(4)] + [G0, G1]
        tot = []; dims = {}
        for p in range(1, 8):
            pv = [bit(p, i) for i in range(3)]
            # two functionals with kernel <p>
            fun = [q for q in range(1, 8) if dot2(q, p) == 0][:3]
            fun = list(f2_basis(fun).values())[:2]
            eqs = []
            for Mrows in maps:
                for q in fun:
                    eqs.append(sum_x([Mrows[i] for i in range(3) if bit(q, i)]))
            # W_p^* = {y in F2^14 : eq . y = 0 for all eq}
            cols = [sum(bit(eq, j) << k for k, eq in enumerate(eqs)) for j in range(14)]
            _, kern = f2_solve(cols, 0, 14)
            dims[p] = len(kern)
            for y in kern:
                tot.append(sum((y << (14 * i)) for i in range(3) if pv[i]))
        return dims, f2_rank(tot)
    checked = 0; maxB = 0
    for trial in range(1500):
        a, b, c, d, e, f = [rng.randrange(16) for _ in range(6)]
        if trial % 3 == 0: f = rng.choice([0, a, b])        # structured cases
        if not (a or b or c): continue
        if not (a or d) or not (b or e) or not ((a ^ b) or (d ^ e)): continue
        S = [rng.randrange(1 << 12), rng.randrange(1 << 12)]
        dims, dB = labels_ok((a, b, c, d, e, f, S))
        yv = lambda p: (a if bit(p, 0) else 0) ^ (b if bit(p, 1) else 0) ^ (c if bit(p, 2) else 0)
        rv_ = lambda p: (d if bit(p, 0) else 0) ^ (e if bit(p, 1) else 0) ^ (f if bit(p, 2) else 0)
        for p in range(1, 8):
            if p == 4: want = 4
            elif bit(p, 2): want = 4 - (yv(p) != 0)
            else: want = 5 - f2_rank([yv(p), rv_(p)])
            assert dims[p] == want, (p, dims[p], want)
        L = (c ^ a != 0) + (c ^ b != 0) + (c ^ a ^ b != 0) + (f2_rank([a, d]) == 2) + (f2_rank([b, e]) == 2) + (f2_rank([a ^ b, d ^ e]) == 2)
        assert dB == 24 + f2_rank([a, b, c, d, e]) - L, (dB, a, b, c, d, e, f)
        maxB = max(maxB, dB); checked += 1
    out(f"D4 (B 4.4): {checked} normal forms; dim W_p^* table and dim B^* = 24 + rank - L by direct spans in A(x)X: ok; max dim B^* = {maxB}")
    assert maxB <= 24

# ---------------------------------------------------------------- Part E
def part_E(subs):
    table = {}; pairs = 0
    fano = list(range(1, 8))
    for Rel in subs:
        if len(Rel) == 1: continue                 # d' = 6 > 5
        forms, dd = model_forms(Rel)
        Lr, Mr = forms[:3], forms[3:]
        if not any(Lr) or not any(Mr) or Lr == Mr: continue
        pairs += 1
        val = lambda rows, p: sum_x([rows[i] for i in range(3) if bit(p, i)])
        span = []; rp = []
        for p in fano:
            eqs = [val(Lr, p), val(Mr, p)]
            rp.append(f2_rank(eqs))
            cols = [sum(bit(eq, j) << k for k, eq in enumerate(eqs)) for j in range(5)]
            _, kern = f2_solve(cols, 0, 5)
            pp = [bit(p, i) & bit(p, j) for i in range(3) for j in range(3)]
            for l in kern:
                span.append(sum(l << (5 * k) for k in range(9) if pp[k]))
        B0 = f2_rank(span)
        assert B0 == 30 - sum(rp) + dd
        if B0 >= 24:
            ranks = tuple(sorted([f2_rank(Lr), f2_rank(Mr), f2_rank([x ^ y for x, y in zip(Lr, Mr)])]))
            key = (dd, B0, ranks, tuple(sorted(rp)))
            table[key] = table.get(key, 0) + 1
    out(f"E (R 2.2): independent pairs {pairs}; B_0 >= 24 table:")
    for k, v in sorted(table.items()):
        out(f"   d'={k[0]} B0={k[1]} ranks={k[2]} r_p={k[3]}: {v}")

# ---------------------------------------------------------------- Part F
def part_F():
    # GL3(F2) orbits on PG(2,4)
    pts = set()
    for v in itertools.product(range(4), repeat=3):
        if not any(v): continue
        lead = next(x for x in v if x)
        inv = {1: 1, 2: 3, 3: 2}[lead]
        pts.add(tuple(f4m(inv, x) for x in v))
    gl = [g for g in itertools.product(range(8), repeat=3) if f2_rank(list(g)) == 3]
    def act(g, v):
        w = [0, 0, 0]
        for i in range(3):
            for j in range(3):
                if bit(g[i], j): w[i] ^= v[j]
        lead = next(x for x in w if x); inv = {1: 1, 2: 3, 3: 2}[lead]
        return tuple(f4m(inv, x) for x in w)
    orbits = []; rest = set(pts)
    while rest:
        p = rest.pop(); orb = {act(g, p) for g in gl}; rest -= orb; orbits.append(len(orb))
    out(f"F GL3(F2) on PG(2,4): {len(pts)} points, orbit sizes {sorted(orbits)}")
    # Fano quadrics p (x) p: rank 6, unique relation all seven
    vs = [sum((bit(p, i) & bit(p, j)) << (3 * i + j) for i in range(3) for j in range(3)) for p in range(1, 8)]
    rels = [c for c in range(1, 128) if sum_x([vs[k] for k in range(7) if bit(c, k)]) == 0]
    out(f"F Fano quadrics: rank {f2_rank(vs)}, relations {rels}")
    # det(z, M z) : Mat2 -> P2 kernel = scalars; forms with two distinct binary roots
    ker = [M for M in range(16) if (bit(M, 2), bit(M, 0) ^ bit(M, 3), bit(M, 1)) == (0, 0, 0)]
    roots = lambda q: [z for z in ((1, 0), (0, 1), (1, 1)) if (q[0] & z[0] & z[0]) ^ (q[1] & z[0] & z[1]) ^ (q[2] & z[1] & z[1]) == 0]
    two = [q for q in itertools.product(range(2), repeat=3) if any(q) and len(roots(q)) == 2]
    out(f"F det(z,Mz): kernel {ker} (0 and identity); binary quadrics with two binary roots {two}")

# ---------------------------------------------------------------- main
def main():
    rng = random.Random(20261223)
    part_F()
    part_D(rng)
    subs = subspaces6()
    out(f"subspaces of F2^6: {len(subs)}")
    assert len(subs) == 2825
    part_E(subs)
    models = [model_forms(Rel) for Rel in subs]
    part_B(models)
    part_C(models)
    data = ROOT / "erkundung" / "steigung-fuenf" / "pappus"
    sets = {}
    for f in ["3x2x16-r79-gf2.json", "3x2x17-r84-gf2.json"]:
        sets[f] = load(data / f)
    for f in ["3x2x5-r25-hk71.json", "3x2x6-r30-hk71.json"]:
        S = load(ROOT / "verfahren" / f)
        if brent_ok(*S): sets[f + " mod 2"] = S
    for name, S in sets.items():
        assert brent_ok(*S), name
        part_A(name, S, rng)
    out("all checks passed")

if __name__ == "__main__":
    main()
