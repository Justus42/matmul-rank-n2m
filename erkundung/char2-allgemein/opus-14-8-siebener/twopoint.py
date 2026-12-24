"""Two-point branch u=2, h=7, j(L)=3 in the projected shared-right cut.

The cut, the pencils, the pure hull, the block options and the Omega rows are
built exactly as in codex-14-8-schluss/projected.py (shared-right model,
right dimension one, operators e1*phi and e2*phi); the joint test is a port of
test_blocks/joint_rank from codex-14-8-schluss/projected.cpp for u=2.  On top
of that the following conditions of the two-point model are applied:

* p, q are the two points of E with W_{p phi} = z0 T and W_{q phi} = z1 T';
* the two extra Y-blocks sit at p and at q (one each);
* every Omega row satisfies (F2) (55 local types), written here for
  rho_t(z) = B_0 z0 + B_1 z1, ell_t(z) = A_0 z0 + A_1 z1:
  phi(B_0) != 0 => A_0 in <q>,  phi(B_1) != 0 => A_1 in <p>;
* chi_t = phi(B_0)(N.A_1) + phi(B_1)(N.A_0), N = p x q, is an extra key
  coordinate, and the chosen key space has to see chi != 0.
  (The two-point report writes the same conditions with B_{t,i} indexed by
  the opposite variable; the squares in L_* (N.ell) vanish only in this
  pairing.)

Usage: twopoint.py [-codex] [-fault=f2,chi,blocks,onenormal,rank]
The faults are counter-checks only: f2 and chi use the crossed pairing of
the two variables, blocks admits all block pairs, onenormal applies the
one-normal filter to supports of two normals, rank lowers the target rank by one.
"""

import sys
from functools import reduce
from itertools import combinations
from operator import xor

FAULTS = set(next((a[7:] for a in sys.argv[1:] if a.startswith("-fault=")), "").split(","))
# -codex: drop every two-point condition and use all block sets of size one
# and two; this must reproduce the shared-right u=2 line of codex' reference.
CODEX = "-codex" in sys.argv[1:]
POINTS = range(1, 8)
INNER = [(a, b) for a in range(1, 4) for b in range(1, 4) if a != b]
OMEGA = [(a, b) for a in POINTS for b in POINTS if a != b]
OPERATORS = ((1, 0), (2, 0))  # e1 phi, e2 phi; right dimension one
RIGHT = 1


# ---- small F2 helpers (as in codex-14-8-schluss/binary.py)
def bits(word):
    while word:
        bit = word & -word
        yield bit.bit_length() - 1
        word ^= bit


def dot(left, right):
    return bin(left & right).count("1") & 1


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


def reduce_coords(value, pivots):
    coords = 0
    for pivot in sorted(pivots, reverse=True):
        if value >> pivot & 1:
            value ^= pivots[pivot]
            coords |= 1 << pivot
    return value, coords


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


def gf128(left, right):
    value = multiply(left, right)
    while value.bit_length() > 7:
        value ^= 0b10000011 << (value.bit_length() - 8)
    return value


GF_INV = [0] + [next(b for b in range(1, 128) if gf128(a, b) == 1) for a in range(1, 128)]


# ---- pencils (codex projected.py)
def pencil_spaces(size):
    for a, b in combinations(range(1, 1 << (2 * size)), 2):
        c = a ^ b
        if c < b:
            continue

        def transform(row, x, y):
            return sum(combine((row >> (2 * i)) & 3, (x, y)) << (2 * i) for i in range(size))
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


def two_points(pencil):
    """p with L(p phi) = z0 * (one T), q with L(q phi) = z1 * (one T)."""
    p = q = None
    for a in (1, 2, 3):
        entries = [combine(a, [(row >> (2 * i)) & 3 for i in range(2)]) for row in pencil]
        nonzero = [e for e in entries if e]
        if len(nonzero) == 1 and nonzero[0] == 1:
            p = a
        if len(nonzero) == 1 and nonzero[0] == 2:
            q = a
    return p, q


