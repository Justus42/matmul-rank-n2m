"""Independent re-checks for the cross-reading of
chatgpt-zweiter-rahmen-frobenius.md (F) and chatgpt-14-7-ziel-b.md (Z).

Own field arithmetic and linear algebra, standard library only.
Parts:
  A  second frame on the known binary decompositions: Q, P', W', I', j_Omega,
     b_Omega, the Frobenius step (1) and the bound (4); binary w as control
  A2 artificial non-minimal binary decompositions with j_Omega > 0
  B  all-colour transporter space H0 over F2: rank of the row forms = 3c
  C  Fano evaluations, Fano cubic kernel, C = 0 <=> sum D_i ^ R_i = 0
  D  tuple list and block rows of profile 14.7, pi' >= 2 across bases
  E  the <2,2,3> projection test of the local E11 mechanism
"""
import json, random, sys, itertools
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

# ---------------------------------------------------------------- GF(2^16)
POLY, BITS = 0x1100B, 16          # x^16 + x^12 + x^3 + x + 1
Q1 = (1 << BITS) - 1
EXP = [0] * (2 * Q1); LOG = [0] * (1 << BITS)
x = 1
for i in range(Q1):
    EXP[i] = x; LOG[x] = i
    x <<= 1
    if x >> BITS: x ^= POLY
assert len(set(EXP[:Q1])) == Q1, "generator does not have full order"
for i in range(Q1, 2 * Q1): EXP[i] = EXP[i - Q1]

def mul(a, b):
    return 0 if a == 0 or b == 0 else EXP[LOG[a] + LOG[b]]
def inv(a):
    assert a
    return EXP[(Q1 - LOG[a]) % Q1]
def sq(a): return mul(a, a)

# ------------------------------------------------------ linear algebra over F
def rref(rows, ncols):
    """rows: list of lists over GF(2^16). Returns (basis rows, pivots)."""
    M = [list(r) for r in rows]
    piv = []; rk = 0
    for c in range(ncols):
        p = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        iv = inv(M[rk][c]); M[rk] = [mul(iv, e) for e in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]; Ri = M[i]; Rk = M[rk]
                M[i] = [a ^ mul(f, b) for a, b in zip(Ri, Rk)]
        piv.append(c); rk += 1
        if rk == len(M): break
    return M[:rk], piv

def rank(rows, ncols): return len(rref(rows, ncols)[0])

def nullspace(rows, ncols):
    """Basis of {x : rows . x = 0}."""
    R, piv = rref(rows, ncols)
    free = [c for c in range(ncols) if c not in piv]
    out = []
    for f in free:
        v = [0] * ncols; v[f] = 1
        for r, p in zip(R, piv): v[p] = r[f]   # char 2: -r[f] = r[f]
        out.append(v)
    return out

def left_kernel(vectors, length):
    """Basis of {c : sum c_i vectors_i = 0}."""
    k = len(vectors)
    cols = [[vectors[i][j] for i in range(k)] for j in range(length)]
    return nullspace(cols, k)

def comb(coeffs, vectors, length):
    out = [0] * length
    for c, v in zip(coeffs, vectors):
        if c:
            out = [a ^ mul(c, b) for a, b in zip(out, v)]
    return out

def had(e, v): return [mul(a, b) for a, b in zip(e, v)]

def colon(V, Wsp, e, r):
    """Basis of {x in span V : e*x in span W}."""
    if not V: return []
    stack = [had(e, v) for v in V] + list(Wsp)
    ker = left_kernel(stack, r)
    out = [comb(c[:len(V)], V, r) for c in ker]
    return rref(out, r)[0] if out else []

def in_span(vec, basis, r):
    return rank(basis + [vec], r) == rank(basis, r)

def cap_dim(A, B, r):
    return rank(A, r) + rank(B, r) - rank(A + B, r)

# ------------------------------------------------------------ data loading
def to_f2(s):
    s = str(s).strip()
    return int(s) % 2

