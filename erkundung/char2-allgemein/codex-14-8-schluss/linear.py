"""Actual block cosets and simultaneous output keys for the linear h=6 branch."""

import csv
from collections import Counter, defaultdict
from itertools import combinations, permutations
from functools import lru_cache
from pathlib import Path

from binary import basis, bits, combine, cross, dot, generic_full_rank, kernel, multiply, remainder
from binary import span, split, tensor, transpose

X_WIDTH = 18
PRODUCT_WIDTH = 216
POINTS = range(1, 8)
OMEGA = [(a, b) for a in POINTS for b in POINTS if a != b]


def evaluate(x, g):
    return sum((x >> (6 * i + g) & 1) << i for i in range(3))


def quadratic(a, b, x, y):
    return cross(a, x) | ((cross(a, y) ^ cross(b, x)) << 3) | (cross(b, y) << 6)


def right_equations(a, b):
    columns = []
    for i in range(36):
        x, y = split(1 << i, X_WIDTH)
        q = [quadratic(a, b, evaluate(x, g), evaluate(y, g)) for g in range(6)]
        # Constants vanish. For the moving generators, z0 W_4 + z1 W_5=0.
        columns.append(sum(q[g] << (9 * g) for g in range(4)) | ((q[4] ^ (q[5] << 3)) << 36))
    return transpose(columns, 48)


def relation_polynomials(relations):
    coefficients = []
    for omitted in range(4):
        determinant = 0
        for perm in permutations(j for j in range(4) if j != omitted):
            term = 1
            for i, j in enumerate(perm):
                q = relations[j] >> (6 * i + 4) & 3
                term = multiply(term, (q >> 1) | ((q & 1) << 1))
            determinant ^= term
        coefficients.append(determinant)
    assert any(coefficients)
    polynomials = [combine(sum((r >> i & 1) << j for j, r in enumerate(relations)),
                           coefficients) for i in range(X_WIDTH)]
    assert all(polynomials[i + 5] == polynomials[i + 4] << 1 for i in (0, 6, 12))
    return polynomials


def product(a, b, x, y):
    # Right slots here are in rho order. Brent target is off-diagonal.
    return tensor(a | (b << 3), x | (y << X_WIDTH), 2 * X_WIDTH)


def target(p, x):
    return product(p, 0, 0, x) ^ product(0, p, x, 0)


def normal_target(p, x):
    return sum(cross(p, evaluate(x, g)) << (3 * g) for g in range(6))


@lru_cache(maxsize=None)
def path(word):
    value = 0
    for bit in bits(word):
        a, b = divmod(bit, 36)
        left_slot, i = divmod(a, 3)
        right_slot, j = divmod(b, 18)
        value ^= 1 << (108 + 18 * i + j)
        if left_slot == right_slot:
            value ^= 1 << (54 * left_slot + 18 * i + j)
    return value


def pure_path(p, x, color):
    return tensor(p, x, X_WIDTH) << (54 * color)


@lru_cache(maxsize=1)
def model_data(relations):
    x_basis = kernel(relations, X_WIDTH)
    assert len(x_basis) == 14
    r = relation_polynomials(relations)
    restrictions = list(relations) + [row << X_WIDTH for row in relations]
    pure = {}
    blocks = []
    for p in POINTS:
        pure[p] = kernel(list(relations) + transpose([
            normal_target(p, 1 << i) for i in range(X_WIDTH)], 18), X_WIDTH)
        both = kernel(restrictions + right_equations(p, p), 36)
        labels = {}
        for rho in span(both):
            x, y = split(rho, X_WIDTH)
            error = cross(p, evaluate(x, 5))
            if error and error not in labels:
                labels[error] = (x, y)
        assert len(labels) + 1 == 1 << (len(both) - 2 * len(pure[p]))
        for error, (x, y) in sorted(labels.items()):
            # A pure shift on either right coefficient is already in the pure hull.
            first = product(p, 0, x, y)
            second = product(0, p, x, y)
            blocks.extend((p, 1, (v,), (e,)) for v, e in (
                (first, error), (second, error << 3), (first ^ second, error | (error << 3))))
            if pure[p]:
                blocks.append((p, 2, (first, second), (error, error << 3)))
    pure_products = basis(product(a, b, x, y) for p in POINTS for x0 in pure[p]
                          for a, b in ((p, 0), (0, p))
                          for x, y in ((x0, 0), (0, x0)))
    targets = [(target(p, x), normal_target(p, x)) for p in (1, 2, 4) for x in x_basis]
    rows = []
    for a, b in OMEGA:
        for rho in span(kernel(restrictions + right_equations(a, b), 36))[1:]:
            x, y = split(rho, X_WIDTH)
            eta = [int(bool(evaluate(x, g))) for g in range(5)] + [int(bool(evaluate(y, 5)))]
            gp = [combine(sum(eta[g] << g for g in range(4)), r[6 * i:6 * i + 4])
                  ^ multiply(r[6 * i + 4], eta[4] | (eta[5] << 1)) for i in range(3)]
            xi = combine(b, gp)
            assert combine(a, gp) == xi << 1 and xi < 32
            normal = tensor(sum(value << g for g, value in enumerate(eta)), cross(a, b), 3)
            error = quadratic(a, b, evaluate(x, 4), evaluate(y, 4)) >> 3
            word = product(a, b, x, y)
            rows.append((remainder(word, pure_products), normal, xi, error, a | (b << 3), path(word)))
    targets = [(remainder(t, pure_products), n) for t, n in targets]
    blocks = [(p, size, tuple(remainder(v, pure_products) for v in products), errors,
               tuple(map(path, products))) for p, size, products, errors in blocks]
    return targets, rows, blocks, pure


