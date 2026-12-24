"""Instances of the simultaneous Omega selection for the linear h=6 branch.

Port of codex-14-8-schluss/linear.py (model data, actual block cosets, joint
output key, output spaces) with two changes:
  * the generic syzygy test is left out (a relaxation; it removed no space in
    the Codex run, and its elimination loop has the defect described in
    opus-14-8-siebener section 7.1);
  * instead of the capped per-point price, every output space that passes is
    written as an instance for h6sim (stage 5 exact, stage 6 simultaneous).
The helpers of codex-14-8-schluss/binary.py are copied below, so the script
imports nothing local (works with PYTHONSAFEPATH).
Usage: h6inst.py h6-orbits.tsv > instances.txt
       h6inst.py h6-orbits.tsv witnesses.txt   (direct check of h6sim witnesses)
Output per instance:
  INST t0 t1 t2 t3 u blocks N padding
  CAP c1..c7 / BASE b1..b7
  n, then n lines "v r1 .. r7" (local rows as coordinates in a basis of the
  span of all rows at p; v = target word | key index << width).
Per (table, u) a line STAT with the counters of linear.py.
"""

import sys
from collections import Counter, defaultdict
from functools import lru_cache, reduce
from itertools import combinations, permutations
from operator import xor


# ---- codex-14-8-schluss/binary.py (copied) ----
def bits(word):
    while word:
        bit = word & -word
        yield bit.bit_length() - 1
        word ^= bit


def dot(left, right):
    return (left & right).bit_count() & 1


def combine(word, vectors):
    return reduce(xor, (vectors[i] for i in bits(word)), 0)


def basis(vectors):
    pivots = {}
    for value in vectors:
        while value:
            pivot = value.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = value
                break
            value ^= pivots[pivot]
    return pivots


def remainder(value, pivots):
    for pivot in sorted(pivots, reverse=True):
        if value >> pivot & 1:
            value ^= pivots[pivot]
    return value


def kernel(rows, width):
    pivots = basis(rows)
    result = []
    for i in range(width):
        if i not in pivots:
            value = 1 << i
            for pivot in sorted(pivots):
                value |= dot(pivots[pivot], value) << pivot
            result.append(value)
    return result


def span(vectors):
    values = [0]
    for vector in vectors:
        values += [vector ^ value for value in values]
    return values


def transpose(columns, width):
    return [sum((value >> row & 1) << i for i, value in enumerate(columns))
            for row in range(width)]


def cross(left, right):
    return sum((((left >> j & 1) * (right >> k & 1))
                ^ ((left >> k & 1) * (right >> j & 1))) << i
               for i, (j, k) in enumerate(((1, 2), (2, 0), (0, 1))))


def tensor(left, right, width):
    return sum(right << (width * i) for i in bits(left))


def multiply(left, right):
    return reduce(xor, (left << i for i in bits(right)), 0)


def split(value, width):
    return value & ((1 << width) - 1), value >> width


# ---- codex-14-8-schluss/linear.py (model, copied) ----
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
            rows.append((remainder(word, pure_products), normal, xi, error, a | (b << 3), path(word), word))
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
    """linear.py output_spaces without the generic syzygy test."""
    if len(basis(left for rows in groups.values() for left, _, _, _, _ in rows)) < width:
        return
    nonzero = sorted(set(groups) - {0})
    spaces = [(0,)]
    spaces.extend((0, value) for value in nonzero)
    if u == 2:
        spaces.extend((0, a, b, a ^ b) for a, b in combinations(nonzero, 2)
                      if a ^ b > b or a ^ b not in groups)
    for keys in spaces:
        if not any(xi for key in keys for _, _, xi, _, _ in groups.get(key, ())):
            continue
        indices = [i for i, key in enumerate(keys) if key in groups]
        if any(len({cross(*split(left, 3)) for i in indices if dot(i, f)
                    for _, left, _, _, _ in groups[keys[i]]}) == 1
               for f in range(1, len(keys))):
            continue
        joined = basis(t | (i << width) for i in indices for t, _, _, _, _ in groups[keys[i]])
        if len(joined) - len(basis(indices)) != width:
            continue
        stats["output spaces"] += 1
        yield keys