def pure_and_blocks(pencil):
    pure, options = [], set()
    for p in POINTS:
        pure_right = kernel((1 << j for a, j in OPERATORS if cross(p, a)), RIGHT)
        for v in pure_right:
            pure.extend(tensor(p << (3 * i), v << (RIGHT * j), 2 * RIGHT)
                        for i in range(2) for j in range(2))
        right_basis = basis(pure_right)
        for x in range(1 << RIGHT):
            if remainder(x, right_basis) != x:
                continue
            for y in range(1 << RIGHT):
                if remainder(y, right_basis) != y:
                    continue
                columns = [tensor((x >> j & 1) | ((y >> j & 1) << 1), cross(p, a), 3)
                           for a, j in OPERATORS]
                rows = transpose(columns, 6)
                signature = tuple(sum(((r0 >> i & 1) | ((r1 >> i & 1) << 1)) << (2 * i)
                                      for i in range(len(OPERATORS)))
                                  for r0, r1 in zip(rows[:3], rows[3:]))
                encoded = tuple({0: 0, pencil[0]: 1, pencil[1]: 2,
                                 pencil[0] ^ pencil[1]: 3}.get(row) for row in signature)
                if None in encoded or not any(encoded):
                    continue
                first = tensor(p, x | (y << RIGHT), 2 * RIGHT)
                second = tensor(p << 3, x | (y << RIGHT), 2 * RIGHT)
                y0 = sum((v & 1) << i for i, v in enumerate(encoded))
                y1 = sum((v >> 1) << i for i, v in enumerate(encoded))
                e0 = y0 | (y1 << 6)
                e1 = e0 << 3
                for kind, products, errors in (("first", (first,), (e0,)),
                                               ("second", (second,), (e1,)),
                                               ("sum", (first ^ second,), (e0 ^ e1,)),
                                               ("pair", (first, second), (e0, e1))):
                    options.add((p, x | (y << 1), kind, products, errors))
    return basis(pure), sorted(options)


def left_catalog(pencil, pure, p, q):
    normal = cross(p, q)
    result, dropped = [], 0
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
                              for i in range(len(OPERATORS)))
                lifts[value] = t | (s << 6)
        assert len(lifts) == 64
        for right in range(1, 1 << (2 * RIGHT)):
            x, y = split(right, RIGHT)
            value = tuple(times(cross(a, pt) | (cross(b, pt) << 3),
                                (x >> j & 1) | ((y >> j & 1) << 1))
                          for pt, j in OPERATORS)
            if value not in lifts:
                continue
            # x = phi(B_0), y = phi(B_1) with rho_t(z) = B_0 z0 + B_1 z1 and
            # ell_t(z) = a z0 + b z1.  W_{p phi} = z0 T_p kills the z1^2 term
            # (b x p) phi(B_1), W_{q phi} = z1 T_q kills (a x q) phi(B_0):
            # (F2) x != 0 => a in <q>, y != 0 => b in <p>.
            if "f2" in FAULTS:  # counter-check: crossed pairing
                bad = (x and b != p) or (y and a != q)
            else:
                bad = (x and a != q) or (y and b != p)
            if bad and not CODEX:
                dropped += 1
                continue
            # L_*(z) (N . ell_t(z)) = (x z0 + y z1)(N.a z0 + N.b z1) = z0 z1 chi_t
            chi = (x & dot(normal, b)) ^ (y & dot(normal, a))
            if "chi" in FAULTS:  # counter-check: crossed pairing
                chi = (x & dot(normal, a)) ^ (y & dot(normal, b))
            if CODEX:
                chi = 0
            word = tensor(a | (b << 3), right, 2 * RIGHT)
            result.append((remainder(word, pure), lifts[value], cross(a, b), a | (b << 3), chi))
    return result, dropped


