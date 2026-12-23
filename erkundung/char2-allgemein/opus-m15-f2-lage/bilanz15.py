"""Arithmetic transfer probes for m = 15 (pair count, 13.3 closing balances,
K3, S24, Lemma S), run at m = 13 and 14 first as controls against the numbers
in opus-m14-f2-lage.md (bilanz.py there) and its Gegenlesung (K6: the margin
of the pi' = 5 balance at m = 13 is two).  The formulas are those of
opus-m14-f2-lage/bilanz.py, here written for general m.  Integer arithmetic
only; standard library.
"""
from itertools import product

EXACT = {1: 6, 2: 11}
for k in range(3, 11):
    EXACT[k] = 5 * k
WEAK = {11: 54, 12: 59, 13: 64, 14: 69}   # B-040 / B-043
HYP = {11: 55, 12: 60, 13: 65, 14: 70}    # exact binary values


def pair_bound(m, d, u, dO, q):
    r = 5 * m - 1
    dimV = r - 3 * m
    rhoJ = 3 * m - dimV
    dimC = 3 * m + d
    y = r - (rhoJ + u + dO + q)
    cy = dimC - rhoJ - u - dO
    beta = 2 * y - 3 * cy
    return beta, dimV - beta


def pair_table(m, n, d, kH_max, name):
    print(f"-- pair count, {name}: m = {m}, n = {n}, basis with d = {d} --")
    rows = []
    for u, dO, q in product(range(0, 6), range(0, d + 1), range(0, d + 1)):
        if u > d + q or u < 3 * n - kH_max:
            continue
        b, p = pair_bound(m, d, u, dO, q)
        rows.append((u, dO, q, b, p))
        print(f"   u={u} d_O={dO} q={q}: beta >= {b}, pi' <= {p}")
    print(f"   max pi' = {max(x[4] for x in rows)}")


def balance_001(m):
    dimV = 2 * m - 1
    beta = dimV - 3
    quot = 3 * m - (beta + 1)
    b0 = -(-(quot - 6) // 2)
    b12 = -(-(quot - 1) // 2)
    normal = 11 - 1
    need = b0 + b12 + normal
    print(f"   m={m}: (0,0,1) balance: need {need}, have beta = {beta},"
          f" margin {need - beta}")
    return need - beta


def balance_pi5(m):
    hull = 2 * m
    need = 11 + 11 + 6
    print(f"   m={m}: pi'=5 normal price: need {need}, hull {hull}, margin {need - hull}")
    return need - hull


def balance_k3(m):
    for j in (1, 2):
        k = m - j
        bound = 3 * k + 2 * m - 4
        low = WEAK.get(k, EXACT.get(k))
        hyp = HYP.get(k, EXACT.get(k))
        print(f"   m={m}, K3 with j={j}: projected span <= {bound};"
              f" B-040 gives R({k}) >= {low}: {'contradiction' if bound < low else 'none'};"
              f" exact {hyp}: {'contradiction' if bound < hyp else 'none'}")


def s24(m, n):
    dimV = 2 * m - 1
    print(f"   m={m}, n={n}: dim V = {dimV}, 6n = {6*n}, ker F >= {max(0, dimV - 6*n)};"
          f" E: {m} -> {3*n}: ker E >= {max(0, m - 3*n)}, coker >= {max(0, 3*n - m)}")


def main():
    print("== control ==")
    assert pair_bound(13, 1, 0, 0, 0) == (22, 3)
    assert pair_bound(14, 1, 0, 0, 0) == (24, 3)
    assert balance_001(13) == 1 and balance_001(14) == 0
    assert balance_pi5(13) == 2 and balance_pi5(14) == 0
    print("   m = 13, 14 reproduced (margins 1/0 and 2/0)")
    print("\n== pair counts at m = 15 ==")
    b, p = pair_bound(15, 1, 0, 0, 0)
    print(f"   general, d = 1: beta >= {b} + u + d_O - 2q, pi' <= {p} + 2q - u - d_O")
    pair_table(15, 4, 1, 12, "15.3")
    pair_table(15, 5, 1, 15, "15.9 (basis d = 1)")
    pair_table(15, 5, 2, 15, "15.10 (basis d = 2)")
    print("\n== 13.3 closing balances at m = 15 ==")
    balance_001(15)
    balance_pi5(15)
    print("\n== K3 ==")
    for m in (13, 14, 15):
        balance_k3(m)
    print("\n== S24 / E ==")
    s24(15, 4)
    s24(15, 5)


if __name__ == "__main__":
    main()
