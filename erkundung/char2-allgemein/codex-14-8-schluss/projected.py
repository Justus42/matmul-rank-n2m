"""Projected rank-one tests for the two-row pencil in the h=7 branch."""

from itertools import combinations

from binary import basis, combine, cross, dot, kernel, multiply, remainder
from binary import split, tensor, transpose

POINTS = range(1, 8)
INNER = [(a, b) for a in range(1, 4) for b in range(1, 4) if a != b]
OMEGA = [(a, b) for a in POINTS for b in POINTS if a != b]
MODELS = {
    "shared-right": (1, ((1, 0), (2, 0))),
    "same-point": (2, ((1, 0), (1, 1))),
    "distinct-points": (2, ((1, 0), (2, 1))),
    "three-points": (3, ((1, 0), (2, 1), (4, 2))),
}


def pencil_spaces(size):
    for a, b in combinations(range(1, 1 << (2 * size)), 2):
        c = a ^ b
        if c < b:
            continue
        def transform(row, x, y):
            return sum(combine((row >> (2 * i)) & 3, (x, y)) << (2 * i)
                       for i in range(size))
        if (a, b, c) != min(tuple(sorted(transform(row, x, y) for row in (a, b, c)))
                            for x, y in INNER):
            continue
        yield a, b


def gf4_times(value, scalar):
    return multiply(value, scalar) ^ (7 if multiply(value, scalar) & 4 else 0)


def valid_at_omega(pencil, size):
    columns = [sum((row >> (2 * i) & 3) << (2 * j) for j, row in enumerate(pencil))
               for i in range(size)]
    return all(gf4_times(a & 3, b >> 2) != gf4_times(a >> 2, b & 3)
               for a, b in combinations(columns, 2))


def pure_and_blocks(right_dim, operators, pencil):
    pure, options = [], set()
    for p in POINTS:
        pure_right = kernel((1 << j for a, j in operators if cross(p, a)), right_dim)
        for v in pure_right:
            pure.extend(tensor(p << (3 * i), v << (right_dim * j), 2 * right_dim)
                        for i in range(2) for j in range(2))
        right_basis = basis(pure_right)
        for x in range(1 << right_dim):
            if remainder(x, right_basis) != x:
                continue
            for y in range(1 << right_dim):
                if remainder(y, right_basis) != y:
                    continue
                columns = [tensor((x >> j & 1) | ((y >> j & 1) << 1),
                                  cross(p, a), 3) for a, j in operators]
                rows = transpose(columns, 6)
                signature = tuple(sum(((r0 >> i & 1) | ((r1 >> i & 1) << 1)) << (2 * i)
                                      for i in range(len(operators)))
                                  for r0, r1 in zip(rows[:3], rows[3:]))
                encoded = tuple({0: 0, pencil[0]: 1, pencil[1]: 2,
                                 pencil[0] ^ pencil[1]: 3}.get(row) for row in signature)
                # transpose returns two separate coefficient rows per outer component.
                if None in encoded or not any(encoded):
                    continue
                first = tensor(p, x | (y << right_dim), 2 * right_dim)
                second = tensor(p << 3, x | (y << right_dim), 2 * right_dim)
                y0 = sum((v & 1) << i for i, v in enumerate(encoded))
                y1 = sum((v >> 1) << i for i, v in enumerate(encoded))
                e0 = y0 | (y1 << 6)
                e1 = e0 << 3
                options.update((((first,), (e0,)), ((second,), (e1,)),
                                ((first ^ second,), (e0 ^ e1,)),
                                ((first, second), (e0, e1))))
    return basis(pure), sorted(options)


def left_catalog(right_dim, operators, pencil, pure):
    result = []
    for a, b in OMEGA:
        space = [t for t in range(64) if not (
            dot(a, t & 7) or dot(b, t >> 3) or (dot(a, t >> 3) ^ dot(b, t & 7)))]
        assert len(space) == 8

        def times(t, f):
            x, y = split(t, 3)
            return (t if f & 1 else 0) ^ ((x << 3 | y << 6) if f & 2 else 0)

        lifts = {}
        for t in space:
            for s in space:
                value = tuple(times(t, pencil[0] >> (2 * i) & 3)
                              ^ times(s, pencil[1] >> (2 * i) & 3)
                              for i in range(len(operators)))
                lifts[value] = t | (s << 6)
        assert len(lifts) == 64
        for right in range(1, 1 << (2 * right_dim)):
            x, y = split(right, right_dim)
            value = tuple(times(cross(a, p) | (cross(b, p) << 3),
                                (x >> j & 1) | ((y >> j & 1) << 1))
                          for p, j in operators)
            if value in lifts:
                word = tensor(a | (b << 3), right, 2 * right_dim)
                result.append((remainder(word, pure), lifts[value], cross(a, b), a | (b << 3)))
    return result


def main():
    for name, (right_dim, operators) in MODELS.items():
        for pencil in pencil_spaces(len(operators)):
            if not valid_at_omega(pencil, len(operators)):
                continue
            pure, blocks = pure_and_blocks(right_dim, operators, pencil)
            if not blocks:
                continue
            rows = left_catalog(right_dim, operators, pencil, pure)
            targets = [remainder(tensor(p, 1 << (right_dim + j), 2 * right_dim)
                                 ^ tensor(p << 3, 1 << j, 2 * right_dim), pure)
                       for p in (1, 2, 4) for j in range(right_dim)]
            print(name, *pencil, right_dim, len(blocks), len(rows), len(targets))
            for products, raw in blocks:
                print(len(products), *products, *raw)
            for row in rows:
                print(*row)
            print(*targets)


if __name__ == "__main__":
    main()
