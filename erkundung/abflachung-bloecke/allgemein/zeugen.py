"""Verify the displayed examples by direct multiplication and ordinary row reduction."""

from itertools import product


# A and C by column masks, B by row masks. Low bit is coordinate 1.
EXACT = (
    ((2, 1), (1, 2), (26, 5, 0)),
    ((4, 1), (1, 4), (4, 4, 1)),
    ((2, 4), (8, 16), (16, 12, 16)),
    ((2, 7), (32, 18), (56, 36, 0)),
    ((4, 7), (32, 12), (32, 4, 32)),
    ((5, 6), (24, 55), (8, 4, 0)),
)

CORRECTED = (
    ((4, 3), (0, 15), (8, 0, 10), 1, 1),
    ((4, 3), (15, 0), (8, 4, 8), 2, 2),
    ((2, 1), (1, 2), (2, 1, 0), 0, 0),
    ((5, 1), (1, 4), (4, 4, 5), 0, 0),
    ((4, 2), (2, 10), (8, 8, 10), 0, 1),
    ((5, 3), (12, 4), (8, 4, 0), 0, 2),
)


def vector(mask, size):
    return [mask >> i & 1 for i in range(size)]


def columns(masks, rows):
    return [list(row) for row in zip(*(vector(mask, rows) for mask in masks))]


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) % 2 for col in zip(*b)] for row in a]


def packed(matrix):
    return [x for row in matrix for x in row]


def rank(matrix):
    rows = [row[:] for row in matrix]
    pivot = 0
    for j in range(len(rows[0])):
        hit = next((i for i in range(pivot, len(rows)) if rows[i][j]), None)
        if hit is None:
            continue
        rows[pivot], rows[hit] = rows[hit], rows[pivot]
        for i in range(pivot + 1, len(rows)):
            if rows[i][j]:
                rows[i] = [x ^ y for x, y in zip(rows[i], rows[pivot])]
        pivot += 1
    return pivot


def verify(m, data, corrected):
    a = [columns(block[0], 3) for block in data]
    b = [[vector(row, m) for row in block[1]] for block in data]
    c = [columns(block[2], m) for block in data]
    p = [vector(block[3], 2) for block in data] if corrected else [[0, 0]] * len(data)
    q = [vector(block[4], 2) for block in data] if corrected else [[0, 0]] * len(data)
    for t, u in product(range(len(data)), repeat=2):
        assert mul(mul(b[u], c[t]), a[u]) == [
            [int(t == u and i == j) ^ (p[t][i] & q[u][j]) for j in range(2)]
            for i in range(2)]
    print(f"m={m}: {len(data)**2} Bloecke stimmen; Rang A: {list(map(rank, a))}; "
          f"Rang B: {list(map(rank, b))}.")
    if corrected:
        correction = [[x*y for y in packed(q)] for x in packed(p)]
        trace = sum(x*y for x, y in zip(packed(p), packed(q))) % 2
        assert rank(correction) == 1 and trace == 0
        print(f"Rang der gemeinsamen Korrektur: {rank(correction)}; q^T p im Kern: {trace}.")
        return

    sl2 = ([[1, 0], [0, 1]], [[0, 1], [0, 0]], [[0, 0], [1, 0]])
    w0 = [packed(mul(mul(a_u, x), b_u)) for a_u, b_u in zip(a, b) for x in sl2]
    m_u = [packed(mul(mul(a_u, [[1, 0], [0, 0]]), b_u)) for a_u, b_u in zip(a, b)]
    assert rank(w0) == 11 and rank(w0 + m_u) == 17
    print(f"Rang der 18 sl2-Erzeuger: {rank(w0)}; mit den sechs M_u: {rank(w0+m_u)}.")


if __name__ == "__main__":
    verify(6, EXACT, False)
    verify(4, CORRECTED, True)