def load(path):
    d = json.load(open(path))
    A = [[[to_f2(x) for x in row] for row in p['u']] for p in d['products']]
    B = [[[to_f2(x) for x in row] for row in p['v']] for p in d['products']]
    C = [[[to_f2(x) for x in row] for row in p['w']] for p in d['products']]
    return A, B, C

def check_brent(A, B, C):
    r, m = len(A), len(B[0][0])
    T = {}
    for t in range(r):
        for i, j, j2, l, i2, l2 in itertools.product(range(3), range(2), range(2), range(m), range(3), range(m)):
            if A[t][i][j] and B[t][j2][l] and C[t][i2][l2]:
                key = (i, j, j2, l, i2, l2); T[key] = T.get(key, 0) ^ 1
    want = {(i, j, j, l, i, l) for i in range(3) for j in range(2) for l in range(m)}
    got = {k for k, v in T.items() if v}
    return got == want

def direct_sum(S1, S2):
    A1, B1, C1 = S1; A2, B2, C2 = S2
    m1, m2 = len(B1[0][0]), len(B2[0][0])
    padB = lambda M, a, b: [[[0] * a + row + [0] * b for row in X] for X in M]
    return (A1 + A2, padB(B1, 0, m2) + padB(B2, m1, 0), padB(C1, 0, m2) + padB(C2, m1, 0))

def rank_f2(A2):
    """rank over F2 of a 0/1 matrix by rows."""
    piv = {}
    for row in A2:
        v = int(''.join(map(str, row)), 2) if row else 0
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    return len(piv)

def left_rank(A):  # 3x2 binary
    return rank_f2(A)

# ------------------------------------------------------------- Part A
def cross(u, v):
    return [mul(u[1], v[2]) ^ mul(u[2], v[1]), mul(u[2], v[0]) ^ mul(u[0], v[2]), mul(u[0], v[1]) ^ mul(u[1], v[0])]

