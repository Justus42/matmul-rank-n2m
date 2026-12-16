"""Test generic hyperplane sections via degree-three polynomials over GF(2)."""
from itertools import combinations, product


def independent(a, b, c):
    return c not in (0, a, b, a ^ b)


planes = sorted({tuple(sorted((a, b, a ^ b)))
                 for a, b in combinations(range(1, 16), 2)})


def section(plane, i):
    a, b, _ = plane
    return (a if b >> i & 1 else 0) ^ (b if a >> i & 1 else 0)


def dependent(triple):
    # Each 3x3 minor is a cubic. Accumulate all monomials, including
    # repeated variables, without reducing modulo x_i^2 - x_i.
    coefficients = set()
    for indices in product(range(4), repeat=3):
        vectors = [section(P, i) for P, i in zip(triple, indices)]
        for col in range(4):
            a, b, c = [x & ~(1 << col) for x in vectors]
            if a and b and a != b and independent(a, b, c):
                coefficients.symmetric_difference_update([(col, tuple(sorted(indices)))])
    return not coefficients


def flat(triple):
    return any(all((v & x).bit_count() % 2 == 0 for P in triple for x in P)
               for v in range(1, 16))


total = special = 0
for triple in combinations(planes, 3):
    result = dependent(triple)
    assert result == flat(triple)
    total += 1
    special += result
print(f"GF(2): {len(planes)} planes, {total} triples, {special} dependent sections")
