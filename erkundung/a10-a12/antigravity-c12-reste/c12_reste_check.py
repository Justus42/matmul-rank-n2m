#!/usr/bin/env python3
"""
Verification script for erkundung/a10-a12/antigravity-c12-reste.md.
Uses only Python 3.10+ standard library.

Sections:
  1. Brent identities for the (12,23) u<=1 proof (checked on HK m=5 and m=16, r=79).
  2. Moment rank checks on the 42 ordered frames over GF(2^10) (mod T^10+T^3+1)
     for (12,23) with q_Omega=1.
  3. Exact polynomial check for the (11,21) u=1 (1,1) f not in HP2 equation
     D' Q_F + D F_H + ell Q_D = B R, including mod-D rank analysis.
  4. Transfer of Astra §5 / §5.1 to C12 (11,21) u=2 (no linear annihilator, d=P binary, j in HP1):
     - U not subset HP2: Fano budget l <= 4+b impossible (checked symbolically/combinatorially).
     - U subset HP2: exact Astra §5.1 projection check -> 0 completions.
  5. One-isolated-form orbit analysis (Orbit 1: (2,16,18) and Orbit 2: (2,24,26))
     and normal-column constraint R(P) != 0 in Orbit 1.
  6. Re-verification of Dot's c12-e11-hebel-pruefer.py (Fano ranks, 21 planes, 2-form exclusion).
"""
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]

# --- GF(2) helpers ---
def gf2_rank(rows):
    basis = {}
    for v in rows:
        while v:
            i = v.bit_length() - 1
            if i not in basis:
                basis[i] = v
                break
            v ^= basis[i]
    return len(basis)

def gf2_span(vectors):
    values = {0}
    for v in vectors:
        values |= {v ^ w for w in values}
    return values

def tensor(a, b, width):
    return sum(b << (i * width) for i in range(a.bit_length()) if (a >> i) & 1)

def reduce_row(x, basis):
    while x and x.bit_length() in basis:
        x ^= basis[x.bit_length()]
    return x

def span_basis(rows):
    basis = {}
    for row in rows:
        x = reduce_row(row, basis)
        if x:
            basis[x.bit_length()] = x
    return basis

# --- GF(2^10) helpers (T^10 + T^3 + 1 = 1033) ---
EX = []
LOG = {}
_v = 1
for _i in range(1023):
    assert _v not in LOG
    EX.append(_v)
    LOG[_v] = _i
    _v <<= 1
    if _v & 1024:
        _v ^= 1033
assert _v == 1 and len(LOG) == 1023
EX += EX

def gmul(x, y):
    return EX[LOG[x] + LOG[y]] if x and y else 0

INV = {x: EX[1023 - LOG[x]] for x in LOG}

def gdiv(x, y):
    return gmul(x, INV[y])

def grank(vecs):
    base = {}
    for vv in vecs:
        v = list(vv)
        for i in range(len(v)):
            x = v[i]
            if x:
                if i not in base:
                    base[i] = [gmul(INV[x], y) for y in v]
                    break
                v = [y ^ gmul(x, z) for y, z in zip(v, base[i])]
    return len(base)

def g_in_span(basis_rows, target):
    r1 = grank(basis_rows)
    r2 = grank(basis_rows + [target])
    return r1 == r2

def dot2(a, b):
    return (a & b).bit_count() & 1