def part_A(name, S, rng, trials=2, out=print):
    A, B, C = S; r, m = len(A), len(B[0][0])
    assert check_brent(A, B, C), name
    omega = [left_rank(A[t]) == 2 for t in range(r)]
    Om = [t for t in range(r) if omega[t]]; Y = [t for t in range(r) if not omega[t]]
    bO = len(Om) - rank_f2([B[t][0] + B[t][1] for t in Om])
    for trial in range(trials):
        while True:
            v = [rng.randrange(1, 1 << BITS) for _ in range(3)]
            phi0 = [rng.randrange(1, 1 << BITS) for _ in range(2)]
            phi1 = [rng.randrange(1, 1 << BITS) for _ in range(2)]
            if mul(phi0[0], phi1[1]) == mul(phi0[1], phi1[0]): continue
            v2 = [sq(a) for a in v]; v4 = [sq(a) for a in v2]
            if rank([v, v2, v4], 3) < 3: continue
            d = []
            for phi in (phi0, phi1):
                d.append([0] * r)
                for t in range(r):
                    s = 0
                    for i in range(3):
                        for j in range(2):
                            if A[t][i][j]: s ^= mul(v[i], phi[j])
                    d[-1][t] = s
            if all(d[0]): break
        d0, d1 = d
        eps = [mul(a, inv(b)) for a, b in zip(d1, d0)]
        # finite and distinct values on the three binary inner directions
        kap = [(1, 0), (0, 1), (1, 1)]
        lams = []
        for k in kap:
            den = (phi0[0] if k[0] else 0) ^ (phi0[1] if k[1] else 0)
            num = (phi1[0] if k[0] else 0) ^ (phi1[1] if k[1] else 0)
            assert den
            lams.append(mul(num, inv(den)))
        assert len(set(lams)) == 3
        for t in Y:  # epsilon on Y is one of the three values
            assert eps[t] in lams
        w = cross(v, v2)
        # w annihilates v and v^[2], not v^[4]
        dp = lambda p, q: (mul(p[0], q[0]) ^ mul(p[1], q[1]) ^ mul(p[2], q[2]))
        assert dp(w, v) == 0 and dp(w, v2) == 0 and dp(w, v4) != 0
        # coordinates of w are F2-independent: w.c != 0 for all binary c != 0
        assert all(dp(w, [c >> 2 & 1, c >> 1 & 1, c & 1]) for c in range(1, 8))
        # Theta(N)_t = <C_t, N>
        def theta(N):
            return [_acc(C[t], N) for t in range(r)]
        perp = nullspace([v], 3)            # basis of v^perp (2 vectors)
        Pp = []
        for nvec in perp:
            for l in range(m):
                N = [[nvec[i] if ll == l else 0 for ll in range(m)] for i in range(3)]
                Pp.append(theta(N))
        Pp = rref(Pp, r)[0]; assert len(Pp) == 2 * m
        Qs = []
        for l in range(m):
            N = [[w[i] if ll == l else 0 for ll in range(m)] for i in range(3)]
            Qs.append(theta(N))
        Qs = rref(Qs, r)[0]; assert len(Qs) == m
        assert all(in_span(q, Pp, r) for q in Qs)          # Q in P'
        e2 = [sq(a) for a in eps]; e4 = [sq(a) for a in e2]
        # (1): Q cap e^-4 Q = 0 and P' cap e^-2 P' cap e^-4 P' = 0
        assert colon(Qs, Qs, e4, r) == []
        X2 = colon(Pp, Pp, e2, r)
        assert colon(X2, Pp, e4, r) == []
        Hp = colon(Pp, Pp, eps, r); Wp = colon(Hp, Hp, eps, r); Ip = colon(Wp, Wp, eps, r)
        s1, i1 = len(Wp), len(Ip)
        # W' and e^2 W' inside Q, direct
        assert all(in_span(x_, Qs, r) for x_ in Wp)
        assert all(in_span(had(e2, x_), Qs, r) for x_ in Wp)
        assert rank(Wp + [had(e2, x_) for x_ in Wp], r) == 2 * s1
        assert 2 * s1 <= m and 4 * i1 <= m
        # j_Omega = dim(Q cap F^Omega)
        jO = m - rank([[ _acc_row(C[t], w, l) for l in range(m)] for t in Y], m)
        assert i1 <= jO <= max(0, bO - 3)
        # control: binary w (F2-dependent coordinates)
        jbin = []
        for c in range(1, 8):
            wb = [c >> 2 & 1, c >> 1 & 1, c & 1]
            jbin.append(m - rank_f2([[sum(wb[i] * C[t][i][l] for i in range(3)) % 2 for l in range(m)] for t in Y]))
        out(f"A {name} trial {trial}: r={r} m={m} |Omega|={len(Om)} |Y|={len(Y)} "
            f"s'={s1} i'={i1} j_Omega={jO} b_Omega={bO} 2s'<=m ok; j_Omega(binary w)={jbin}")

def _acc(Ct, N):
    s = 0
    for i in range(3):
        for l in range(len(Ct[0])):
            if Ct[i][l] and N[i][l]: s ^= N[i][l]
    return s

def _acc_row(Ct, w, l):
    s = 0
    for i in range(3):
        if Ct[i][l]: s ^= w[i]
    return s

# ------------------------------------------------------------ Part A2
def naive(m):
    A, B, C = [], [], []
    for i in range(3):
        for j in range(2):
            for l in range(m):
                A.append([[1 if (a, b) == (i, j) else 0 for b in range(2)] for a in range(3)])
                B.append([[1 if (a, b) == (j, l) else 0 for b in range(m)] for a in range(2)])
                C.append([[1 if (a, b) == (i, l) else 0 for b in range(m)] for a in range(3)])
    return A, B, C

def all_rank2():
    out = []
    for bits in range(1, 64):
        M = [[bits >> (2 * i + j) & 1 for j in range(2)] for i in range(3)]
        if left_rank(M) == 2: out.append(M)
    return out

def madd(X, Y_): return [[a ^ b for a, b in zip(r1, r2)] for r1, r2 in zip(X, Y_)]