def output_coordinates(targets, extra_products):
    quotient = basis(extra_products)
    pivots = {}
    for product_word, normal in targets:
        value = remainder(product_word, quotient)
        while value:
            pivot = value.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = value, normal, 1 << len(pivots)
                break
            other, label, _ = pivots[pivot]
            value ^= other
            normal ^= label
        if not value:
            assert normal == 0
    return quotient, sorted(pivots.items(), reverse=True)


def coordinates(value, normal, quotient, pivots):
    value = remainder(value, quotient)
    target_word = 0
    for pivot, (other, label, bit) in pivots:
        if value >> pivot & 1:
            value ^= other
            normal ^= label
            target_word ^= bit
    return value, normal, target_word


def extend_quotient(extra):
    basis_by_complement = {}
    for value, normal, target_word in extra:
        while value:
            pivot = value.bit_length() - 1
            if pivot not in basis_by_complement:
                basis_by_complement[pivot] = value, normal, target_word
                break
            v, n, t = basis_by_complement[pivot]
            value ^= v
            normal ^= n
            target_word ^= t
        if not value and target_word:
            return None
    return sorted(basis_by_complement.items(), reverse=True)


def output_spaces(groups, width, u, stats):
    if len(basis(left for rows in groups.values() for left, _, _, _ in rows)) < width:
        return
    nonzero = sorted(set(groups) - {0})
    spaces = [(0,)]
    spaces.extend((0, value) for value in nonzero)
    if u == 2:
        spaces.extend((0, a, b, a ^ b) for a, b in combinations(nonzero, 2)
                      if a ^ b > b or a ^ b not in groups)
    for keys in spaces:
        if not any(xi for key in keys for _, _, xi, _ in groups.get(key, ())):
            continue
        indices = [i for i, key in enumerate(keys) if key in groups]
        if any(len({cross(*split(left, 3)) for i in indices if dot(i, f)
                    for _, left, _, _ in groups[keys[i]]}) == 1
               for f in range(1, len(keys))):
            continue
        joined = basis(t | (i << width) for i in indices for t, _, _, _ in groups[keys[i]])
        if len(joined) - len(basis(indices)) != width:
            continue
        stats["output spaces"] += 1
        labeled_left = {(i, left) for i in indices if i
                        for _, left, _, _ in groups[keys[i]]}
        if generic_full_rank(sorted(labeled_left), len(keys).bit_length() - 1):
            stats["spaces after raw syzygies"] += 1
            yield keys


def minimum_dimension(records, width, key_dimension, cap):
    distinct = sorted(records)
    joined = [tuple(basis(records[value]).values()) for value in distinct]

    @lru_cache(maxsize=None)
    def enough(mask):
        return len(basis(q for i in bits(mask) for q in joined[i])) == width + key_dimension

    full = (1 << len(distinct)) - 1
    forced = sum(1 << i for i in range(len(distinct)) if not enough(full ^ (1 << i)))

    def closure(pivots):
        return sum(1 << i for i, word in enumerate(distinct) if not remainder(word, pivots))

    pivots = basis(distinct[i] for i in bits(forced))
    target_key_width = width + key_dimension
    joint_rank = len(basis((value << target_key_width) | tag
                           for value, tags in zip(distinct, joined) for tag in tags))
    local_rank = len(basis(distinct))
    lower = max(len(pivots), target_key_width - (joint_rank - local_rank))
    if lower > cap:
        return lower, False
    if len(distinct) > 40 and not enough(closure(pivots)):
        return lower, True
    level = {closure(pivots)}
    for dimension in range(len(pivots), cap + 1):
        next_level = set()
        for mask in sorted(level):
            if enough(mask):
                return dimension, False
            if dimension == cap:
                continue
            current = [distinct[i] for i in bits(mask)]
            for j in bits(full ^ mask):
                next_level.add(closure(basis([*current, distinct[j]])))
                if len(next_level) > 200:
                    return max(lower, dimension), True
        level = next_level
        if not level:
            break
    return cap + 1, False


