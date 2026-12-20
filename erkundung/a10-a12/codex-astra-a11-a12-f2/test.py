"""Binary path evaluations and the Fano incidence test. Python 3.10+."""
from collections import Counter
from itertools import combinations_with_replacement, permutations, product
from functools import lru_cache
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


# Subspaces of F2^2 are masks on its three nonzero vectors.
perms = list(permutations(range(3)))


def dim(x):
    return 2 if x == 7 else int(bool(x))


def join(x, y):
    z = x | y
    return 7 if z.bit_count() > 1 else z


def cost(t):
    return sum(map(dim, t))


types = {i: [t for t in product((0, 1, 2, 4, 7), repeat=3)
             if cost(t) == i and join(join(*t[:2]), t[2]) == 7]
         for i in (2, 3, 4)}


@lru_cache(None)
def options(a, b, c):
    frames = [a[i] & b[j] & c[k] for i, j, k in perms]
    total = 0
    for space in frames:
        total = join(total, space)
    # Label an omitted functional by the nonzero point in its kernel.
    omitted = 7 if not total else (0 if total == 7 else total)
    return omitted, sum(map(dim, frames))


def canonical(t):
    # Independent permutations of the colors and the nonzero vectors.
    def rename(x, s):
        return x if x in (0, 7) else 1 << s[x.bit_length()-1]
    return min(tuple(rename(t[i], s) for i in pi) for pi in perms for s in perms)


def search(budget):
    closed = {p: [l for l in lines.values() if max(l) == p] for p in points}
    counts = [0]*8
    assign = [None]*8
    capacities = Counter()

    def visit(p, missing, capacity):
        counts[p-1] += 1
        if p == 8:
            capacities[capacity] += 1
            return
        for t in types[budget[p-1]]:
            if p == 1 and canonical(t) != t:
                continue
            assign[p] = t
            mask, bound = missing, capacity
            for i, j, k in closed[p]:
                omitted, extra = options(assign[i], assign[j], assign[k])
                if mask & omitted:
                    break
                mask |= omitted
                bound += extra
            else:
                visit(p+1, mask, bound)

    visit(1, 0, 0)
    print("budget", budget, "nodes", counts, "capacity", dict(capacities),
          "required", sum(budget)-3)
    check(all(n < sum(budget)-3 for n in capacities))
    return counts[-1]


def dimensions():
    for m in range(8, 13):
        k = m+1
        triples = [t for t in combinations_with_replacement(range((k+1)//2, 2*m), 3)
                   if sum(t) <= 2*m-1]
        print("m", m, "r", triples, "max defect", max((2*t[-1]-k)//3 for t in triples))
    for d in (2, 3):
        ranks = [t for t in product(range(d+1), repeat=7)
                 if sum(2**(d-x)-1 for x in t) <= 2**d-1]
        print("relation dimension", d, "minimum rank sum", min(map(sum, ranks)))
        check(min(map(sum, ranks)) == (11 if d == 2 else 14))


if __name__ == "__main__":
    control()
    dimensions()
    # Full spaces on all three points allow all six frames.
    check(options(*([(7, 7, 7)]*3)) == (0, 12))
    check([search(b) for b in [[2]*7, [3]+[2]*6, [4]+[2]*6, [3, 3]+[2]*5]]
          == [0, 24, 24, 184])