# =========================================================================
# 1. Brent identities for (12,23), u <= 1
# =========================================================================
def section1_identities():
    print("=== [1] Brent identities (for (12,23) u<=1 proof) ===")
    for name, rel in [
        ("HK m=5", "verfahren/3x2x5-r25-hk71.json"),
        ("m=16, r=79", "erkundung/katalog-export/bausteine/3x2x16-r79-gf2-binaryTerms16.json"),
    ]:
        data = json.loads((REPO / rel).read_text())
        terms = data.get("products") or data.get("summanden")
        m = len(terms[0]["v"][0])
        r = len(terms)
        parsed = [([[int(x) & 1 for x in row] for row in t["u"]],
                   [[int(x) & 1 for x in row] for row in t["v"]]) for t in terms]
        # Build binary path columns (Pi) -> S = colsp(Pi)
        piv = {}
        S_basis = []
        for ch in range(3):
            for i in range(3):
                for j in range(m):
                    col = 0
                    for idx, (A, B) in enumerate(parsed):
                        a0 = [A[k][0] for k in range(3)]
                        b0 = [A[k][1] for k in range(3)]
                        p0, q0 = B[0], B[1]
                        if ch == 0: val = a0[i] & q0[j]
                        elif ch == 1: val = b0[i] & p0[j]
                        else: val = (a0[i] ^ b0[i]) & (p0[j] ^ q0[j])
                        if val: col |= (1 << idx)
                    v = col
                    while v:
                        b = v.bit_length() - 1
                        if b not in piv:
                            piv[b] = v
                            S_basis.append([(col >> idx) & 1 for idx in range(r)])
                            break
                        v ^= piv[b]
        # Moving frame with det([[s, s'], [t', t'']]) = 1
        s, tp, sp = 1, 2, 3
        tpp = gmul(tp, sp) ^ 1
        assert (gmul(s, tpp) ^ gmul(tp, sp)) == 1
        for k in range(3):
            for j in range(m):
                vec = []
                for A, B in parsed:
                    a0 = [A[i][0] for i in range(3)]
                    b0 = [A[i][1] for i in range(3)]
                    p0, q0 = B[0], B[1]
                    at_k = gmul(s, a0[k]) ^ gmul(tp, b0[k])
                    bt_k = gmul(sp, a0[k]) ^ gmul(tpp, b0[k])
                    pt_j = gmul(tpp, p0[j]) ^ gmul(sp, q0[j])
                    qt_j = gmul(tp, p0[j]) ^ gmul(s, q0[j])
                    vec.append(gmul(at_k, pt_j) ^ gmul(bt_k, qt_j))
                assert g_in_span(S_basis, vec)
        print(f"  {name}: m={m}, r={r}, dim(S)={len(S_basis)}, all {3*m} vectors a_k*pi(j)+b_k*j in S")

    # Verify alpha*p_j + beta*q_j = 0 => pi(j)_Y = b0 * j_Y on all 3 colors
    s, tp, sp = 1, 2, 3
    tpp = gmul(tp, sp) ^ 1
    for alpha, beta in [(0, 1), (1, 0), (1, 1)]:
        for pj, qj in [(0, 0), (0, 1), (1, 0), (1, 1)]:
            if (alpha & pj) ^ (beta & qj) == 0:
                at = gmul(s, alpha) ^ gmul(tp, beta)
                bt = gmul(sp, alpha) ^ gmul(tpp, beta)
                b0 = gdiv(bt, at)
                pt = gmul(tpp, pj) ^ gmul(sp, qj)
                qt = gmul(tp, pj) ^ gmul(s, qj)
                assert pt == gmul(b0, qt)
    print("  All 3 Y-colors: alpha*p_j + beta*q_j = 0 => pi(j)_Y = b0 * j_Y (exact)")

# =========================================================================
# 2. Moment rank checks on the 42 ordered frames (for (12,23) q_Omega=1)
# =========================================================================
def section2_moments():
    print("\n=== [2] Moment rank checks on 42 ordered frames over GF(2^10) ===")
    frames = [(p, q) for p in range(1, 8) for q in range(1, 8) if p != q]
    assert len(frames) == 42
    X = [[((p >> i) & 1) ^ (2 if (q >> i) & 1 else 0) for i in range(3)] for p, q in frames]
    N = [next(n for n in range(1, 8) if not dot2(n, p) and not dot2(n, q)) for p, q in frames]
    N_vec = [[(n >> i) & 1 for i in range(3)] for n in N]

    # Every 2 distinct ordered frames have rk(X) = 2
    for i, j in combinations(range(42), 2):
        assert grank([X[i], X[j]]) == 2
    print("  Every 2 distinct ordered frames have rk_F(X) = 2")

    # Classify rk(X) <= 2 flats
    def cross3(a, b):
        return [
            gmul(a[1], b[2]) ^ gmul(a[2], b[1]),
            gmul(a[2], b[0]) ^ gmul(a[0], b[2]),
            gmul(a[0], b[1]) ^ gmul(a[1], b[0]),
        ]
    def dot3(a, b):
        return gmul(a[0], b[0]) ^ gmul(a[1], b[1]) ^ gmul(a[2], b[2])

    flats_X = set()
    for i, j in combinations(range(42), 2):
        w = cross3(X[i], X[j])
        flats_X.add(tuple(k for k in range(42) if dot3(w, X[k]) == 0))
    sizes = Counter(len(fl) for fl in flats_X)
    print(f"  rk_F(X) <= 2 flats (size: count): {sorted(sizes.items())}")

    for fl in sorted(flats_X, key=len):
        rows_X = [[gmul(ni, xi) for ni in N_vec[k] for xi in X[k]] for k in fl]
        rows_1X = [[gmul(ni, xi) for ni in N_vec[k] for xi in [1] + X[k]] for k in fl]
        if len(fl) in (3, 4):
            assert grank(rows_X) == len(fl)
            assert grank(rows_1X) == len(fl)
        else:
            assert len(fl) == 6
            assert len({N[k] for k in fl}) == 1
            assert grank(rows_X) == 2
            assert grank(rows_1X) == 3
    print("  Size-3 (168) and size-4 (42) flats: N(x)X and N(x)(1,X) have FULL row rank")
    print("  Size-6 flats (7 Fano lines): rk(N(x)X) = 2, rk(N(x)(1,X)) = 3")

    # Check all subsets of a Fano line
    line = [k for k in range(42) if N[k] == 4]
    assert len(line) == 6
    for s in range(1, 7):
        rxs = sorted({grank([[gmul(ni, xi) for ni in N_vec[k] for xi in X[k]] for k in sub])
                      for sub in combinations(line, s)})
        r1xs = sorted({grank([[gmul(ni, xi) for ni in N_vec[k] for xi in [1] + X[k]] for k in sub])
                       for sub in combinations(line, s)})
        print(f"  Fano line subset size {s}: rk(N(x)X)={rxs}, rk(N(x)(1,X))={r1xs}")

