#!/usr/bin/env python3
"""
Verification and finite-field probe script for the residual branch (R1)-(R9)
(characteristic 2, <3,2,9>, Case A, r0 = 7, dim J0 = 2, (V1) fails).

Standard library only. Invoke via:
    python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-pruefung.py
"""

from collections import Counter
from itertools import combinations
import random
import time


class GF2k:
    """Arithmetic over GF(2^k) using a primitive/irreducible polynomial."""

    def __init__(self, q: int, poly: int):
        self.q = q
        self.poly = poly
        mul = [[0] * q for _ in range(q)]
        for a in range(q):
            for b in range(q):
                x, y, r = a, b, 0
                while y:
                    if y & 1:
                        r ^= x
                    x <<= 1
                    if x & q:
                        x ^= poly
                    y >>= 1
                mul[a][b] = r
        inv = [0] * q
        for a in range(1, q):
            for b in range(1, q):
                if mul[a][b] == 1:
                    inv[a] = b
                    break
        sq = [mul[a][a] for a in range(q)]
        sqrt = [0] * q
        for a in range(q):
            sqrt[sq[a]] = a
        self.mul = mul
        self.inv = inv
        self.sq = sq
        self.sqrt = sqrt

    def rref(self, mat):
        if not mat:
            return [], []
        A = [row[:] for row in mat]
        m, n = len(A), len(A[0])
        mul, inv = self.mul, self.inv
        r = 0
        pivs = []
        for c in range(n):
            piv = next((i for i in range(r, m) if A[i][c]), None)
            if piv is None:
                continue
            A[r], A[piv] = A[piv], A[r]
            ip = inv[A[r][c]]
            rr = [mul[x][ip] for x in A[r]]
            A[r] = rr
            for i in range(m):
                f = A[i][c]
                if i != r and f:
                    row_i = A[i]
                    for j in range(c, n):
                        row_i[j] ^= mul[f][rr[j]]
            pivs.append(c)
            r += 1
        return A, pivs

    def rank(self, mat) -> int:
        return len(self.rref(mat)[1])

    def nullspace(self, mat):
        A, pivs = self.rref(mat)
        if not A:
            return []
        n = len(A[0])
        ps = set(pivs)
        free = [c for c in range(n) if c not in ps]
        basis = []
        for fc in free:
            v = [0] * n
            v[fc] = 1
            for i, pc in enumerate(pivs):
                v[pc] = A[i][fc]
            basis.append(v)
        return basis

    def solve(self, A, b):
        m, n = len(A), len(A[0])
        aug = [A[i][:] + [b[i]] for i in range(m)]
        R, pivs = self.rref(aug)
        if n in pivs:
            return None
        x = [0] * n
        for i, pc in enumerate(pivs):
            x[pc] = R[i][n]
        return x


BASIS17 = [(hi, mi) for hi in range(3) for mi in range(6) if not (hi == 0 and mi == 0)]
BASIS17_IDX = {b: i for i, b in enumerate(BASIS17)}


def sym3_matrix(gf: GF2k, Del, c2, c1):
    mul = gf.mul
    rows = []
    for i in range(4):
        for j in range(4 - i):
            k = 3 - i - j
            row = []
            for w in range(10):
                val = 1
                for _ in range(i):
                    val = mul[val][Del[w]]
                for _ in range(j):
                    val = mul[val][c2[w]]
                for _ in range(k):
                    val = mul[val][c1[w]]
                row.append(val)
            rows.append(row)
    return rows


