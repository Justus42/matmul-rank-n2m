"""Checks for opus-theta-zwei-allgemein.md (local identities over GF(256)).

Section 1: Keilvektor lemma. For every z in GF(256) minus {0,1}, lambda=(1+z, z+z^2, z)
and every ordered pair of independent Fano points (p,q) the solution space of
  sum_c lambda_c l_c ^ E(rho_c) = 0   (unknowns E(x), E(y) in F^3)
has dimension 4 and equals {(N/l0 + p nu, N/l1 + q nu)}.
Section 2: exact contraction (Satz KM) on a basis of every solution space,
for all seven binary forms f, for Omega and all Y shapes, plus the point form
of the defect.  Section 3: deliberately falsified variant (weights swapped),
which must fail.  Standard library only.
"""
# ---------- GF(256) ----------
EXP = [0] * 512
LOG = [0] * 256


def _xt(a):
    a <<= 1
    if a & 0x100:
        a ^= 0x11B
    return a
# generator 3 (x+1) is primitive for the AES polynomial 0x11B
v = 1
for i in range(255):
    EXP[i] = v
    LOG[v] = i
    v = _xt(v) ^ v
for i in range(255, 512):
    EXP[i] = EXP[i - 255]
assert len(set(EXP[:255])) == 255


def mul(a, b):
    if a == 0 or b == 0:
        return 0
    return EXP[LOG[a] + LOG[b]]


def inv(a):
    assert a
    return EXP[255 - LOG[a]]


def vadd(u, w):
    return tuple(x ^ y for x, y in zip(u, w))


def vsc(c, u):
    return tuple(mul(c, x) for x in u)


def cross(u, w):  # a ^ b in Lambda^2 F^3, identified with F^3 (char 2)
    return (mul(u[1], w[2]) ^ mul(u[2], w[1]),
            mul(u[2], w[0]) ^ mul(u[0], w[2]),
            mul(u[0], w[1]) ^ mul(u[1], w[0]))


def pt(n):  # Fano point 1..7 as binary vector in F^3
    return tuple((n >> i) & 1 for i in range(3))


def fval(f, u):  # binary form f (bitmask) applied to F-vector
    r = 0
    for i in range(3):
        if (f >> i) & 1:
            r ^= u[i]
    return r