def part_A2(rng, out=print):
    """Replace the products of chosen output columns by pairs of rank-two
    left factors (E_ij = (E_ij + M) + M), giving binary decompositions with
    j_Omega > 0. Check j_Omega <= b_Omega - 3, the full left span on every
    support, and dim of the image span >= j + 3."""
    R2 = all_rank2()
    for m, cols in [(3, [0]), (3, [0, 1]), (4, [1, 3]), (4, [0, 1, 2, 3])]:
        A0, B0, C0 = naive(m)
        A, B, C = [], [], []
        for a, b, c in zip(A0, B0, C0):
            l = next(ll for ll in range(m) if any(c[i][ll] for i in range(3)))
            if l in cols:
                while True:
                    M = rng.choice(R2)
                    if left_rank(madd(a, M)) == 2: break
                A += [madd(a, M), M]; B += [b, b]; C += [c, c]
            else:
                A.append(a); B.append(b); C.append(c)
        assert check_brent(A, B, C)
        r = len(A)
        Om = [t for t in range(r) if left_rank(A[t]) == 2]; Y = [t for t in range(r) if t not in Om]
        bO = len(Om) - rank_f2([B[t][0] + B[t][1] for t in Om])
        v = [rng.randrange(1, 1 << BITS) for _ in range(3)]
        w = cross(v, [sq(a) for a in v])
        Xs = nullspace([[_acc_row(C[t], w, l) for l in range(m)] for t in Y], m)
        jO = len(Xs)
        # image span of (theta, D) -> (theta_t <A_t, D>)_{t in Omega}
        VW = nullspace([[w[0], 0, w[1], 0, w[2], 0], [0, w[0], 0, w[1], 0, w[2]]], 6)  # D (3x2 flattened row-major) with D^T w = 0
        assert len(VW) == 4
        img = []
        full_span_ok = True
        for x_ in Xs:
            th = [0] * r
            for t in Om:
                s = 0
                for i in range(3):
                    for l in range(m):
                        if C[t][i][l]: s ^= mul(w[i], x_[l])
                th[t] = s
            supp = [t for t in Om if th[t]]
            if rank_f2([[A[t][i][j] for i in range(3) for j in range(2)] for t in supp]) != 6: full_span_ok = False
            for D in VW:
                img.append([mul(th[t], _pair(A[t], D)) for t in Om])
        dimimg = rank(img, len(Om)) if img else 0
        # check the image lies in ker B_Omega
        for z in img:
            for jj in range(2):
                for l in range(m):
                    s = 0
                    for zz, t in zip(z, Om):
                        if B[t][jj][l]: s ^= zz
                    assert s == 0
        assert full_span_ok and (jO == 0 or dimimg >= jO + 3) and jO <= max(0, bO - 3)
        out(f"A2 m={m} replaced columns {cols}: r={r} |Omega|={len(Om)} j_Omega={jO} b_Omega={bO} "
            f"image span={dimimg} (>= j+3), full left span on supports: {full_span_ok}")

def _pair(At, D):
    s = 0
    for i in range(3):
        for j in range(2):
            if At[i][j]: s ^= D[2 * i + j]
    return s

# ------------------------------------------------------------- Part B
def gauss_f2_nullspace(rows, n):
    """rows: list of int bitmasks over n variables; returns basis of solutions as ints."""
    piv = {}
    order = []
    R = []
    for row in rows:
        v = row
        for p, prow in piv.items():
            if v >> p & 1: v ^= prow
        if v:
            h = v.bit_length() - 1
            for p in list(piv):
                if piv[p] >> h & 1: piv[p] ^= v
            piv[h] = v
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        x_ = 1 << f
        for p, prow in piv.items():
            if prow >> f & 1: x_ |= 1 << p
        basis.append(x_)
    return basis