def point_prices(groups, keys, width, u, pure, chosen):
    visible = len(keys).bit_length() - 1
    candidates = [(target_word | (i << width), candidate_path)
                  for i, key in enumerate(keys)
                  for target_word, _, _, candidate_path in groups.get(key, ())]
    used = Counter(p for p, _, _, _, _ in chosen)
    padding = 4 - u - len(chosen)
    lower_total = lower_padding = 0
    capped = False
    for p in sorted(POINTS, key=lambda p: (-used[p], len(pure[p]), p)):
        omitted = basis([pure_path(q, x, color) for q in POINTS if q != p
                         for x in pure[q] for color in range(3)] +
                        [v for q, _, _, _, paths in chosen if q != p for v in paths])
        records = defaultdict(list)
        for label, candidate_path in candidates:
            projected = remainder(candidate_path, omitted)
            records[projected | ((label >> width) << 162)].append(label)
        cap = len(pure[p]) + used[p] + padding + u
        price, limit = minimum_dimension(records, width, visible, cap)
        capped |= limit
        if price > cap:
            return False, capped
        lower = max(0, price - u)
        lower_total += lower
        lower_padding += max(0, lower - len(pure[p]) - used[p])
        if lower_total > 27 - u or lower_padding > padding:
            return False, capped
    return True, capped


def test_model(relations, u):
    targets, rows, blocks, pure = model_data(relations)
    empty, base_pivots = output_coordinates(targets, ())
    pure_target = len(base_pivots)
    assert pure_target in (18, 19)
    base_rows = [(coordinates(product_word, normal, empty, base_pivots), xi, error, left, trace)
                 for product_word, normal, xi, error, left, trace in rows]
    base_blocks = {v: coordinates(v, 0, empty, base_pivots)
                   for _, _, products, _, _ in blocks for v in products}
    stats = Counter()
    # Pure additional blocks are allowed as padding. Nonzero marked cosets may
    # repeat in a decomposition, but multiplicities do not change this test.
    for count in range(1, 5 - u):
        for chosen in combinations(blocks, count):
            extra = tuple(v for _, _, products, _, _ in chosen for v in products)
            errors = tuple(e for _, _, _, values, _ in chosen for e in values)
            extension = extend_quotient(base_blocks[v] for v in extra)
            stats["block sets"] += 1
            if extension is None:
                quotient, pivots = output_coordinates(targets, extra)
                width = len(pivots)
                stats["enlarged target kernel"] += 1
                adjusted = [(coordinates(prod, n, quotient, pivots), xi, error, left, trace)
                            for prod, n, xi, error, left, trace in rows]
            else:
                width = pure_target
                adjusted = []
                for (value, normal, target_word), xi, error, left, trace in base_rows:
                    for pivot, (v, n, t) in extension:
                        if value >> pivot & 1:
                            value ^= v
                            normal ^= n
                            target_word ^= t
                    adjusted.append(((value, normal, target_word), xi, error, left, trace))
            error_forms = kernel(errors, 6)
            defect_values = [sum(dot(f, error) << j for j, f in enumerate(error_forms))
                             for error in range(64)]
            groups = defaultdict(list)
            for (comp, deviation, target_word), xi, error, left, candidate_path in adjusted:
                key = comp | ((deviation | (xi << 18) | (defect_values[error] << 23)) << PRODUCT_WIDTH)
                groups[key].append((target_word, left, xi, candidate_path))
            options = list(output_spaces(groups, width, u, stats))
            if options:
                stats["passing block sets"] += 1
            for keys in options:
                passed, capped = point_prices(groups, keys, width, u, pure, chosen)
                if capped:
                    stats["price cap"] += 1
                if passed:
                    stats["passing point prices"] += 1
                    break
    return pure_target, stats


def main():
    source = Path(__file__).with_name("data") / "h6-orbits.tsv"
    totals = {1: Counter(), 2: Counter()}
    print("u t0 t1 t2 t3 target-rank block-sets enlarged-kernel output-spaces "
          "syzygy-spaces output-passes point-passes capped-point-tests")
    with source.open() as stream:
        table = list(csv.DictReader(stream, delimiter="\t"))
    assert len(table) == 47 and sum(int(row["u1"]) for row in table) == 27
    for row in table:
        relations = tuple(int(row[f"t{i}"]) for i in range(4))
        for u in (2, 1):
            if u == 1 and row["u1"] == "0":
                continue
            rank, stats = test_model(relations, u)
            totals[u].update(stats)
            totals[u]["models"] += 1
            totals[u]["passing models"] += bool(stats["passing block sets"])
            totals[u]["models after point prices"] += bool(stats["passing point prices"])
            print(u, *relations, rank, *(stats[k] for k in (
                "block sets", "enlarged target kernel", "output spaces", "spaces after raw syzygies", "passing block sets",
                "passing point prices", "price cap")), flush=True)
    for u, summary in sorted(totals.items()):
        print(u, sorted(summary.items()))


if __name__ == "__main__":
    main()