# ---- new: instances for stages 5 and 6 ----
def local_coordinates(rows):
    """Coordinates of the rows in a basis of their span (basis = first
    independent rows, in order)."""
    piv = {}   # pivot -> (echelon vector, coordinate tag)
    out = []
    dim = 0
    for value in rows:
        tag = 0
        x = value
        while x:
            pivot = x.bit_length() - 1
            if pivot not in piv:
                piv[pivot] = (x, tag ^ (1 << dim))
                tag = 1 << dim
                dim += 1
                x = 0
                break
            v, t = piv[pivot]
            x ^= v
            tag ^= t
        out.append(tag)
    return out, dim


def instance_data(relations, u, chosen, groups, keys, width, pure):
    """Candidates of one output space: (v, raw local rows at the seven
    points, product word); the distinct (v, rows) tuples in sorted order are
    the instance rows."""
    candidates = [(target_word | (i << width), candidate_path, word)
                  for i, key in enumerate(keys)
                  for target_word, _, _, candidate_path, word in groups.get(key, ())]
    rows_by_point = {}
    for p in POINTS:
        omitted = basis([pure_path(q, x, color) for q in POINTS if q != p
                         for x in pure[q] for color in range(3)] +
                        [v for q, _, _, _, paths in chosen if q != p for v in paths])
        rows_by_point[p] = [remainder(cp, omitted) | ((v >> width) << 162) for v, cp, _ in candidates]
    full = [(v,) + tuple(rows_by_point[p][i] for p in POINTS) for i, (v, _, _) in enumerate(candidates)]
    words = [w for _, _, w in candidates]
    return full, words


def emit(out, relations, u, chosen, groups, keys, width, pure):
    visible = len(keys).bit_length() - 1
    used = Counter(p for p, _, _, _, _ in chosen)
    padding = 4 - u - len(chosen)
    full, _ = instance_data(relations, u, chosen, groups, keys, width, pure)
    distinct = sorted(set(full))
    coords = {}
    for j, p in enumerate(POINTS):
        c, _ = local_coordinates([d[1 + j] for d in distinct])
        coords[p] = c
    desc = ";".join(f"{p}.{size}.{'.'.join(map(str, errs))}" for p, size, _, errs, _ in chosen)
    out.append(f"INST {' '.join(map(str, relations))} {u} {desc} {width + visible} {padding}")
    out.append("CAP " + " ".join(str(len(pure[p]) + used[p] + padding + u) for p in POINTS))
    out.append("BASE " + " ".join(str(len(pure[p]) + used[p]) for p in POINTS))
    out.append(str(len(distinct)))
    for i, d in enumerate(distinct):
        out.append(" ".join([str(d[0])] + [str(coords[p][i]) for p in POINTS]))


def verify(relations, u, chosen, groups, keys, width, pure, picks):
    """Check a witness of h6sim directly on the raw rows (no coordinates, no
    residues): closure, v-rank, local dimensions, bookkeeping, products."""
    visible = len(keys).bit_length() - 1
    need = width + visible
    used = Counter(p for p, _, _, _, _ in chosen)
    padding = 4 - u - len(chosen)
    full, words = instance_data(relations, u, chosen, groups, keys, width, pure)
    distinct = sorted(set(full))
    S = [distinct[i] for i in picks]
    W = {j: basis(s[1 + j] for s in S) for j in range(7)}
    closure = [i for i, f in enumerate(full)
               if all(remainder(f[1 + j], W[j]) == 0 for j in range(7))]
    vrank = len(basis(full[i][0] for i in closure))
    dims = [len(W[j]) for j in range(7)]
    caps = [len(pure[p]) + used[p] + padding + u for p in POINTS]
    bases = [len(pure[p]) + used[p] for p in POINTS]
    lower = [max(0, d - u) for d in dims]
    excess = sum(max(0, lo - b) for lo, b in zip(lower, bases))
    ok = (vrank == need and all(d <= c for d, c in zip(dims, caps))
          and sum(lower) <= 27 - u and excess <= padding)
    prank = len(basis(words[i] for i in closure))
    return ok, need, vrank, dims, sum(lower), excess, len(closure), prank