def part1_theorem1_rk9(gf16: GF2k):
    print("=== Part 1: Theorem 1 check (rk M = 9 + pi(J)|_Omega <= J|_Omega over GF(16)) ===")
    rng = random.Random(42)
    mul, sq, sqrt = gf16.mul, gf16.sq, gf16.sqrt
    rk9_cnt = 0
    dimJ7_cnt = 0
    b0_sol_cnt = 0
    id_ok_cnt = 0

    all_pts = [(x, y) for x in range(gf16.q) for y in range(gf16.q)]
    for _ in range(300):
        pts = rng.sample(all_pts, 10)
        A1 = [p[0] for p in pts]
        A2 = [p[1] for p in pts]
        monoms = [
            [1] * 10,
            [sqrt[A1[w]] for w in range(10)],
            [sqrt[A2[w]] for w in range(10)],
            [A1[w] for w in range(10)],
            [sqrt[mul[A1[w]][A2[w]]] for w in range(10)],
            [A2[w] for w in range(10)],
        ]
        eqs = []
        for mon in monoms:
            eqs.append(mon[:] + [0] * 10)
            eqs.append([0] * 10 + mon[:])
            eqs.append([mul[mon[w]][A1[w]] for w in range(10)] + [mul[mon[w]][A2[w]] for w in range(10)])
        ns = gf16.nullspace(eqs)
        if not ns:
            continue
        coeffs = [rng.randint(0, gf16.q - 1) for _ in range(len(ns))]
        if all(c == 0 for c in coeffs):
            coeffs[0] = 1
        vec = [0] * 20
        for c, b in zip(coeffs, ns):
            for j in range(20):
                vec[j] ^= mul[c][b[j]]
        v1, v2 = vec[:10], vec[10:]
        if any(v1[w] == 0 and v2[w] == 0 for w in range(10)):
            continue
        v0 = [mul[A1[w]][v1[w]] ^ mul[A2[w]][v2[w]] for w in range(10)]
        if gf16.rank(sym3_matrix(gf16, v0, v1, v2)) < 10:
            continue
        rk9_cnt += 1
        # Verify the exact identity b0*h0 + a1*b1*h11 + a2*b2*h22 = lambda*c1*c2*Delta for random b0
        C2, C1, DEL = v1, v2, v0
        H0 = [sq[DEL[w]] for w in range(10)]
        H1 = [sq[C2[w]] for w in range(10)]
        H2 = [sq[C1[w]] for w in range(10)]
        B0 = [rng.randint(0, gf16.q - 1) for _ in range(10)]
        B1 = [mul[A1[w]][B0[w]] ^ C1[w] for w in range(10)]
        B2 = [mul[A2[w]][B0[w]] ^ C2[w] for w in range(10)]
        ok_id = True
        for w in range(10):
            lhs = mul[B0[w]][H0[w]] ^ mul[mul[A1[w]][B1[w]]][H1[w]] ^ mul[mul[A2[w]][B2[w]]][H2[w]]
            rhs = mul[mul[C1[w]][C2[w]]][DEL[w]]
            if lhs != rhs:
                ok_id = False
                break
        if ok_id:
            id_ok_cnt += 1

        Jr = []
        for h in (H0, H1, H2):
            Jr.append(h[:])
            Jr.append([mul[A1[w]][h[w]] for w in range(10)])
            Jr.append([mul[A2[w]][h[w]] for w in range(10)])
        if gf16.rank(Jr) != 7:
            continue
        dimJ7_cnt += 1
        Jp = gf16.nullspace(Jr)
        sysA, sysb = [], []
        for psi in Jp:
            for h in (H0, H1, H2):
                sysA.append([mul[psi[w]][h[w]] for w in range(10)])
                sysb.append(0)
                sysA.append([mul[mul[psi[w]][A1[w]]][h[w]] for w in range(10)])
                rhs = 0
                for w in range(10):
                    rhs ^= mul[mul[psi[w]][C1[w]]][h[w]]
                sysb.append(rhs)
                sysA.append([mul[mul[psi[w]][A2[w]]][h[w]] for w in range(10)])
                rhs = 0
                for w in range(10):
                    rhs ^= mul[mul[psi[w]][C2[w]]][h[w]]
                sysb.append(rhs)
        if gf16.solve(sysA, sysb) is not None:
            b0_sol_cnt += 1

    print(f"  rk(M)=9 Omega-samples: {rk9_cnt}, identity verified: {id_ok_cnt}/{rk9_cnt}")
    print(f"  with dim(J|_Omega)=7: {dimJ7_cnt}, admitting b0^Omega with pi(J)|_Omega <= J|_Omega: {b0_sol_cnt}")
    assert id_ok_cnt == rk9_cnt and b0_sol_cnt == 0