def kernel(rows, n):
    """Basis of the right kernel of a matrix over GF(256) (rows: lists of length n)."""
    rows = [list(r) for r in rows]
    piv = []
    r = 0
    for c in range(n):
        k = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        iv = inv(rows[r][c])
        rows[r] = [mul(iv, x) for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                fac = rows[i][c]
                rows[i] = [x ^ mul(fac, y) for x, y in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fc in free:
        vec = [0] * n
        vec[fc] = 1
        for i, pc in enumerate(piv):
            vec[pc] = rows[i][fc]
        basis.append(vec)
    return basis


def rank(vecs, n):
    """Rank of a list of vectors of length n."""
    if not vecs:
        return 0
    return len(vecs) - len(kernel([list(col) for col in zip(*vecs)], len(vecs)))


def keil_rows(ls, lam):
    """Linear map (ex, ey) -> sum_c lam_c l_c ^ E(rho_c), rho = (x, y, x+y)."""
    rows = []
    for k in range(3):  # output coordinate
        row = []
        for j in range(6):  # unknown: ex0..2, ey0..2
            e = [0] * 6
            e[j] = 1
            ex, ey = tuple(e[:3]), tuple(e[3:])
            er = (ex, ey, vadd(ex, ey))
            s = (0, 0, 0)
            for c in range(3):
                s = vadd(s, vsc(lam[c], cross(ls[c], er[c])))
            row.append(s[k])
        rows.append(row)
    return rows


def contraction_defect(f, p, q, ex, ey, lam, weight):
    """Z - f(p) E(y) - i_f(W_1)/lam_0 - weight*N  (Omega) ; returns vector."""
    Z = vsc(fval(f, ex), q)
    W1part = vsc(mul(lam[1], inv(lam[0])), vadd(vsc(fval(f, q), ey), vsc(fval(f, ey), q)))
    return vadd(vadd(Z, vsc(fval(f, p), ey)), W1part)


def main():
    zs = [z for z in range(2, 256)]
    stats = {"omega_spaces": 0, "omega_dim4": 0, "km_ok": 0, "km_bad": 0,
             "point_ok": 0, "point_bad": 0, "fake_bad": 0, "fake_ok": 0,
             "y_ok": 0, "y_bad": 0}
    for z in zs:
        lam = (1 ^ z, z ^ mul(z, z), z)
        assert inv(lam[0]) ^ inv(lam[1]) ^ inv(lam[2]) == 0
        for a in range(1, 8):
            for b in range(1, 8):
                if a == b:
                    continue
                p, q = pt(a), pt(b)
                ls = (p, q, vadd(p, q))
                K = kernel(keil_rows(ls, lam), 6)
                stats["omega_spaces"] += 1
                if len(K) == 4:
                    stats["omega_dim4"] += 1
                # parametrisation (N, nu) -> (ex, ey); must be injective and land in K
                par = []
                for j in range(4):
                    N = tuple(1 if i == j else 0 for i in range(3)) if j < 3 else (0, 0, 0)
                    nu = 1 if j == 3 else 0
                    ex = vadd(vsc(inv(lam[0]), N), vsc(nu, p))
                    ey = vadd(vsc(inv(lam[1]), N), vsc(nu, q))
                    par.append((N, nu, ex, ey))
                M = [list(ex) + list(ey) for N, nu, ex, ey in par]
                assert rank(M, 6) == 4
                assert rank(M + [list(k) for k in K], 6) == len(K)
                for N, nu, ex, ey in par:
                    er = (ex, ey, vadd(ex, ey))
                    for c in range(3):  # W_c = l_c ^ N
                        assert vsc(lam[c], cross(ls[c], er[c])) == cross(ls[c], N)
                    for f in range(1, 8):
                        w_true = mul(fval(f, p), inv(lam[1])) ^ mul(fval(f, q), inv(lam[0]))
                        w_fake = mul(fval(f, q), inv(lam[1])) ^ mul(fval(f, p), inv(lam[0]))
                        d = contraction_defect(f, p, q, ex, ey, lam, w_true)
                        if d == vsc(w_true, N):
                            stats["km_ok"] += 1
                        else:
                            stats["km_bad"] += 1
                        if d == vsc(w_fake, N):
                            stats["fake_ok"] += 1
                        else:
                            stats["fake_bad"] += 1
                        # point form: unique colour c with f(l_c)=0 unless plane = ker f
                        zero = [c for c in range(3) if fval(f, ls[c]) == 0]
                        if len(zero) == 3:
                            good = (w_true == 0)
                        else:
                            c = zero[0]
                            good = (len(zero) == 1 and w_true == inv(lam[c]) and
                                    vsc(inv(lam[c]), N) == vadd(er[c], vsc(nu, ls[c])))
                        stats["point_ok" if good else "point_bad"] += 1
        # Y shapes: (P,P), (0,Q), (P,0)
        for a in range(1, 8):
            for shape in ("pp", "0q", "p0"):
                P = pt(a)
                if shape == "pp":
                    p, q = P, P
                elif shape == "0q":
                    p, q = (0, 0, 0), P
                else:
                    p, q = P, (0, 0, 0)
                ls = (p, q, vadd(p, q))
                K = kernel(keil_rows(ls, lam), 6)
                for k in K:
                    ex, ey = tuple(k[:3]), tuple(k[3:])
                    for f in range(1, 8):
                        d = contraction_defect(f, p, q, ex, ey, lam, 0)
                        # expected: Z - i_f(W_1)/lam_0 = f(P) E(x) for pp and 0q, 0 for p0
                        # contraction_defect adds f(p)E(y); remove it again
                        d = vadd(d, vsc(fval(f, p), ey))
                        if shape in ("pp", "0q"):
                            exp = vsc(fval(f, P), ex)
                        else:
                            exp = (0, 0, 0)
                        stats["y_ok" if d == exp else "y_bad"] += 1
    for k in sorted(stats):
        print("km", k, stats[k])
    ok = (stats["omega_dim4"] == stats["omega_spaces"] and stats["km_bad"] == 0 and
          stats["point_bad"] == 0 and stats["y_bad"] == 0 and stats["fake_bad"] > 0)
    print("km section result", "PASS" if ok else "FAIL")
    print("km falsified variant detected", "YES" if stats["fake_bad"] > 0 else "NO")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