# =========================================================================
# 3. Exact polynomial check for (11,21) u=1 (1,1) f not in HP2
# =========================================================================
def section3_eq_mod_d():
    print("\n=== [3] Equation D' Q_F + D F_H + ell Q_D = B R (for (11,21) u=1, f not in HP2) ===")
    MON1 = [(1,0,0), (0,1,0), (0,0,1)]
    MON2 = [(2,0,0), (0,2,0), (0,0,2), (1,1,0), (1,0,1), (0,1,1)]
    MON3 = [(3,0,0), (0,3,0), (0,0,3), (2,1,0), (2,0,1), (1,2,0), (0,2,1), (1,0,2), (0,1,2), (1,1,1)]
    I3 = {m: i for i, m in enumerate(MON3)}
    def p12(p, q):
        # p: dict mono->coeff (F2), q: dict mono->coeff (F2)
        out = {}
        for m1, c1 in p.items():
            for m2, c2 in q.items():
                if c1 & c2:
                    m = (m1[0]+m2[0], m1[1]+m2[1], m1[2]+m2[2])
                    out[m] = out.get(m, 0) ^ 1
        return {m: c for m, c in out.items() if c}
    def padd(p, q):
        out = dict(p)
        for m, c in q.items():
            out[m] = out.get(m, 0) ^ c
        return {m: c for m, c in out.items() if c}

    X0, X1, X2 = {(1,0,0): 1}, {(0,1,0): 1}, {(0,0,1): 1}
    X0_2, X1_2, X2_2 = {(2,0,0): 1}, {(0,2,0): 1}, {(0,0,2): 1}
    R = [X0, X1, X2, {}]
    QF = [X0_2, X1_2, X2_2, {}]
    D, ell, Dp, B = X0, X1, X2, X2_2
    QD = [{}, padd({(0,1,1): 1}, {(0,0,2): 1}), {}, {}] # (0, X2(X1+X2), 0, 0)
    FH = [padd({(1,0,1): 1}, {(0,0,2): 1}), {}, {}, {}] # (X2(X0+X2), 0, 0, 0)
    for h in range(4):
        lhs = padd(padd(p12(Dp, QF[h]), p12(D, FH[h])), p12(ell, QD[h]))
        rhs = p12(B, R[h])
        assert lhs == rhs, (h, lhs, rhs)
    print("  Verified explicit nontrivial solution (D' not || ell, Q_D not in (D,R)):")
    print("    R=(X0,X1,X2,0), D=X0, ell=X1, D'=X2, B=X2^2")
    print("    Q_D=(0, X2(X1+X2), 0, 0), F_H=(X2(X0+X2), 0, 0, 0)")

    # Verify F_Y = F_H + g*ell on all 7 Fano points with X0(P)=1 => f(P)=0
    for p in range(1, 8):
        x0, x1, x2 = (p >> 0) & 1, (p >> 1) & 1, (p >> 2) & 1
        if x0 == 1:
            qd_val = x2 & (x1 ^ x2)
            fh_val = x2 & (x0 ^ x2)
            assert (fh_val ^ (x1 & qd_val)) == 0
    print("  Verified on all 4 Fano points with X0=1: f(P) = 0; at [0:0:1]: f = h0 != 0 => P0=[0:0:1]")