def part2_theorem5_kerT(gf16: GF2k, gf64: GF2k):
    print("\n=== Part 2: Theorem 5 check (Hilbert-Burch dimensions & dim ker(T) >= 2 exclusion) ===")

    def poly_add(gf, A, B):
        R = dict(A)
        for k, v in B.items():
            nv = R.get(k, 0) ^ v
            if nv:
                R[k] = nv
            elif k in R:
                del R[k]
        return R

    def poly_mul(gf, A, B):
        mul = gf.mul
        R = {}
        for (a1, b1, c1), v1 in A.items():
            for (a2, b2, c2), v2 in B.items():
                k = (a1 + a2, b1 + b2, c1 + c2)
                nv = R.get(k, 0) ^ mul[v1][v2]
                if nv:
                    R[k] = nv
                elif k in R:
                    del R[k]
        return R

    def monoms(d):
        return [(a, b, d - a - b) for a in range(d + 1) for b in range(d + 1 - a)]

    def polys_rank(gf, polys, d):
        ms = monoms(d)
        idx = {m: i for i, m in enumerate(ms)}
        mat = []
        for p in polys:
            row = [0] * len(ms)
            for k, v in p.items():
                row[idx[k]] = v
            mat.append(row)
        return gf.rank(mat)

    def Q_from_E(gf, E):
        P = [{(1, 0, 0): 1}, {(0, 1, 0): 1}, {(0, 0, 1): 1}]
        v = []
        for i in range(3):
            p = {}
            for j in range(3):
                if E[i][j]:
                    p = poly_add(gf, p, poly_mul(gf, {(0, 0, 0): E[i][j]}, P[j]))
            v.append(p)
        Q0 = poly_add(gf, poly_mul(gf, P[1], v[2]), poly_mul(gf, P[2], v[1]))
        Q1 = poly_add(gf, poly_mul(gf, P[2], v[0]), poly_mul(gf, P[0], v[2]))
        Q2 = poly_add(gf, poly_mul(gf, P[0], v[1]), poly_mul(gf, P[1], v[0]))
        return [Q0, Q1, Q2]

    # 2a: Exact dimensions across all 5 canonical normal forms of non-scalar 3x3 matrices over GF(16)
    normal_forms = [
        ("diag_3", [[0, 0, 0], [0, 1, 0], [0, 0, 2]]),
        ("jordan_3", [[0, 1, 0], [0, 0, 1], [0, 0, 0]]),
        ("jordan_2+1", [[0, 1, 0], [0, 0, 0], [0, 0, 1]]),
        ("rank1_semisimple", [[1, 0, 0], [0, 0, 0], [0, 0, 0]]),
        ("rank1_nilpotent", [[0, 1, 0], [0, 0, 0], [0, 0, 0]]),
    ]
    print("  2a) Canonical normal form dimensions dim(I_3), dim((I^2)_6), codim <= 12:")
    for name, E in normal_forms:
        Qs = Q_from_E(gf16, E)
        I3 = [poly_mul(gf16, {m: 1}, Qi) for m in monoms(1) for Qi in Qs]
        I2_6 = [poly_mul(gf16, {m: 1}, poly_mul(gf16, Qs[i], Qs[j])) for m in monoms(2) for i in range(3) for j in range(i, 3)]
        dI3 = polys_rank(gf16, I3, 3)
        dI2_6 = polys_rank(gf16, I2_6, 6)
        diff = dI2_6 - dI3
        print(f"      {name:18s}: dim(I_3)={dI3:2d}, dim((I^2)_6)={dI2_6:2d}, diff={diff:2d} => dim K >= {17 - diff}")
        assert diff <= 12

    # 2b: Legal Jordan-form pairs over GF(16)
    rng = random.Random(123)
    mul16, sq16 = gf16.mul, gf16.sq

    def matmul3(gf, A, B):
        m = gf.mul
        return [[m[A[i][0]][B[0][j]] ^ m[A[i][1]][B[1][j]] ^ m[A[i][2]][B[2][j]] for j in range(3)] for i in range(3)]

    def rand_gl3(gf):
        while True:
            M = [[rng.randint(0, gf.q - 1) for _ in range(3)] for _ in range(3)]
            if gf.rank(M) == 3:
                aug = [M[i][:] + [1 if i == j else 0 for j in range(3)] for i in range(3)]
                R, _ = gf.rref(aug)
                return M, [R[i][3:] for i in range(3)]

    def ev_g(gf, E, x, y):
        m, sq = gf.mul, gf.sq
        P = [1, x, y]
        u = [m[E[i][0]][P[0]] ^ m[E[i][1]][P[1]] ^ m[E[i][2]][P[2]] for i in range(3)]
        return sq[m[x][u[0]] ^ u[1]], sq[m[y][u[0]] ^ u[2]]

    def make_E(kind):
        if kind == "inf_rank1":
            return [[rng.randint(1, gf16.q - 1), 0, 0], [rng.randint(0, gf16.q - 1), 0, 0], [rng.randint(0, gf16.q - 1), 0, 0]]
        J_map = {
            "diag_3": [[0, 0, 0], [0, 1, 0], [0, 0, 2]],
            "jordan_3": [[0, 1, 0], [0, 0, 1], [0, 0, 0]],
            "jordan_2+1": [[0, 1, 0], [0, 0, 0], [0, 0, 1]],
        }
        P, Pi = rand_gl3(gf16)
        return matmul3(gf16, matmul3(gf16, P, J_map[kind]), Pi)

    print("  2b) Legal Jordan-type pairs (E1, E2) over GF(16) (p1*, p2*, Z12 as 2-dim + all C=0 as 1-dim):")
    kinds = ["diag_3", "jordan_3", "jordan_2+1", "inf_rank1"]
    for i, k1 in enumerate(kinds):
        for j in range(i, len(kinds)):
            k2 = kinds[j]
            max_r1, max_ra, valid = 0, 0, 0
            for _ in range(25):
                E1, E2 = make_E(k1), make_E(k2)
                z1 = [(x, y) for x in range(gf16.q) for y in range(gf16.q) if ev_g(gf16, E1, x, y) == (0, 0)]
                z2 = [(x, y) for x in range(gf16.q) for y in range(gf16.q) if ev_g(gf16, E2, x, y) == (0, 0)]
                if len(z1) > 3 or len(z2) > 3:
                    continue
                s1, s2 = set(z1), set(z2)
                if not (s2 - s1) or not (s1 - s2):
                    continue
                p1s = next(iter(s2 - s1))
                p2s = next(iter(s1 - s2))
                p2_set = {p1s, p2s} | (s1 & s2)
                valid += 1
                rows2 = []
                for x, y in p2_set:
                    ms = [1, x, y, sq16[x], mul16[x][y], sq16[y]]
                    r1, r2 = [], []
                    for hi, mi in BASIS17:
                        if hi == 0:
                            r1.append(mul16[sq16[x]][ms[mi]])
                            r2.append(mul16[sq16[y]][ms[mi]])
                        elif hi == 1:
                            r1.append(ms[mi])
                            r2.append(0)
                        else:
                            r1.append(0)
                            r2.append(ms[mi])
                    rows2.append(r1)
                    rows2.append(r2)
                rows1 = []
                for x in range(gf16.q):
                    for y in range(gf16.q):
                        if (x, y) in p2_set:
                            continue
                        a1, a2 = ev_g(gf16, E1, x, y)
                        b1, b2 = ev_g(gf16, E2, x, y)
                        if (mul16[a1][b2] ^ mul16[a2][b1]) == 0:
                            mu1, mu2 = (a2, a1) if (a1, a2) != (0, 0) else (b2, b1)
                            mu0 = mul16[sq16[x]][mu1] ^ mul16[sq16[y]][mu2]
                            mus = [mu0, mu1, mu2]
                            ms = [1, x, y, sq16[x], mul16[x][y], sq16[y]]
                            rows1.append([mul16[mus[hi]][ms[mi]] for hi, mi in BASIS17])
                r1 = gf16.rank(rows1)
                ra = gf16.rank(rows2 + rows1)
                max_r1 = max(max_r1, r1)
                max_ra = max(max_ra, ra)
            print(f"      {k1:10s} x {k2:10s}: valid={valid:2d}, max_rk(1dim)={max_r1:2d}, max_rk(all)={max_ra:2d}")
            assert max_ra <= 14

    # 2c: Forced common zeros |Z12| in {0, 1, 2} over GF(64)
    print("  2c) Forced common zeros |Z12| in {0, 1, 2} over GF(64):")
    rng64 = random.Random(7)
    mul64, sq64 = gf64.mul, gf64.sq

    def sample_g_vanishing(pts):
        eqs = []
        for x, y in pts:
            U, V = sq64[x], sq64[y]
            eqs.append([1, U, V, 0, 0, 0, sq64[U], mul64[U][V]])
            eqs.append([0, 0, 0, 1, U, V, mul64[U][V], sq64[V]])
        ns = gf64.nullspace(eqs)
        if not ns:
            return None
        cs = [rng64.randint(0, gf64.q - 1) for _ in range(len(ns))]
        if all(c == 0 for c in cs):
            cs[0] = 1
        vec = [0] * 8
        for c, b in zip(cs, ns):
            for idx in range(8):
                vec[idx] ^= mul64[c][b[idx]]
        return vec

    def ev_p64(p, x, y):
        U, V = sq64[x], sq64[y]
        lin = mul64[p[6]][U] ^ mul64[p[7]][V]
        return (
            p[0] ^ mul64[p[1]][U] ^ mul64[p[2]][V] ^ mul64[U][lin],
            p[3] ^ mul64[p[4]][U] ^ mul64[p[5]][V] ^ mul64[V][lin],
        )

    all64 = [(x, y) for x in range(gf64.q) for y in range(gf64.q)]
    for num_common in (0, 1, 2):
        rks1, rksa = Counter(), Counter()
        for _ in range(15):
            pts = rng64.sample(all64, 2 + num_common)
            p1s, p2s, comm = pts[0], pts[1], pts[2:]
            p1 = sample_g_vanishing([p2s] + comm)
            p2 = sample_g_vanishing([p1s] + comm)
            if p1 is None or p2 is None:
                continue
            if ev_p64(p1, *p1s) == (0, 0) or ev_p64(p2, *p2s) == (0, 0):
                continue
            pts_set = set(pts)
            rows2 = []
            for x, y in pts:
                ms = [1, x, y, sq64[x], mul64[x][y], sq64[y]]
                r1, r2 = [], []
                for hi, mi in BASIS17:
                    if hi == 0:
                        r1.append(mul64[sq64[x]][ms[mi]])
                        r2.append(mul64[sq64[y]][ms[mi]])
                    elif hi == 1:
                        r1.append(ms[mi])
                        r2.append(0)
                    else:
                        r1.append(0)
                        r2.append(ms[mi])
                rows2.append(r1)
                rows2.append(r2)
            rows1 = []
            for x in range(gf64.q):
                for y in range(gf64.q):
                    if (x, y) in pts_set:
                        continue
                    a1, a2 = ev_p64(p1, x, y)
                    b1, b2 = ev_p64(p2, x, y)
                    if (mul64[a1][b2] ^ mul64[a2][b1]) == 0:
                        if (a1, a2) != (0, 0):
                            mu1, mu2 = a2, a1
                        elif (b1, b2) != (0, 0):
                            mu1, mu2 = b2, b1
                        else:
                            continue
                        mu0 = mul64[sq64[x]][mu1] ^ mul64[sq64[y]][mu2]
                        mus = [mu0, mu1, mu2]
                        ms = [1, x, y, sq64[x], mul64[x][y], sq64[y]]
                        rows1.append([mul64[mus[hi]][ms[mi]] for hi, mi in BASIS17])
            if len(rows1) < 13:
                continue
            r1 = gf64.rank(rows1)
            ra = gf64.rank(rows2 + rows1)
            rks1[r1] += 1
            rksa[ra] += 1
            assert ra <= 14
        print(f"      |Z12|={num_common} (N2={2 + num_common}): rk(1dim)={sorted(rks1.items())}, rk(all)={sorted(rksa.items())}")


