"""Recompute the H3 saturation ranks by binary restriction of scalars."""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scan import basis, lin, tensor

REGISTER = (Path(__file__).resolve().parents[2] /
            'char2-allgemein/chatgpt-14-8-d-vier/register/f4-high.txt')
EVEN = sum(1 << (2*i) for i in range(45))


def omega(x):
    low, high = x & EVEN, (x >> 1) & EVEN
    return high | ((low ^ high) << 1)


def dimension(rows):
    # A quaternary row contributes itself and omega times itself.
    n = len(basis(y for x in rows for y in (x, omega(x))))
    assert n % 2 == 0
    return n // 2


@lru_cache(None)
def label_space(word):
    # Coefficient of omega in the two scalar equations r.x, (omega r).x
    # suffices to test whether r.x is zero.
    constraints = []
    for j in range(5):
        row = (word >> (10*j)) & 1023
        for r in (row, omega(row)):
            constraints.append(((r & EVEN) << 1) ^ (r >> 1 & EVEN) ^ (r & (EVEN << 1)))
    return lin.kernel(constraints, 10)


def analyse(words):
    points = {}
    for p, word in enumerate(words, 1):
        labels = label_space(word)
        normal = sum((p >> i & 1) << (2*i) for i in range(3))
        assert all(not lin.dot(x, normal) and not lin.dot(x, normal << 1) for x in labels)
        points[p] = [tensor(p, x, 10) for x in labels]
    pure = dimension(tensor(p, x, 30) for p in points for x in points[p])
    constraints = [tensor(f, x, 30) for p in points
                   for f in lin.kernel([p], 3) for x in points[p]]
    sat = 42 - dimension(constraints)
    defect = 14 - dimension(x for xs in points.values() for x in xs)
    cuts = {p: 14 - dimension(x for q in points if p != q for x in points[q])
            for p in points}
    outside = len(basis(p for p in cuts if cuts[p]))
    return pure, sat, defect, tuple(sorted(cuts.values())), outside


def main():
    counts = Counter()
    seen = set()
    for line in REGISTER.read_text().splitlines():
        *words, b, j = map(int, line.split())
        assert len(words) == 7 and tuple(words) not in seen
        seen.add(tuple(words))
        result = analyse(words)
        assert result[:2] == (b, 5+j)
        counts[result] += 1
    print('pure saturation defect cuts outer-rank count')
    for key, count in sorted(counts.items()):
        print(*key, count)
    assert len(seen) == 1784


if __name__ == '__main__':
    main()