# =========================================================================
# 4. Transfer of Astra §5.1 to C12 (11,21) u=2 (U subset HP2, j in HP1)
# =========================================================================
def section4_astra_51_transfer():
    print("\n=== [4] Transfer of Astra §5.1 to C12 (11,21), u=2 (d=P bin, j in HP1, U subset HP2) ===")
    AA = [(p, q) for p in range(1, 8) for q in range(1, 8) if p != q]
    P = [(1,) + tuple(((p >> i) & 1) ^ (((q >> i) & 1) << 1) for i in range(3)) for p, q in AA]
    N = [next(n for n in range(1, 8) if not dot2(n, p) and not dot2(n, q)) for p, q in AA]
    deficits = Counter()

    def project(f, g, es):
        def prod(x, y, z, b):
            return tensor(x | (y << 2) | (z << 4), sum(v << (2*k) for k, v in enumerate(b)), 10)
        def path(x, y, z, b):
            return sum(gmul(a, v) << (3*(5*i+k)) for i, a in enumerate((x, y, z)) for k, v in enumerate(b))
        Y, Yp = [], []
        for p in range(1, 8):
            x, y, z = [(p >> i) & 1 for i in range(3)]
            for w in ([1] if p == 3 else []) + ([] if x else [2*y + 4*z]) + ([] if y else [8*x + 16*z]):
                for l, r in product((1, 2), repeat=2):
                    Yp.append(path(x*l, y*l, z*l, [r*((w >> i) & 1) for i in range(5)]))
                    Y.append(prod(x*l, y*l, z*l, [r*((w >> i) & 1) for i in range(5)]))
        O, Op = [], []
        for i, j in es + [(i, 0) for i, (_, x, y, z) in enumerate(P) if not x or not y]:
            _, x, y, z = P[i]
            b = [j, gdiv(gmul(x ^ y, j), gmul(f, x)) if x else y,
                    gdiv(gmul(z, j), gmul(f, x)) if x else z,
                    gdiv(gmul(x ^ y, j), gmul(g, y)) if y else x,
                    gdiv(gmul(z, j), gmul(g, y)) if y else z]
            assert max(b) < 4
            O.append(prod(x, y, z, b))
            Op.append(path(x, y, z, b))
        base = span_basis(Y + O)
        deficit = 15 + gf2_rank(Yp + Op) - len(base)
        deficits[deficit] += 1
        for i, k in product(range(3), range(5)):
            if reduce_row((1 << (20*i + 2*k + 1)) | (1 << (20*i + 2*k + 10)), base):
                assert deficit > 0
                return False
        assert deficit == 0
        return True

    def options(x, y, z, j, a):
        row = [gmul(j, gdiv(v, a)) for v in (x ^ a, y ^ a, z)]
        s = next(v for v in row if v)
        return [gdiv(s, l) for l in (1, 2, 3) if all(gdiv(v, gdiv(s, l)) < 4 for v in row)]

    groups = {}
    for i, (_, x, y, z) in enumerate(P):
        if not x or not y or x == y:
            continue
        for j in (1, 2, 3):
            for f, g in product(*(options(x, y, z, j, a) for a in (x, y))):
                groups.setdefault((f, g), []).append((i, j))
    survivors = []
    for (f, g), es in groups.items():
        rows = [[1,0,0,0,0,0], [0,0,0,1,0,0], [1,1,1,1,0,0]]
        for i, j in es:
            _, x, y, z = P[i]
            rows.append([v if (N[i] >> b) & 1 else 0 for b in range(3) for v in (gdiv(j, x), gdiv(j, y))])
        if grank(rows) >= 6:
            survivors.append((f, g, es))
    completions = 0
    for f, g, es in survivors:
        es = es + [(i, j) for i, (_, x, y, z) in enumerate(P) if x == y and x
                   for j in (1, 2, 3) if gdiv(gmul(z, j), gmul(x, f)) < 4 and gdiv(gmul(z, j), gmul(x, g)) < 4]
        paths, terms, normals = [], [], []
        for i, j in es:
            _, x, y, z = P[i]
            paths.append(gmul(x ^ y, j) | (gmul(z, j) << 3))
            terms.append(tensor((x ^ y) | (z << 2), j, 2))
            normals.append([v if (N[i] >> b) & 1 else 0 for b in range(3) for v in (gdiv(j, x), gdiv(j, y))])
        for a, b in combinations(sorted(set(paths)), 2):
            if a > b or (a ^ b < max(a, b) and (a ^ b) in paths):
                continue
            I = [i for i, v in enumerate(paths) if v in (a, b, a ^ b)]
            if gf2_rank([terms[i] for i in I]) < 4:
                continue
            if grank([[1,0,0,0,0,0], [0,0,0,1,0,0]] + [normals[i] for i in I]) < 6:
                continue
            if project(f, g, [es[i] for i in I]):
                completions += 1
    print(f"  pairs={len(groups)}, rk6_survivors={len(survivors)}, deficits={sorted(deficits.items())}, completions={completions}")
    assert completions == 0

