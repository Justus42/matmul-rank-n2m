"""Dimension balance for pi' = 3, (u, d_Omega, q_Omega) = (0, 0, 1).

Own code, Python 3 standard library.  Pure arithmetic on the bounds of the
report (sections 3 and 4); it enumerates every split beta = beta_0 + beta_1
+ beta_2 = 22 and every admissible pattern of the collision values alpha.

Parameters (report section 1):
  dim E = 39, dim E_0 = 23, so the class space E/E_0 has dimension 16.
  Colour 0: hull defect d_0 = 2, new right directions t_0 <= 2, no
            invisible generator outside Y_0.
  Colour 1: d_1 = 1, collision P / Q, t_1 = 0, Z_R invisible.
  Colour 2: d_2 = 1, collision P / R, t_2 = 0, Z_Q invisible.
Class bound (Lemma K):   3 (beta_c + t_c) - beta_c + inv_c >= 16.
Normal price (alpha != 0 in colour c):   beta_c + d_c >= 11.
alpha = 0 in both colours 1 and 2 is excluded by f_1 = 1.
"""
import itertools

CLASS = 39 - 23
D = (2, 1, 1)
T = (2, 0, 0)
INV = (0, 1, 1)


def class_ok(b):
    return all(3 * (b[c] + T[c]) - b[c] + INV[c] >= CLASS for c in range(3))


def normal_ok(b, pattern):
    return all(b[c] + D[c] >= 11 for c in range(3) if pattern[c])


def main():
    patterns = [(0, 1, 0), (0, 0, 1), (0, 1, 1)]   # alpha != 0 in colour c
    lows = [min(x for x in range(30)
                if 3 * (x + T[c]) - x + INV[c] >= CLASS) for c in range(3)]
    print("smallest beta_c allowed by the class bound:", lows)
    only_class = [b for b in itertools.product(range(23), repeat=3)
                  if sum(b) == 22 and class_ok(b)]
    print("splits allowed by the class bound alone:", len(only_class))
    for b in only_class:
        print("  ", b)
    total = 0
    for pat in patterns:
        ok = [b for b in only_class if normal_ok(b, pat)]
        print("alpha != 0 in colours", [c for c in range(3) if pat[c]],
              "-> splits left:", len(ok))
        total += len(ok)
    print("TOTAL LEFT:", total)
    assert total == 0
    print("OK: no split survives")


if __name__ == "__main__":
    main()