def part3_theorem6_gf4(gf4: GF2k):
    print("\n=== Part 3: Theorem 6 check (GF(4) impossibility for all N2 in {1,2,3,4}) ===")
    rng = random.Random(7)
    mul, sq = gf4.mul, gf4.sq
    tested_by_N2 = Counter()
    max_rk_by_N2 = Counter()
    for _ in range(1500):
        params = [rng.randint(0, 3) for _ in range(8)]
        if all(p == 0 for p in params):
            continue
        c0, c1, c2, d0, d1, d2, al1, al2 = params
        zeros, nonzeros = [], []
        for x in range(4):
            U = sq[x]
            for y in range(4):
                V = sq[y]
                lin = mul[al1][U] ^ mul[al2][V]
                g1 = c0 ^ mul[c1][U] ^ mul[c2][V] ^ mul[U][lin]
                g2 = d0 ^ mul[d1][U] ^ mul[d2][V] ^ mul[V][lin]
                if g1 == 0 and g2 == 0:
                    zeros.append((x, y))
                else:
                    nonzeros.append((x, y, g1, g2))
        if len(zeros) > 3 or not nonzeros:
            continue
        N2 = 1 + len(zeros)
        pstar = nonzeros[0]
        rows = []
        for x, y in [(pstar[0], pstar[1])] + zeros:
            ms = [1, x, y, sq[x], mul[x][y], sq[y]]
            r1, r2 = [], []
            for hi, mi in BASIS17:
                if hi == 0:
                    r1.append(mul[sq[x]][ms[mi]])
                    r2.append(mul[sq[y]][ms[mi]])
                elif hi == 1:
                    r1.append(ms[mi])
                    r2.append(0)
                else:
                    r1.append(0)
                    r2.append(ms[mi])
            rows.append(r1)
            rows.append(r2)
        for x, y, g1, g2 in nonzeros[1:]:
            mu1, mu2 = g2, g1
            mu0 = mul[sq[x]][mu1] ^ mul[sq[y]][mu2]
            mus = [mu0, mu1, mu2]
            ms = [1, x, y, sq[x], mul[x][y], sq[y]]
            rows.append([mul[mus[hi]][ms[mi]] for hi, mi in BASIS17])
        r = gf4.rank(rows)
        tested_by_N2[N2] += 1
        if r > max_rk_by_N2[N2]:
            max_rk_by_N2[N2] = r
        assert r <= 16
    print(f"  GF(4) tested maximal configurations by N2: {sorted(tested_by_N2.items())}")
    print(f"  GF(4) max rk(ev_{{2,Y}}) by N2 (all <= 16 < 17): {sorted(max_rk_by_N2.items())}")