def part_B(name, S, rng, out=print):
    """H0 = {G : X -> A with (A_t phi) x (G B_t^T J phi) = 0 for all phi}, over F2."""
    A, B, C = S; r, m = len(A), len(B[0][0]); nv = 3 * m
    var = lambda a, l: a * m + l
    rows = []
    for t in range(r):
        A0 = [A[t][i][0] for i in range(3)]; A1 = [A[t][i][1] for i in range(3)]
        b0, b1 = B[t][0], B[t][1]
        # g(phi) = G b1 phi0 + G b0 phi1;  coefficients of phi0^2, phi1^2, phi0 phi1
        for (U1, bb1), extra in [((A0, b1), None), ((A1, b0), None), ((A0, b0), (A1, b1))]:
            for k in range(3):
                i, j = (k + 1) % 3, (k + 2) % 3
                # (U x Gb)_k = U_i (Gb)_j + U_j (Gb)_i
                row = 0
                for (U, bb) in ([(U1, bb1)] + ([extra] if extra else [])):
                    for l in range(m):
                        if bb[l]:
                            if U[i]: row ^= 1 << var(j, l)
                            if U[j]: row ^= 1 << var(i, l)
                rows.append(row)
    H0 = gauss_f2_nullspace(rows, nv)
    c = len(H0)
    rowforms = []
    for g in H0:
        for a in range(3):
            rowforms.append([(g >> var(a, l)) & 1 for l in range(m)])
    rk = rank_f2(rowforms) if rowforms else 0
    # normal span: N_t (x) eta_t(G) on Omega, eta read off from G B_t^T J = eta A_t
    ns = []; ae = []; bo = []
    for t in range(r):
        if left_rank(A[t]) != 2: continue
        a0 = [A[t][i][0] for i in range(3)]; a1 = [A[t][i][1] for i in range(3)]
        N = [(a0[1] & a1[2]) ^ (a0[2] & a1[1]), (a0[2] & a1[0]) ^ (a0[0] & a1[2]), (a0[0] & a1[1]) ^ (a0[1] & a1[0])]
        eta = []
        for g in H0:
            Gm = [[(g >> var(a, l)) & 1 for l in range(m)] for a in range(3)]
            # columns: G B^T J = [G b1, G b0]
            col0 = [sum(Gm[a][l] & B[t][1][l] for l in range(m)) % 2 for a in range(3)]
            col1 = [sum(Gm[a][l] & B[t][0][l] for l in range(m)) % 2 for a in range(3)]
            # eta with [col0 col1] = eta * [a0 a1]
            e = None
            for cand in (0, 1):
                if all(col0[a] == cand * a0[a] and col1[a] == cand * a1[a] for a in range(3)): e = cand
            assert e is not None
            eta.append(e)
        ns.append([N[i] & eta[k] for i in range(3) for k in range(c)])
        ae.append([A[t][i][j] & eta[k] for i in range(3) for j in range(2) for k in range(c)])
        bo.append(B[t][0] + B[t][1])
    nrk = rank_f2(ns) if ns and c else 0
    aerk = rank_f2(ae) if ae and c else 0
    brk = rank_f2(bo) if bo else 0
    assert aerk <= brk     # B -> (G -> G B^T J) maps B_t to A_t (x) eta_t
    # first-colour space H_phi for a random generic colour over GF(2^16)
    phi = [rng.randrange(1, 1 << BITS) for _ in range(2)]
    frows = []
    for t in range(r):
        u = [mul(A[t][i][0], phi[0]) ^ mul(A[t][i][1], phi[1]) for i in range(3)]
        rho = [mul(B[t][1][l], phi[0]) ^ mul(B[t][0][l], phi[1]) for l in range(m)]
        for k in range(3):
            i, j = (k + 1) % 3, (k + 2) % 3
            row = [0] * nv
            for l in range(m):
                if rho[l]:
                    row[var(j, l)] ^= mul(u[i], rho[l]); row[var(i, l)] ^= mul(u[j], rho[l])
            frows.append(row)
    n = nv - rank(frows, nv)
    ok = (rk == 3 * c and nrk == 3 * c and 3 * c <= m)
    out(f"B {name}: m={m} n(first colour)={n} c=dim H0={c} rank row forms={rk} (3c={3*c}) "
        f"rank N_t(x)eta_t={nrk} 3c<=m: {3*c <= m}; on Omega: rank A_t(x)eta_t={aerk}, rank B_t={brk}")
    assert ok
    return n, c

