"""Aufzählung der ganzzahligen Profile an der vorgegebenen Länge."""

from itertools import product


def profile(m, r):
    x = 5 * r - 24 * m  # hx
    if not 2 <= x <= 6:  # hxRange
        return

    # DIM1 und Nichtnegativität beschränken v, g, d und e.
    for v, g, d, e in product(
        range(x + 1), range(x + 1), range(x // 2 + 1), range(x // 2 + 1)
    ):
        h_star = x - v - g - 2 * d - 2 * e  # DIM1
        if h_star < 0:
            continue

        n, rest = divmod(3 * m - 3 * x + 5 * (g + d + e), 5)  # DIM3
        s = n - v  # hvDim
        if rest != 0 or n < 0 or s < 0:
            continue
        if 5 * s > 12 * g + 24 * d + h_star:  # hKernel
            continue
        if s > 0 and v < 2:  # hK39a
            continue
        if s >= 2 and v < 3:  # hK39b
            continue
        if d == 0 and 6 * n > r - 3 * m - g:  # hK52
            continue

        yield v, g, d, e, h_star, n, s


def main():
    print("Tupelreihenfolge (v, g, d, e, h*, n, s)")
    for m in range(7, 17):
        r = (24 * m + 6) // 5
        print(f"m={m}, r={r}, k={r - 3 * m}, x={5 * r - 24 * m}")
        print(list(profile(m, r)))


if __name__ == "__main__":
    main()