def part4_combinatorial_narrowing():
    print("\n=== Part 4: Exhaustive combinatorial narrowing under Theorems 1-5 ===")
    surv = []
    for N2 in range(1, 5):
        N1 = 17 - 2 * N2
        for B0 in range(4):
            for G_I in range(6):
                G1 = 10 - B0 - G_I
                if G1 < 1:
                    continue
                for g_in_I in range(min(G_I, 4 - B0) + 1):
                    g_in = g_in_I + B0
                    if g_in < 1 or g_in > 4:
                        continue
                    g_out = G_I - g_in_I
                    ok = False
                    for b2_other in range(min(B0, N2 - 1) + 1):
                        b2 = B0 + b2_other
                        for b1_al in range(2 * B0 - b2 + 1):
                            if N1 < 6 * B0 - b2 + b1_al:
                                continue
                            for s_in in range((N2 - 1) - b2_other + 1):
                                if s_in > 2 * g_in_I:
                                    continue
                                g2_in = g_in_I + s_in
                                g2_out_max = min(3 * g_out, 4 * (N2 - 1) - b2_other - s_in)
                                if g_out == 0:
                                    g2_out_feas = 0
                                else:
                                    cap_pairs = (N2 - 1) * (N2 - 2) // 2
                                    g2_out_feas = -1
                                    for cand in range(g2_out_max, -1, -1):
                                        if cand > g_out * min(3, N2 - 1):
                                            continue
                                        q_div, r_mod = divmod(cand, g_out)
                                        mp = r_mod * (q_div + 1) * q_div // 2 + (g_out - r_mod) * q_div * (q_div - 1) // 2
                                        if mp <= cap_pairs:
                                            g2_out_feas = cand
                                            break
                                    if g2_out_feas < 0:
                                        continue
                                if 3 * G_I <= g2_in + g2_out_feas + (N1 - b1_al):
                                    ok = True
                                    break
                            if ok:
                                break
                        if ok:
                            break
                    if ok:
                        surv.append((N2, N1, G1, G_I, B0, g_in_I, g_out))
    print(f"  Total surviving tuples (N2, N1, G1, G_I, B0, g_in_I, g_out): {len(surv)}")
    print(f"  By N2: {sorted(Counter(x[0] for x in surv).items())}")
    print(f"  By G1: {sorted(Counter(x[2] for x in surv).items())}")
    print(f"  By B0: {sorted(Counter(x[4] for x in surv).items())}")
    b0_3_N2 = sorted({x[0] for x in surv if x[4] == 3})
    print(f"  N2 values allowed when B0=3: {b0_3_N2}")
    assert min(x[2] for x in surv) == 2 and max(x[3] for x in surv) == 5 and b0_3_N2 == [1]