# ------------------------------------------------------------- Part C
def part_C(out=print):
    # monomials of degree d in X0,X1,X2 and evaluation at the 7 binary points
    def mons(d): return [e for e in itertools.product(range(d + 1), repeat=3) if sum(e) == d]
    pts = [p for p in itertools.product((0, 1), repeat=3) if any(p)]
    def ev(e, p): return int(all(p[i] or e[i] == 0 for i in range(3)))
    for d, want in [(1, 3), (2, 6), (3, 7)]:
        M = [[ev(e, p) for e in mons(d)] for p in pts]
        rk = rank_f2(M)
        assert rk == want
        out(f"C Fano evaluation degree {d}: rank {rk}")
    # cubic kernel = span of X_i^2 X_j + X_i X_j^2
    ms = mons(3)
    M = [[ev(e, p) for e in ms] for p in pts]
    ker = gauss_f2_nullspace([int(''.join(map(str, row[::-1])), 2) for row in M], len(ms))
    assert len(ker) == 3
    gens = []
    for i, j in itertools.combinations(range(3), 2):
        e1 = [0] * 3; e1[i] += 2; e1[j] += 1
        e2 = [0] * 3; e2[i] += 1; e2[j] += 2
        gens.append((1 << ms.index(tuple(e1))) | (1 << ms.index(tuple(e2))))
    kerspace = set()
    for co in itertools.product((0, 1), repeat=3):
        x_ = 0
        for c_, g in zip(co, ker):
            if c_: x_ ^= g
        kerspace.add(x_)
    assert all(g in kerspace for g in gens)
    out("C Fano cubic kernel: dimension 3, spanned by X_i^2 X_j + X_i X_j^2")
    # Coefficient identity: C = sum_i D_i Q(R_i) + D_i^(2) R_i is zero iff sum_i D_i ^ R_i = 0
    # over GF(4) (elements 0..3), with H = F^2 (vector valued R), rho = 1, 2.
    def m4(a, b):
        a0, a1 = a & 1, a >> 1; b0, b1 = b & 1, b >> 1
        return (a0 & b0 ^ a1 & b1) | ((a0 & b1 ^ a1 & b0 ^ a1 & b1) << 1)
    def cubic(D, R):   # D: 3 scalars; R: 3 x h ; returns dict monomial -> vector
        h = len(R[0]); outc = {}
        for j in range(3):
            for k in range(3):
                for c in range(h):
                    z = m4(D[j], R[k][c])
                    if not z: continue
                    for e in ([(1 if q == j else 0) + (2 if q == k else 0) for q in range(3)],
                              [(2 if q == j else 0) + (1 if q == k else 0) for q in range(3)]):
                        key = (tuple(e), c); outc[key] = outc.get(key, 0) ^ z
        return {k_: v_ for k_, v_ in outc.items() if v_}
    def wedge(D, R):
        h = len(R[0]); o = {}
        for j, k in itertools.combinations(range(3), 2):
            for c in range(h):
                z = m4(D[j], R[k][c]) ^ m4(D[k], R[j][c])
                if z: o[(j, k, c)] = o.get((j, k, c), 0) ^ z
        return {k_: v_ for k_, v_ in o.items() if v_}
    def add(d1, d2):
        o = dict(d1)
        for k_, v_ in d2.items():
            o[k_] = o.get(k_, 0) ^ v_
        return {k_: v_ for k_, v_ in o.items() if v_}
    rnd = random.Random(7)
    tests = 0
    for _ in range(4000):
        rho = rnd.choice((1, 2)); h = rnd.choice((1, 2))
        Ds = [[rnd.randrange(4) for _ in range(3)] for _ in range(rho)]
        Rs = [[[rnd.randrange(4) for _ in range(h)] for _ in range(3)] for _ in range(rho)]
        # half of the tests: force a solution of the wedge equation
        if rho == 2 and rnd.random() < 0.5:
            # R1 = D1 h + D2 k, R2 = D1 k + D2 l
            hv, kv, lv = ([rnd.randrange(4) for _ in range(h)] for _ in range(3))
            Rs = [[[m4(Ds[0][q], hv[c]) ^ m4(Ds[1][q], kv[c]) for c in range(h)] for q in range(3)],
                  [[m4(Ds[0][q], kv[c]) ^ m4(Ds[1][q], lv[c]) for c in range(h)] for q in range(3)]]
        Csum, Wsum = {}, {}
        for D, R in zip(Ds, Rs):
            Csum = add(Csum, cubic(D, R)); Wsum = add(Wsum, wedge(D, R))
        assert (not Csum) == (not Wsum)
        tests += 1
    out(f"C C=0 <=> sum D_i ^ R_i = 0: {tests} random GF(4) tests (rho in 1,2; dim H in 1,2)")
    # dimension of the solution space of D1^R1 + D2^R2 = 0 for independent D over GF(4), h=1:
    # expected 3 (parameters h, k, l)
    D1, D2 = (1, 2, 0), (0, 1, 3)
    cnt = 0
    for R1 in itertools.product(range(4), repeat=3):
        for R2 in itertools.product(range(4), repeat=3):
            if not add(wedge(D1, [[x_] for x_ in R1]), wedge(D2, [[x_] for x_ in R2])): cnt += 1
    assert cnt == 4 ** 3
    out(f"C solutions of D1^R1 + D2^R2 = 0 for D1=(1,w,0), D2=(0,1,w^2) over GF(4): {cnt} = 4^3")

