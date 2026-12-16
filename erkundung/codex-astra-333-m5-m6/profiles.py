"""Enumerate the numerical constraints before and after the two arguments.

Outside the stages, unverified, no status. Run with Python 3, no dependencies.
"""
from math import comb


def profiles(m):
    # e = 1. Bil, Z2 and Bu bound g and sigma.
    for h in range(2 * m + 1):
        for ell in range(m + 2):
            g = 2 * h - ell
            if not 0 <= g <= 4:
                continue
            s = 2 * m - h
            # AS gives C_3 = 0 for both sizes. K gives dim C_3 >= s - 3g.
            assert comb(6, 2) > 2 * m
            if g <= 2 and s > 3 * g:
                continue
            for sigma in range(m - 2 + h, m + ell // 2 + 1):
                t = 2 * m + ell - 2 * sigma
                if t <= 1 and sigma < m + 2:  # Z
                    continue
                if g >= 3 and 3 * m - sigma > 8 * t + m // 3:  # A and B
                    continue
                yield m, g, h, ell, s, sigma, t


def exclusion(m, g, h, ell, s, sigma, t):
    if g == 2 and s - 2 * g >= 2 and comb(5, 2) == 2 * m:
        return "dim C_2 <= 1"
    if g == 3 and t == 1 and 3 * m - sigma > max(3 + m // 3, m + 2):
        return "projected rows"
    return None


if __name__ == "__main__":
    rows = list(profiles(5)) + list(profiles(6))
    print("m g h ell s sigma t | exclusion")
    for row in rows:
        print(*row, "|", exclusion(*row))
    assert len(rows) == 5 and all(exclusion(*row) for row in rows)