def part5_trial6_exclusion(gf64: GF2k):
    print("\n=== Part 5: Complete exclusion of trial=6 (gemini-15/16) over GF(64)_bar ===")
    mul, sq = gf64.mul, gf64.sq
    pts = [(1, 23), (5, 60), (7, 25), (8, 6), (9, 7), (14, 6), (34, 45), (38, 63), (42, 45), (50, 37)]
    a1 = [p[0] for p in pts]
    a2 = [p[1] for p in pts]
    b0 = [p[0] for p in pts]
    b1 = [p[1] for p in pts]
    b2 = [1] * 10
    c1 = [b1[w] ^ mul[a1[w]][b0[w]] for w in range(10)]
    c2 = [b2[w] ^ mul[a2[w]][b0[w]] for w in range(10)]
    Del = [mul[a1[w]][c2[w]] ^ mul[a2[w]][c1[w]] for w in range(10)]
    h0 = [sq[Del[w]] for w in range(10)]
    h1 = [sq[c2[w]] for w in range(10)]
    h2 = [sq[c1[w]] for w in range(10)]
    hs = [h0, h1, h2]

    # 5a: Point multiplicities and J|_Omega support
    Jr = []
    for h in hs:
        Jr.append(h[:])
        Jr.append([mul[a1[w]][h[w]] for w in range(10)])
        Jr.append([mul[a2[w]][h[w]] for w in range(10)])
    Jp = gf64.nullspace(Jr)
    assert len(Jp) == 3

    mult_cnt = Counter()
    triple_pts = []
    for x in range(gf64.q):
        for y in range(gf64.q):
            hit = [w for w in range(10) if (mul[c2[w]][x] ^ mul[c1[w]][y] ^ Del[w]) == 0]
            if len(hit) >= 2:
                mult_cnt[len(hit)] += 1
            if len(hit) >= 3:
                triple_pts.append(((x, y), hit))
    supp_le2 = 0
    for k in (1, 2):
        for comb in combinations(range(10), k):
            sub = [[Jp[r][c] for c in comb] for r in range(3)]
            if gf64.rank(sub) < k:
                supp_le2 += 1
    print(f"  5a) Line multiplicities (>=2) in GF(64)^2: {sorted(mult_cnt.items())}")
    print(f"      Subsets of size <=2 supporting nonzero v in J|_Omega: {supp_le2}")
    for pt, hit in triple_pts:
        sub = [[Jp[r][c] for c in hit] for r in range(3)]
        r_sub = gf64.rank(sub)
        print(f"      Triple point {pt} on lines {hit}: rk(J_perp|_hit) = {r_sub}")
        assert r_sub == len(hit)
    assert supp_le2 == 0 and len(triple_pts) == 1

    # 5b: Spectral span all_vecs and (all_vecs)^perp obstruction
    M17 = [[0] * 17 for _ in range(10)]
    L17 = [[0] * 17 for _ in range(10)]
    N17 = [[0] * 17 for _ in range(10)]
    for w in range(10):
        ms_M = [1, a1[w], a2[w], sq[a1[w]], mul[a1[w]][a2[w]], sq[a2[w]]]
        ms_L = [0, c1[w], c2[w], 0, Del[w], 0]
        ms_N = [sq[b0[w]], mul[b0[w]][b1[w]], mul[b0[w]][b2[w]], sq[b1[w]], mul[b1[w]][b2[w]], sq[b2[w]]]
        for col, (hi, mi) in enumerate(BASIS17):
            M17[w][col] = mul[hs[hi][w]][ms_M[mi]]
            L17[w][col] = mul[hs[hi][w]][ms_L[mi]]
            N17[w][col] = mul[hs[hi][w]][ms_N[mi]]

    all_vecs = []
    for mu in (1, 58, 59):
        for t in range(1, 10):
            s = mul[mu][t] ^ sq[mu]
            LtM = [[L17[w][c] ^ mul[t][M17[w][c]] for c in range(17)] for w in range(10)]
            NsM = [[N17[w][c] ^ mul[s][M17[w][c]] for c in range(17)] for w in range(10)]
            all_vecs.extend(gf64.nullspace(LtM + NsM))
    perp = gf64.nullspace(all_vecs)
    assert len(perp) == 2

    def eval_hm(f, hi, mi):
        if hi == 0 and mi == 0:
            return f[BASIS17_IDX[(1, 3)]] ^ f[BASIS17_IDX[(2, 5)]]
        return f[BASIS17_IDX[(hi, mi)]]

    mat_lin = []
    for f in perp:
        for hi in range(3):
            for mi, miX, miY in [(0, 1, 2), (1, 3, 4), (2, 4, 5)]:
                mat_lin.append([eval_hm(f, hi, mi), eval_hm(f, hi, miX), eval_hm(f, hi, miY)])
    ns_lin = gf64.nullspace(mat_lin)
    assert len(ns_lin) == 0

    mat_quad = []
    for f in perp:
        for hi in range(3):
            mat_quad.append([eval_hm(f, hi, mi) for mi in range(6)])
    ns_quad = gf64.nullspace(mat_quad)
    assert len(ns_quad) == 3

    zeros = []
    for x in range(gf64.q):
        for y in range(gf64.q):
            ms = [1, x, y, sq[x], mul[x][y], sq[y]]
            ok = True
            for qv in ns_quad:
                val = 0
                for idx in range(6):
                    val ^= mul[qv[idx]][ms[idx]]
                if val != 0:
                    ok = False
                    break
            if ok:
                zeros.append((x, y))
    print(f"  5b) dim(all_vecs)={17 - len(perp)}, dim(perp)={len(perp)}, dim(lin_kill)={len(ns_lin)}, dim(quad_kill)={len(ns_quad)}")
    print(f"      Common zeros of quad_kill in GF(64)^2: {zeros}")
    assert zeros == [(1, 1), (58, 59), (59, 58)]
    for P in zeros:
        hits = [w for w in range(10) if (mul[c2[w]][P[0]] ^ mul[c1[w]][P[1]] ^ Del[w]) == 0]
        print(f"      Line incidences of forced 2-dim point {P}: {hits}")
        assert hits == []