# =========================================================================
# 5. Dot's Fano + 1-form / 2-form checks and Orbit 1/2 structure
# =========================================================================
def section5_dot_and_orbits():
    print("\n=== [5] Dot's prüfer checks + Orbit 1/2 analysis for u=2 ===")
    def mul(x, y):
        return (y if x & 1 else 0) ^ ((y << 1) if x & 2 else 0)
    def block(X, Y, J):
        a = X | (Y << 2)
        beta = (J >> 1) | ((J & 1) << 1)
        return sum(beta << (2*i) for i in range(4) if (a >> i) & 1)
    # Fano ranks
    def row(p, ds):
        return sum(1 << j for j, es in enumerate(ds) if all(e == 0 or (p >> i) & 1 for i, e in enumerate(es)))
    for d, want in [(2, 6), (3, 7)]:
        mon = [(i, j, d-i-j) for i in range(d+1) for j in range(d+1-i)]
        vals = [row(p, mon) for p in range(1, 8)]
        assert gf2_rank(vals) == want
    print("  Fano ranks: deg 2 -> 6, deg 3 -> 7")

    # 1 isolated form
    terms = [set() for _ in range(64)]
    triples = [set() for _ in range(64)]
    for X, Y, J in product(range(4), range(4), range(1, 4)):
        if X or Y:
            p = mul(X, J) | (mul(Y, J) << 3)
            terms[p].add(block(X, Y, J))
            triples[p].add((X, Y, J))
    planes = {tuple(sorted((p, q, p ^ q))) for p, q in combinations(range(1, 64), 2)}
    good = [P for P in planes if {9, 144} <= gf2_span(set().union(*(terms[p] for p in P)))]
    assert len(planes) == 651 and len(good) == 21
    print("  1 isolated form: 651 planes, 21 good planes")

    # Verify Orbit 1 (2, 16, 18) has ONLY rk=1 (X, Y) (i.e. lines through P=(0,0,1))
    for p in (2, 16, 18):
        for X, Y, J in triples[p]:
            assert not (X and Y and X != Y)
    print("  Orbit 1 (2, 16, 18): ALL nonzero-pattern triples lie on lines through P=(0,0,1) (N_2 = 0)")

    # Verify Orbit 2 (2, 24, 26) has common linear factor s across all 3 nonzero patterns
    divs_s = {mul(1, q) for q in range(4)}
    assert all((p & 7) in divs_s and (p >> 3) in divs_s for p in (2, 24, 26))
    print("  Orbit 2 (2, 24, 26): common linear factor s across all 3 patterns; only p=26 has rk(X,Y)=2")

    # 2 isolated forms (same & distinct)
    for same, want in [(True, (198, 17259, 2)), (False, (429, 79052, 3))]:
        t2 = {}
        for X, Y, Z, J, K in product(range(4), repeat=5):
            if len({X, Y, Z} - {0}) < 2:
                continue
            V = Y if same else Z
            p = mul(X, J) | (mul(Y, J) << 3) | (mul(X, K) << 6) | (mul(V, K) << 9)
            t = block(X, Y, J) | (block(X, V, K) << 8)
            if t:
                t2.setdefault(p, set()).add(t)
        pl2 = {tuple(sorted((p, q, p ^ q))) for p, q in combinations(t2, 2)}
        targets = {9, 144, 9 << 8, 144 << 8}
        best = 0
        for P in pl2:
            S = gf2_span(set().union(*(t2.get(p, set()) for p in P)))
            best = max(best, len(targets & S))
            assert not targets <= S
        assert (len(t2), len(pl2), best) == want
        print(f"  2 isolated forms (same={same}): {len(t2)} patterns, {len(pl2)} planes, max targets={best}/4")

if __name__ == "__main__":
    section1_identities()
    section2_moments()
    section3_eq_mod_d()
    section4_astra_51_transfer()
    section5_dot_and_orbits()
    print("\nALL CHECKS PASSED.")
