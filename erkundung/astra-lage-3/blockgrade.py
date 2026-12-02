"""Brent-Produkte und Koeffizientenmatrizen über F_2. Vektoren als Bitmengen."""

from itertools import combinations
import signal


def bit(i):
    return 1 << i


def support(vector):
    while vector:
        lowest = vector & -vector
        yield lowest.bit_length() - 1
        vector ^= lowest


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length() - 1
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    return len(pivots)


def products(index):
    """Realisierung der Brent-Ausgaben durch Auswertung homogener Quadriken.

    Gerade Lagen liefern gemischte Momente A_i B_j, ungerade Lagen die
    symmetrische Korrektur. Ein gemeinsamer Offset hält alle Ausgaben
    ungleich null: Jede Quadrik summiert über F_2^6 auf null.
    """
    m = 3 * (index + 1)

    def output(row, column, k):
        return bit(row * m + 3 * k + column)

    terms = []
    for layer in range(2 * index + 1):
        k, odd = divmod(layer, 2)
        weights = [0] * 64

        def moment(u, v, value):
            # Auf homogenen Quadriken extrahiert dies den Koeffizienten von X_u X_v.
            if u == v:
                weights[bit(u)] ^= value
            else:
                for point in (bit(u), bit(v), bit(u) | bit(v)):
                    weights[point] ^= value

        if not odd:
            for i in range(3):
                for j in range(3):
                    value = output(j, i, k) if k < index else output(i, j, k)
                    moment(2 * i, 2 * j + 1, value)
        else:
            for i, j in combinations(range(3), 2):
                moment(2 * i, 2 * j, output(i, j, k) ^ output(j, i, k))
                if k + 1 == index:
                    moment(2 * i + 1, 2 * j + 1,
                           output(i, j, index) ^ output(j, i, index))

        offset = next(value for value in range(1, 65) if value not in weights[1:])
        for alpha in range(1, 64):
            a = sum(((alpha >> (2 * i)) & 1) << i for i in range(3))
            b = sum(((alpha >> (2 * i + 1)) & 1) << i for i in range(3))
            if odd:
                p, q = a << (3 * k), b << (3 * (k + 1))
            else:
                p, q = b << (3 * k), a << (3 * k)
            gamma = weights[alpha] ^ offset
            assert (p or q) and gamma
            terms.append((alpha, p, q, gamma))
    return m, terms


def verify_tensor(m, terms):
    for left in range(6):
        i, inner = divmod(left, 2)
        matrix = [0] * (2 * m)
        for alpha, p, q, gamma in terms:
            if alpha & bit(left):
                for j in support(p | (q << m)):
                    matrix[j] ^= gamma
        expected = [bit(i * m + j % m) if j // m == inner else 0
                    for j in range(2 * m)]
        assert matrix == expected


def coefficients(m, terms):
    # Rohzeilen 0,1. Im Text wird die Unabhängigkeit von dieser Wahl gezeigt.
    blocks = [[], [], []]
    for alpha, p, q, _ in terms:
        a0, b0, a1, b1 = [(alpha >> i) & 1 for i in range(4)]
        blocks[0].append((a1 * q) | ((a0 * q) << m))
        blocks[1].append((b1 * q ^ a1 * p) | ((b0 * q ^ a0 * p) << m))
        blocks[2].append((b1 * p) | ((b0 * p) << m))
    return blocks


def polynomial_nullity(blocks, width, degree):
    c0, c1, c2 = blocks
    rows = []
    for j in range(degree + 1):
        rows.extend(row << (j * width) for row in c1)
    for j in range(degree + 2):
        for left, right in zip(c0, c2):
            row = left << (j * width) if j <= degree else 0
            if j:
                row ^= right << ((j - 1) * width)
            rows.append(row)
    return (degree + 1) * width - rank(rows)


def measure(index):
    m, terms = products(index)
    verify_tensor(m, terms)
    blocks = coefficients(m, terms)
    c0, c1, c2 = blocks
    rho = rank(c1)
    # Affiner Wert y=z=0, auf Rohkoeffizienten ohne Nenner.
    t = 2 * m - rank(c0)
    kernel_size = 2 * m - rank(c0 + c1)
    epsilon = t - kernel_size
    omega = rank(c0 + c1 + c2) - rank(c0 + c1)
    pencil_rank = 2 * m - rho - kernel_size
    dims = [polynomial_nullity(blocks, 2 * m, j) for j in range(5)]
    short_weight = dims[2] - 3 * dims[0]
    assert dims == [max(0, j + 1 - index) for j in range(5)]
    assert (t, epsilon, omega, pencil_rank) == (1, 0, 1, index)
    assert 3 * omega <= pencil_rank + short_weight
    return (index, m, len(terms), rho, t, epsilon, omega, pencil_rank,
            *dims, short_weight)


if __name__ == "__main__":
    signal.alarm(30 * 60)
    print("F_2 | volle Brent-Gleichungen | unskalierte Koeffizienten")
    print("I m r rho t eps omega rang_B D0 D1 D2 D3 D4 kurz")
    for example_index in range(1, 5):
        print(*measure(example_index))