def generic_full_rank(left_slices, key_count):
    width = 6 if key_count == 4 else 3 if key_count == 2 else 0
    if not width:
        return True
    pivots = {}
    for i in range(1, key_count):
        for a in bits(left_slices[i]):
            v = [((a >> k & 1) | ((a >> (k + 3) & 1) << 1)) if i >> j & 1 else 0
                 for j in range(width // 3) for k in range(3)]
            for col in range(width):
                value = v[col]
                if not value:
                    continue
                if col not in pivots:
                    inv = GF_INV[value]
                    pivots[col] = [gf128(inv, entry) for entry in v]
                    if len(pivots) == width:
                        return True
                    break
                v = [x ^ gf128(value, y) for x, y in zip(v, pivots[col])]
    return False


def joint_rank(target_rank, groups, keys):
    joined, labels = [], []
    normal_sets = [0] * 4
    left_slices = [0] * 4
    chi_seen = False
    for i, key in enumerate(keys):
        if key not in groups:
            continue
        g = groups[key]
        labels.append(i)
        normal_sets[i] = g["normals"]
        left_slices[i] = g["left"]
        if key >> 24 & 1:
            chi_seen = True
        joined.append(g["reference"] | (i << 36))
        joined.extend(g["diff"])
    if not CODEX and not chi_seen:
        return False
    for f in range(1, len(keys)):
        support = 0
        for i in range(1, len(keys)):
            if bin(f & i).count("1") & 1:
                support |= normal_sets[i]
        limit = 2 if "onenormal" in FAULTS else 1  # counter-check: two normals count as one
        if 1 <= bin(support).count("1") <= limit:
            return False
    if "rank" in FAULTS:  # counter-check: one target direction less
        target_rank -= 1
    return (len(basis(joined)) - len(basis(labels)) == target_rank
            and generic_full_rank(left_slices, len(keys)))


def test_blocks(rows, targets, blocks):
    yr = basis(v for b in blocks for v in b[3])
    er = basis(e for b in blocks for e in b[4])
    profiles = basis(((e >> i) & 1) | (((e >> (6 + i)) & 1) << 1)
                     for b in blocks for e in b[4] for i in range(6))
    if len(profiles) < 2:
        return None
    tr = basis(remainder(t, yr) for t in targets)
    groups, reachable = {}, []
    for product, error, normal, left, chi in rows:
        product = remainder(product, yr)
        product, coords = reduce_coords(product, tr)
        error = remainder(error, er)
        key = product | (error << 12) | (chi << 24)
        g = groups.setdefault(key, {"normals": 0, "left": 0, "reference": coords, "diff": []})
        g["normals"] |= 1 << normal
        g["left"] |= 1 << left
        g["diff"].append(coords ^ g["reference"])
        reachable.append(coords)
    if len(basis(reachable)) != len(tr):
        return False
    rank = len(tr)
    if joint_rank(rank, groups, [0]):
        return True
    nonzero = [k for k in groups if k]
    for k in nonzero:
        if joint_rank(rank, groups, [0, k]):
            return True
    for k1, k2 in combinations(nonzero, 2):
        if joint_rank(rank, groups, [0, k1, k2, k1 ^ k2]):
            return True
    return False


def main():
    print("pencil p q block-options omega-rows dropped-by-F2 block-sets passing")
    total = [0, 0]
    for pencil in pencil_spaces(len(OPERATORS)):
        if not valid_at_omega(pencil, len(OPERATORS)):
            continue
        p, q = two_points(pencil)
        pure, options = pure_and_blocks(pencil)
        if (p is None or q is None) and not CODEX:
            print(*pencil, "-", "-", len(options), "no two-point normal form")
            continue
        rows, dropped = left_catalog(pencil, pure, p or 1, q or 2)
        targets = [remainder(tensor(pt, 1 << (RIGHT + j), 2 * RIGHT)
                             ^ tensor(pt << 3, 1 << j, 2 * RIGHT), pure)
                   for pt in (1, 2, 4) for j in range(RIGHT)]
        at_p = [o for o in options if o[0] == p]
        at_q = [o for o in options if o[0] == q]
        if CODEX:
            pairs = [(o,) for o in options] + list(combinations(options, 2))
        elif "blocks" in FAULTS:
            pairs = list(combinations(options, 2))
        else:
            pairs = [(bp, bq) for bp in at_p for bq in at_q]
        sets = passing = 0
        for pair in pairs:
            result = test_blocks(rows, targets, pair)
            if result is None:
                continue
            sets += 1
            if result:
                passing += 1
                print("PASS", *pencil, [(b[0], b[1], b[2]) for b in pair])
        total[0] += sets
        total[1] += passing
        print(*pencil, p, q, len(options), len(rows), dropped, sets, passing)
    print("total block-sets", total[0], "passing", total[1])


if __name__ == "__main__":
    main()