# ------------------------------------------------------------- Part D
def part_D(out=print):
    n, m, r = 5, 14, 69
    dimV = r - 3 * m; rhoJ = 3 * m - dimV; dimC = 3 * m + 0 + 1
    assert (dimV, rhoJ, dimC) == (27, 15, 43)
    tuples = []
    for kH in range(n + 3, min(m, 3 * n) + 1):
        rho = 3 * n - kH
        for u in range(0, 10):
            for dO in (0, 1):
                for q in (0, 1):
                    l0 = dO + q - u
                    if u < rho or l0 < 0: continue
                    tuples.append((kH, u, dO, q, rho, l0))
    sat = [t for t in tuples if t[1] == t[4] and t[5] == 0 and 0 < t[4] <= 2]
    rest = [t for t in tuples if t not in sat]
    out(f"D tuples (k_H,u,dO,q,rho,l0): {tuples}")
    out(f"D saturated (excluded by Z 1.3): {sat}")
    out(f"D rest: {rest}")
    assert len(tuples) == 5 and [t[:4] for t in rest] == [(14, 1, 1, 1), (14, 2, 1, 1)]
    rows = []
    for (kH, u, dO, q, rho, l0) in rest:
        Om = rhoJ + u + dO + q; y = r - Om
        dimCY = dimC - rhoJ - u - dO
        dimSY = dimV - u
        assert dimCY == dimSY          # S_Y = C_Y (dO = 1)
        eps = 2 * dimCY - y
        for c3 in range(eps + 1):
            s1 = eps - c3
            p2 = y - dimCY - c3
            assert y == s1 + 2 * p2 + 3 * c3 and dimCY == s1 + p2 + 2 * c3
            for beta in range(p2, 26):
                rows.append((u, Om, y, eps, p2, c3, s1, beta, dimV - beta, Om - 3))
    for row in rows:
        out("D row (u,|Omega|,y,eps,p,c3,s1,beta,pi',Ziel-B rank) = " + str(row))
    assert len(rows) == 4
    # pi' >= 2: in every basis (d in {1,2}) |Omega| >= 17, and |Omega| = 17 forces u=rho=1, l0=0
    poss = []
    for d in (1, 2):
        for u in range(1, 6):
            for dO in range(d + 1):
                for q in range(d + 1):
                    if u > dO + q: continue
                    Om = rhoJ + u + dO + q
                    poss.append((d, u, dO, q, Om))
    assert min(p[4] for p in poss) == 17
    seventeen = [p for p in poss if p[4] == 17]
    assert all(p[1] == 1 and p[2] + p[3] == 1 for p in seventeen)
    out(f"D bases with |Omega| = 17: {seventeen}; beta >= 26 needs |Y| >= 52, |Omega| <= 17: only these, all saturated")

