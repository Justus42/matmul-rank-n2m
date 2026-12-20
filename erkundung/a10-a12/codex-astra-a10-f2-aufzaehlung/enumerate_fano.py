"""Binary path evaluations and the Fano incidence test. Python 3.10+."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path


def bits(row):
    return sum((int(x) & 1) << i for i, x in enumerate(row))


def tensor(a, b, width):
    return sum(b << (i * width) for i in range(a.bit_length()) if a >> i & 1)


def reduce_row(x, basis):
    mask = 0
    while x and x.bit_length() in basis:
        y, coeff = basis[x.bit_length()]
        x ^= y
        mask ^= coeff
    return x, mask


def span(rows):
    basis = {}
    for i, row in enumerate(rows):
        x, mask = reduce_row(row, basis)
        if x:
            basis[x.bit_length()] = x, mask ^ (1 << i)
    return basis


def rank(rows):
    return len(span(rows))


def endpoints(a, b):
    return a, b, a ^ b


def check(ok):
    if not ok:
        raise ValueError("consistency check failed")


def recover(terms):
    # Forget the ordered frames on the five rank-two lines.
    choices = []
    for term in terms:
        a, b = map(bits, zip(*term["u"]))
        p, q = (bits(row) for row in term["v"])
        line = sorted(endpoints(a, b))
        frames = []
        if 0 in line:
            frames.append((a, b))
        else:
            for color in permutations(range(3)):
                frames.append((line[color.index(0)], line[color.index(1)]))
        choices.append([(x, y, p, q) for x, y in frames])
    hits = []
    count = passed = 0
    for candidate in product(*choices):
        count += 1
        paths = [sum(tensor(u, v, 5) << (15*c)
                     for c, (u, v) in enumerate(zip(endpoints(x, y), endpoints(q, p))))
                 for x, y, p, q in candidate]
        if rank(paths) > 10:
            continue
        passed += 1
        basis = span(tensor(x | y << 3, p | q << 5, 10) for x, y, p, q in candidate)
        if all(not reduce_row((1 << (10*i+j)) | (1 << (10*i+j+35)), basis)[0]
               for i, j in product(range(3), range(5))):
            hits.append(candidate)
    print("HK 5: frames", count, "path rank <=10", passed, "completions", len(hits))
    check(any(all((x, y) == tuple(map(bits, zip(*term["u"])))
                  for (x, y, p, q), term in zip(hit, terms)) for hit in hits))
    return hits[0]


def control():
    # Two disjoint column blocks. Do not read the output factors.
    source = Path(__file__).resolve().parents[3] / "verfahren/3x2x5-r25-hk71.json"
    terms = json.loads(source.read_text())["products"]
    rows, paths, omega = [], [], []
    recovered = recover(terms)
    for offset in (0, 5):
        for a, b, raw_p, raw_q in recovered:
            p, q = raw_p << offset, raw_q << offset
            rows.append(tensor(a | b << 3, p | q << 10, 20))
            path = sum(tensor(x, y, 10) << (30 * c)
                       for c, (x, y) in enumerate(zip(endpoints(a, b), endpoints(q, p))))
            paths.append(path)
            if 0 not in endpoints(a, b):
                omega.append(path)
    basis = span(rows)
    check(len(rows) == len(basis) == 50)
    for i, j in product(range(3), range(10)):
        target = sum(1 << ((i + 3*k)*20 + 10*k + j) for k in range(2))
        residual, mask = reduce_row(target, basis)
        check(residual == 0)
        for l, r in product(range(6), range(20)):
            parity = sum((mask >> t & 1) * (row >> (20*l+r) & 1)
                         for t, row in enumerate(rows)) % 2
            check(parity == (l % 3 == i and r % 10 == j and l // 3 == r // 10))
    check(rank(paths) == 20)
    print("HK 5+5: products=50 outputs=30 equations=3600 errors=0",
          "path_rank=", rank(paths), "omega=", len(omega),
          "omega_path_nullity=", len(omega)-rank(omega))


points = tuple(range(1, 8))
lines = {n: tuple(p for p in points if (n & p).bit_count() % 2 == 0)
         for n in points}


def incidence():
    left = [endpoints(a, b) for a, b in product(range(8), repeat=2) if a or b]
    full = Counter(tuple(sorted(t)) for t in left if 0 not in t)
    check(full == Counter({line: 6 for line in lines.values()}))
    print("left:", len(left), "rank1:", len(left)-sum(full.values()), "rank2:", sum(full.values()))
    print("L17: Y points", len(points), "quadratic cap", 2*len(points), "required", 17)
    matrix = [sum(1 << (n-1) for n in lines[p]) for p in points]
    check(rank(matrix) == 4)
    words = [x for x in range(128) if all((x & r).bit_count() % 2 == 0 for r in matrix)]
    print("incidence rank", rank(matrix), "kernel weights", dict(Counter(x.bit_count() for x in words)))
    for x in words[1:]:
        support = [n for n in points if x >> (n-1) & 1]
        check(len(support) == 4 and all(rank(t) == 3 for t in combinations(support, 3)))
        check(rank(bits((p >> i & 1)*(p >> j & 1) for i in range(3) for j in range(i, 3))
                   for p in set().union(*(lines[n] for n in support))) == 6)


def assignments(single):
    order = sorted(points, key=lambda n: (n in single, n))
    counts = [1] + [0]*7
    options = list(permutations(range(3)))
    def visit(i, fixed):
        if i == 7:
            return
        n = order[i]
        for colors in combinations_with_replacement(options, 1 if n in single else 2):
            new = fixed.copy()
            for j,p in enumerate(lines[n]):
                values = frozenset(c[j] for c in colors)
                if n in single:
                    if not values <= new[p]:
                        break
                elif new.setdefault(p, values) != values:
                    break
            else:
                counts[i+1] += 1
                visit(i+1, new)
    visit(0, {})
    return counts


def prefilter():
    # A single regular point gives the weakest cap, so try each singleton.
    vectors = [v for v in product(range(4), repeat=7) if sum(v) == 11]
    print("labelled multiplicities", len(vectors))
    accepted = set()
    for star, rho in [(0, 0), (1, 0), (1, 1), (1, 2)]:
        counts = [0]*4
        for v in vectors:
            triple = [n for n in points if v[n-1] == 3]
            if v.count(0) == 3 and (rank(triple) != 3 or rho or
                                    sum(star in lines[n] for n in triple) != 2):
                continue
            counts[0] += 1
            regular = [p for p in points if p != star and all(p not in lines[n] for n in triple)]
            if not regular:
                continue
            counts[1] += 1
            t = [sum(v[n-1] for n in lines[p]) for p in points]
            caps = [[4-rho if p == star else 2 if p == r else 3 for p in points]
                    for r in regular]
            valid = [cap for cap in caps if sum(cap) >= 19 and
                     all(x <= 2*y for x, y in zip(t, cap))]
            if not valid:
                continue
            counts[2] += 1
            if sum((x+1)//2 for x in t) <= 19 and any(
                    sum(map(min, t, cap)) >= 19 for cap in valid):
                accepted.add(v)
                counts[3] += 1
        print("star rho", star, rho, "four / regular / point / incident", counts)
    return accepted


def point_check():
    # Independent relaxation for a triangle with coordinate normals.
    pairs = list(combinations_with_replacement(range(3), 2))
    def allowed(t):
        return any(all(c in pair for c, pair in zip(perm, t))
                   for perm in permutations(range(3)))

    doubles = {t for t in product(pairs, repeat=3)
               if all(sum(pair.count(c) for pair in t) == 2 for c in range(3))}
    singles = {t for t in product(pairs, repeat=3) if allowed(t)}
    counts = [0]*8
    for assignment in product(pairs, repeat=7):
        counts[0] += 1
        for i, n in enumerate((3, 5, 6, 7, 1, 2, 4), 1):
            t = tuple(assignment[p-1] for p in lines[n])
            if t not in (doubles if i <= 4 else singles):
                break
            counts[i] += 1
    print("point pairs, coordinate triangle:", counts)
    check(counts[-1] == 0)


def search():
    accepted = prefilter()
    # Track image dimensions of the two relations on each line.
    shapes = Counter()
    for dims in product(range(3), repeat=7):
        if sum(dims) <= 11 and 3*dims.count(0)+dims.count(1) <= 3:
            shapes[tuple(sorted(dims))] += 1
    print("relation dimensions:", dict(shapes))
    check(shapes == {(1, 1, 1, 2, 2, 2, 2): 35})
    for r in (2, 3):
        singles = [s for s in combinations(points, 3) if rank(s) == r]
        filtered = [s for s in singles if tuple(1 if n in s else 2 for n in points) in accepted]
        print("single normals rank", r, "after prefilter", len(filtered))
        check(len(filtered) == (0 if r == 2 else 28))
        if not filtered:
            continue
        data = [assignments(set(s)) for s in filtered]

        totals = list(map(sum, zip(*data)))
        print("single normals rank", r, "prefix counts 0..7:", totals)
        check(totals[-1] == 0)
    point_check()


if __name__ == "__main__":
    control()
    incidence()
    search()