def part6_probes_gf8_gf16(gf8: GF2k, gf16: GF2k):
    print("\n=== Part 6: Finite-field probes for N2 in {1,2,3,4} over GF(8) and GF(16) ===")
    weven_idx = [i for i, (_, mi) in enumerate(BASIS17) if mi in (0, 3, 5)]

    # 6a: Check dim(V_inv) on valid Y-models (rk EY = 17, w* in W_{p*} cap W_even) for N2 = 1..4
    # By Corollary 5b, every valid (R1)-(R9) configuration must have dim(V_inv) >= 3.
    print("  6a) Y-model probe for Corollary 5b (requires dim(V_inv) >= 3):")
    for name, gf, trials in [("GF(8)", gf8, 250), ("GF(16)", gf16, 150)]:
        rng = random.Random(31)
        mul, sq = gf.mul, gf.sq
        all_pts = [(x, y) for x in range(gf.q) for y in range(gf.q)]
        for N2 in (1, 2, 3, 4):
            N1 = 17 - 2 * N2
            dist = Counter()
            for _ in range(trials):
                # Force g^(1) to vanish at N2-1 chosen points
                other2 = rng.sample(all_pts, N2 - 1) if N2 > 1 else []
                if other2:
                    eqs = []
                    for x, y in other2:
                        U, V = sq[x], sq[y]
                        eqs.append([1, U, V, 0, 0, 0, sq[U], mul[U][V]])
                        eqs.append([0, 0, 0, 1, U, V, mul[U][V], sq[V]])
                    ns = gf.nullspace(eqs)
                    if not ns:
                        continue
                    cs = [rng.randint(0, gf.q - 1) for _ in range(len(ns))]
                    if all(c == 0 for c in cs):
                        cs[0] = 1
                    p = [0] * 8
                    for c, b in zip(cs, ns):
                        for idx in range(8):
                            p[idx] ^= mul[c][b[idx]]
                else:
                    p = [rng.randint(0, gf.q - 1) for _ in range(8)]
                if all(v == 0 for v in p):
                    continue
                zeros, nonzeros = [], []
                for x, y in all_pts:
                    U, V = sq[x], sq[y]
                    lin = mul[p[6]][U] ^ mul[p[7]][V]
                    g1 = p[0] ^ mul[p[1]][U] ^ mul[p[2]][V] ^ mul[U][lin]
                    g2 = p[3] ^ mul[p[4]][U] ^ mul[p[5]][V] ^ mul[V][lin]
                    if g1 == 0 and g2 == 0:
                        zeros.append((x, y))
                    else:
                        nonzeros.append((x, y, g1, g2))
                if len(zeros) > 3 or len(nonzeros) < 1 + N1:
                    continue
                samp = rng.sample(nonzeros, 1 + N1)
                pstar = (samp[0][0], samp[0][1])
                p1s = samp[1:]
                EY = []
                coords = []
                for x, y in [pstar] + other2:
                    ms = [1, x, y, sq[x], mul[x][y], sq[y]]
                    r1, r2 = [], []
                    for hi, mi in BASIS17:
                        if hi == 0:
                            r1.append(mul[sq[x]][ms[mi]])
                            r2.append(mul[sq[y]][ms[mi]])
                        elif hi == 1:
                            r1.append(ms[mi])
                            r2.append(0)
                        else:
                            r1.append(0)
                            r2.append(ms[mi])
                    EY.append(r1)
                    EY.append(r2)
                    coords.append((x, y))
                    coords.append((x, y))
                for x, y, g1, g2 in p1s:
                    mu1, mu2 = g2, g1
                    mu0 = mul[sq[x]][mu1] ^ mul[sq[y]][mu2]
                    mus = [mu0, mu1, mu2]
                    ms = [1, x, y, sq[x], mul[x][y], sq[y]]
                    EY.append([mul[mus[hi]][ms[mi]] for hi, mi in BASIS17])
                    coords.append((x, y))
                if gf.rank(EY) < 17:
                    continue
                Weven_cols = [[EY[r][c] for r in range(17)] for c in weven_idx]
                Weven_perp = gf.nullspace(Weven_cols)
                eqs_inv = []
                for f in Weven_perp:
                    rowX, rowY = [], []
                    for k in range(8):
                        sX, sY = 0, 0
                        for r in range(17):
                            sX ^= mul[f[r]][mul[coords[r][0]][Weven_cols[k][r]]]
                            sY ^= mul[f[r]][mul[coords[r][1]][Weven_cols[k][r]]]
                        rowX.append(sX)
                        rowY.append(sY)
                    eqs_inv.append(rowX)
                    eqs_inv.append(rowY)
                d_inv = len(gf.nullspace(eqs_inv))
                dist[d_inv] += 1
            print(f"      {name} N2={N2} (N1={N1:2d}): valid rk=17 models={sum(dist.values()):3d}, dim(V_inv) dist={sorted(dist.items())}")

    # 6b: Pure-Omega probe for Corollary 5a (at p*=(0,0): chi(M(m*h))=0 on 16 pairs, (alpha,beta)!=(0,0))
    print("  6b) Pure-Omega probe for Corollary 5a (16 vanishing equations at p*=(0,0)):")
    for name, gf, trials in [("GF(8)", gf8, 200), ("GF(16)", gf16, 200)]:
        rng = random.Random(42)
        mul, sq, sqrt = gf.mul, gf.sq, gf.sqrt
        all_pts = [(x, y) for x in range(gf.q) for y in range(gf.q)]
        dimJ_cnt = Counter()
        b0_hits = 0
        for _ in range(trials):
            pts = rng.sample(all_pts, 10)
            A1 = [p[0] for p in pts]
            A2 = [p[1] for p in pts]
            monoms = [
                [1] * 10,
                [sqrt[A1[w]] for w in range(10)],
                [sqrt[A2[w]] for w in range(10)],
                [A1[w] for w in range(10)],
                [sqrt[mul[A1[w]][A2[w]]] for w in range(10)],
                [A2[w] for w in range(10)],
            ]
            eqs = []
            for idx, mon in enumerate(monoms):
                if idx > 0:
                    eqs.append(mon[:] + [0] * 10)
                    eqs.append([0] * 10 + mon[:])
                eqs.append([mul[mon[w]][A1[w]] for w in range(10)] + [mul[mon[w]][A2[w]] for w in range(10)])
            ns = gf.nullspace(eqs)
            if not ns:
                continue
            cs = [rng.randint(0, gf.q - 1) for _ in range(len(ns))]
            if all(c == 0 for c in cs):
                cs[0] = 1
            vec = [0] * 20
            for c, b in zip(cs, ns):
                for j in range(20):
                    vec[j] ^= mul[c][b[j]]
            v1, v2 = vec[:10], vec[10:]
            if any(v1[w] == 0 and v2[w] == 0 for w in range(10)):
                continue
            s1, s2 = 0, 0
            for w in range(10):
                s1 ^= v1[w]
                s2 ^= v2[w]
            if s1 == 0 and s2 == 0:
                continue
            v0 = [mul[A1[w]][v1[w]] ^ mul[A2[w]][v2[w]] for w in range(10)]
            if gf.rank(sym3_matrix(gf, v0, v1, v2)) < 10:
                continue
            V9 = []
            for i in range(4):
                for j in range(4 - i):
                    k = 3 - i - j
                    if (i, j, k) == (1, 1, 1):
                        continue
                    row = []
                    for w in range(10):
                        val = 1
                        for _ in range(i):
                            val = mul[val][v0[w]]
                        for _ in range(j):
                            val = mul[val][v1[w]]
                        for _ in range(k):
                            val = mul[val][v2[w]]
                        row.append(val)
                    V9.append(row)
            ns_t = gf.nullspace(V9)
            if len(ns_t) != 1 or any(x == 0 for x in ns_t[0]):
                continue
            t = ns_t[0]
            H0 = [sq[v0[w]] for w in range(10)]
            H1 = [sq[v1[w]] for w in range(10)]
            H2 = [sq[v2[w]] for w in range(10)]
            Jr = []
            for h in (H0, H1, H2):
                Jr.append(h[:])
                Jr.append([mul[A1[w]][h[w]] for w in range(10)])
                Jr.append([mul[A2[w]][h[w]] for w in range(10)])
            rJ = gf.rank(Jr)
            dimJ_cnt[rJ] += 1
            if rJ != 7:
                continue
            Jp = gf.nullspace(Jr)
            C2 = [mul[t[w]][v1[w]] for w in range(10)]
            C1 = [mul[t[w]][v2[w]] for w in range(10)]
            sysA, sysb = [], []
            for psi in Jp:
                for h in (H0, H1, H2):
                    sysA.append([mul[psi[w]][h[w]] for w in range(10)])
                    sysb.append(0)
                    sysA.append([mul[mul[psi[w]][A1[w]]][h[w]] for w in range(10)])
                    rhs = 0
                    for w in range(10):
                        rhs ^= mul[mul[psi[w]][C1[w]]][h[w]]
                    sysb.append(rhs)
                    sysA.append([mul[mul[psi[w]][A2[w]]][h[w]] for w in range(10)])
                    rhs = 0
                    for w in range(10):
                        rhs ^= mul[mul[psi[w]][C2[w]]][h[w]]
                    sysb.append(rhs)
            if gf.solve(sysA, sysb) is not None:
                b0_hits += 1
        print(f"      {name} Cor. 5a Omega-samples: dim(J|_Omega)={sorted(dimJ_cnt.items())}, b0_hits={b0_hits}")


def main():
    t0 = time.perf_counter()
    gf4 = GF2k(4, 0b111)
    gf8 = GF2k(8, 0b1011)
    gf16 = GF2k(16, 0b10011)
    gf64 = GF2k(64, 0b1000011)

    part1_theorem1_rk9(gf16)
    part2_theorem5_kerT(gf16, gf64)
    part3_theorem6_gf4(gf4)
    part4_combinatorial_narrowing()
    part5_trial6_exclusion(gf64)
    part6_probes_gf8_gf16(gf8, gf16)

    print(f"\nAll assertions passed. Total runtime: {time.perf_counter() - t0:.3f} s")


if __name__ == "__main__":
    main()