# ------------------------------------------------------------- Part E
def part_E(out=print):
    """<2,2,3> projection: left 2x2 (outer X,Y x inner), right 2x3 (inner x data J,K,I).
    A product is given by left forms x,y in F2^2 (as row vectors) and right forms
    J,K,I in F2^2 (columns). Tensor in F2^(4) (x) F2^(6)."""
    forms = [(1, 0), (0, 1), (1, 1)]
    def tens(x_, y_, J, K, I):
        L = [x_[0], x_[1], y_[0], y_[1]]          # left (row a, inner j) -> index 2a+j
        # right (inner j, data d) -> index 3j+d. The right value of a product is read at
        # the swapped inner vector J2 v, so the inner column of B is J2 applied to the
        # coefficient vector of the form: inner index j carries coefficient 1-j.
        Rm = [J[1], K[1], I[1], J[0], K[0], I[0]]
        v = 0
        for a in range(4):
            for b in range(6):
                if L[a] and Rm[b]: v |= 1 << (6 * a + b)
        return v
    zero = (0, 0)
    inactive = []
    for f in forms:
        for g in forms:
            inactive += [tens(zero, f, g, zero, zero), tens(f, zero, zero, g, zero), tens(f, f, zero, zero, g)]
    # target slices of <2,2,3>: output (a,d): sum_j L(a,j) (x) R(j,d)
    def slice_(a, d):
        v = 0
        for j in range(2):
            v |= 1 << (6 * (2 * a + j) + (3 * j + d))
        return v
    targets = [slice_(a, d) for a in range(2) for d in range(3)]
    assert rank_bits(inactive) == 12 and rank_bits(inactive + targets) == 15
    def prod(f, g):   # product of two binary linear forms in (v0, v1) as quadric bits (v0^2, v0v1, v1^2)
        return (f[0] & g[0]) | (((f[0] & g[1]) ^ (f[1] & g[0])) << 1) | ((f[1] & g[1]) << 2)
    quads = sorted({prod(f, g) for f in forms for g in forms})
    assert len(quads) == 6
    stats = {}
    for F1, F2, F3 in itertools.product(quads, repeat=3):
        active = []
        for x_, y_ in itertools.permutations(forms, 2):
            xy = tuple(a ^ b for a, b in zip(x_, y_))
            for J, K, I in itertools.product(forms, repeat=3):
                if (prod(x_, J), prod(y_, K), prod(xy, I)) == (F1, F2, F3):
                    active.append(tens(x_, y_, J, K, I))
        assert len(active) <= 2
        r1 = rank_bits(inactive + active); r2 = rank_bits(inactive + active + targets)
        assert r2 > r1
        key = (len(active), r1, r2 - r1); stats[key] = stats.get(key, 0) + 1
    out(f"E <2,2,3> projection: 216 quadric triples, (#active, span rank, missing targets) -> count: {sorted(stats.items())}")
    assert sum(stats.values()) == 216

def rank_bits(vs):
    piv = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    return len(piv)

# ------------------------------------------------------------------ main
def main():
    rng = random.Random(20261223)
    part_C(); part_D(); part_E()
    data = ROOT / "erkundung" / "steigung-fuenf" / "pappus"
    files = ["3x2x16-r79-gf2-codex.json", "3x2x16-r79-gf2.json", "3x2x17-r84-gf2.json", "3x2x18-r89-gf2.json"]
    Ss = {f: load(data / f) for f in files}
    hk = ROOT / "verfahren"
    for f in ["3x2x5-r25-hk71.json", "3x2x6-r30-hk71.json", "3x2x7-r35-hk71.json", "3x2x8-r40-hk71.json"]:
        S = load(hk / f)
        if check_brent(*S): Ss[f + " (mod 2)"] = S
        else: print(f"skip {f}: not a decomposition mod 2")
    Ss["direct sum 16+16"] = direct_sum(Ss[files[1]], Ss[files[1]])
    for name, S in Ss.items():
        part_B(name, S, rng)
    for name in files + ["direct sum 16+16"]:
        part_A(name, Ss[name], rng)
    part_A2(rng)
    print("all checks passed")

if __name__ == "__main__":
    main()
