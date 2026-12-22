"""Arithmetic probes for the transfer of the 13.3 tools to m = 14.

Every block is run at m = 13 first, as a control against the numbers in the
13.3 reports, and then at m = 14.  Only integer arithmetic; the inputs are the
formulas quoted in the report (Teil 1, sections 4 and 5).  Python 3 standard
library only.
"""
from itertools import product

EXACT = {1: 6, 2: 11}          # R_F2(<3,2,k>) for k = 1, 2
for k in range(3, 11):
    EXACT[k] = 5 * k            # k <= 10: Lean-E (k <= 9 also B-0xx), see report
WEAK = {11: 54, 12: 59, 13: 64}  # Yang / B-040 lower bounds over every field
HYP = {11: 55, 12: 60, 13: 65}   # exact values that would be needed


def fj_table(m):
    r = 5 * m - 1
    print(f"-- Lemma S at m = {m}, r = {r}: f_j <= r - 3j - R(m - j) --")
    for j in range(1, m + 1):
        k = m - j
        if k == 0:
            print(f"   j={j:2d}: f = dim V = {r - 3*m}")
            continue
        if k in EXACT:
            print(f"   j={j:2d}: R({k}) = {EXACT[k]} -> f_j <= {r - 3*j - EXACT[k]}")
        else:
            print(f"   j={j:2d}: R({k}) = {HYP[k]} -> f_j <= {r - 3*j - HYP[k]};"
                  f" with {WEAK[k]} only f_j <= {r - 3*j - WEAK[k]}")


def pair_bound(m, d, u, dO, q):
    """SK 2.1 in general form: beta >= 2y - 3 dim C_Y, with
    y = r - |Omega|, |Omega| = rho_J + u + d_Omega + q, dim C_Y = dim C - rho_J - u - d_Omega
    (g = 0).  Returns (beta_min, pi'_max)."""
    r = 5 * m - 1
    dimV = r - 3 * m
    dimS = dimV            # g = 0
    rhoJ = 3 * m - dimS
    dimC = 3 * m + d
    y = r - (rhoJ + u + dO + q)
    cy = dimC - rhoJ - u - dO
    beta = 2 * y - 3 * cy
    return beta, dimV - beta


def pair_table(m, n, d, kH_max):
    print(f"-- pair count at m = {m}, n = {n}, basis with d = {d} --")
    seen = []
    for u, dO, q in product(range(0, 5), range(0, d + 1), range(0, d + 1)):
        # constraints: q <= g + d, d_Omega <= d, u <= d + q (g = 0, RP (14)),
        # Lemma D: u >= 3n - k_H with k_H <= min(m, 3n)
        if u > d + q or u < 3 * n - kH_max:
            continue
        b, p = pair_bound(m, d, u, dO, q)
        # y >= 2 beta in a pair basis gives u + d_Omega + q <= 2 pi'
        seen.append((u, dO, q, b, p))
    for u, dO, q, b, p in seen:
        print(f"   u={u} d_O={dO} q={q}: beta >= {b}, pi' <= {p},"
              f" k_H >= {max(3*n - u, n + 3)}")
    print(f"   max pi' = {max(s[4] for s in seen)}")


def balance_001(m):
    """Opus' colour balance for pi' = 3, branch (0,0,1), with the numbers of m."""
    dimV = 2 * m - 1
    beta = dimV - 3
    quot = 3 * m - (beta + 1)            # dim E / E_0
    b0 = -(-(quot - 6) // 2)             # 16 <= 2 beta_0 + 6 at m = 13
    b12 = -(-(quot - 1) // 2)            # 16 <= 2 beta_c + 1
    normal = 11 - 1                      # dim D_c* = beta_c* + 1 >= 11
    splits = [(x, y, z) for x in range(beta + 1) for y in range(beta + 1)
              for z in [beta - x - y] if z >= 0 and x >= b0 and y >= b12 and z >= b12
              and (y >= normal or z >= normal)]
    print(f"   m={m}: beta={beta}, dim E/E0={quot}, beta_0>={b0}, beta_1,2>={b12},"
          f" normal price beta_c*>={normal}: need {b0 + b12 + normal}, have {beta};"
          f" admissible splits {splits}")
    return splits


def balance_pi5(m):
    dimV = 2 * m - 1
    hull = dimV + 1                      # theta = 1
    need = 11 + 11 + 6
    print(f"   m={m}: pi'=5 normal price needs {need}, hull dimension {hull}:"
          f" {'contradiction' if need > hull else 'no contradiction'}")


def balance_k3(m):
    dimV = 2 * m - 1
    beta = dimV - 3
    hull = beta + 2 + 1 + 1
    vbar = hull - 2 - 2
    for j, label in ((1, "both alpha=0 vectors on one line"),
                     (2, "alpha=0 vectors on two lines of a plane kernel")):
        k = m - j
        rbar = 3 * k + vbar
        low = WEAK.get(k, EXACT.get(k))
        print(f"   m={m}, j={j} ({label}): dim Rbar <= {rbar}, lower bound R({k}) >= {low}:"
              f" {'contradiction' if rbar < low else 'no contradiction'}")


def s24(m, n):
    dimV = 2 * m - 1
    target = 6 * n
    print(f"   m={m}, n={n}: F: V -> Sym^2(A) (x) M, dim V = {dimV}, dim target = {target};"
          f" rank F <= {min(dimV, target)} -> dim ker F >= {max(0, dimV - target)};"
          f" E: X -> A (x) M, {m} -> {3*n}: dim ker E >= {max(0, m - 3*n)},"
          f" codim im E >= {max(0, 3*n - m)}")


def main():
    print("== D. Lemma S cut bounds ==")
    fj_table(13)
    fj_table(14)
    print("\n== E. Pair count (SK 2.1, general form) ==")
    b, p = pair_bound(13, 1, 0, 0, 0)
    assert (b, p) == (22, 3), (b, p)          # SK: beta >= 22 + u + d_O - 2q
    assert pair_bound(13, 1, 0, 0, 1) == (20, 5)
    print("   control m=13, d=1: beta >= 22 + u + d_O - 2q reproduced")
    pair_table(14, 4, 1, 12)     # 14.3
    pair_table(14, 5, 1, 14)     # 14.7 basis
    pair_table(14, 5, 2, 14)     # 14.8 basis
    print("\n== F. Margins of the 13.3 balance arguments ==")
    print(" (0,0,1) colour balance (Lemma K + normal price 11):")
    assert balance_001(13) == []
    s = balance_001(14)
    assert s and all(sum(x) == 24 for x in s)
    print(" pi' = 5 normal price (D3 3.3):")
    balance_pi5(13)
    balance_pi5(14)
    print(" K3 (both collision colours with alpha = 0):")
    balance_k3(13)
    balance_k3(14)
    print(" S24 (summed rank map F):")
    s24(13, 4)
    s24(14, 4)
    s24(14, 5)


if __name__ == "__main__":
    main()