def instances(relations, u, out, verify_picks=None, counter=None, report=None):
    targets, rows, blocks, pure = model_data(relations)
    empty, base_pivots = output_coordinates(targets, ())
    pure_target = len(base_pivots)
    assert pure_target in (18, 19)
    base_rows = [(coordinates(product_word, normal, empty, base_pivots), xi, error, left, trace, word)
                 for product_word, normal, xi, error, left, trace, word in rows]
    base_blocks = {v: coordinates(v, 0, empty, base_pivots)
                   for _, _, products, _, _ in blocks for v in products}
    stats = Counter()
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
                adjusted = [(coordinates(prod, n, quotient, pivots), xi, error, left, trace, word)
                            for prod, n, xi, error, left, trace, word in rows]
            else:
                width = pure_target
                adjusted = []
                for (value, normal, target_word), xi, error, left, trace, word in base_rows:
                    for pivot, (v, n, t) in extension:
                        if value >> pivot & 1:
                            value ^= v
                            normal ^= n
                            target_word ^= t
                    adjusted.append(((value, normal, target_word), xi, error, left, trace, word))
            error_forms = kernel(errors, 6)
            defect_values = [sum(dot(f, error) << j for j, f in enumerate(error_forms))
                             for error in range(64)]
            groups = defaultdict(list)
            for (comp, deviation, target_word), xi, error, left, candidate_path, word in adjusted:
                key = comp | ((deviation | (xi << 18) | (defect_values[error] << 23)) << PRODUCT_WIDTH)
                groups[key].append((target_word, left, xi, candidate_path, word))
            options = list(output_spaces(groups, width, u, stats))
            if options:
                stats["passing block sets"] += 1
            for keys in options:
                if verify_picks is None:
                    emit(out, relations, u, chosen, groups, keys, width, pure)
                    continue
                counter[0] += 1
                if counter[0] in verify_picks:
                    ok, need, vrank, dims, cost, excess, ncl, prank = verify(
                        relations, u, chosen, groups, keys, width, pure, verify_picks[counter[0]])
                    report.append(f"VERIFY {counter[0]} u{u} {' '.join(map(str, relations))} "
                                  f"{'ok' if ok else 'FAIL'} N {need} vrank {vrank} dims {' '.join(map(str, dims))} "
                                  f"cost {cost} limit {27 - u} excess {excess} closure {ncl} productrank {prank}")
    return pure_target, stats


def main():
    verify_picks = None
    if len(sys.argv) > 2:
        # witness file of h6sim: lines "WITNESS <instance number> ... PICKS i j k"
        verify_picks = {}
        with open(sys.argv[2]) as stream:
            for line in stream:
                f = line.split()
                if f and f[0] == "WITNESS":
                    verify_picks[int(f[1])] = [int(x) for x in f[f.index("PICKS") + 1:]]
    counter = [0]
    rows = []
    with open(sys.argv[1]) as stream:
        header = stream.readline().split()
        for line in stream:
            rows.append(dict(zip(header, line.split())))
    assert len(rows) == 47 and sum(int(row["u1"]) for row in rows) == 27
    for row in rows:
        relations = tuple(int(row[f"t{i}"]) for i in range(4))
        for u in (2, 1):
            if u == 1 and row["u1"] == "0":
                continue
            out = []
            if verify_picks is not None:
                if not any(n > counter[0] for n in verify_picks):
                    continue
                report = []
                instances(relations, u, out, verify_picks, counter, report)
                for line in report:
                    print(line)
                continue
            rank, stats = instances(relations, u, out)
            print("STAT", u, *relations, rank, *(stats[k] for k in (
                "block sets", "enlarged target kernel", "output spaces", "passing block sets")))
            if out:
                print("\n".join(out))
            sys.stdout.flush()


if __name__ == "__main__":
    main()
