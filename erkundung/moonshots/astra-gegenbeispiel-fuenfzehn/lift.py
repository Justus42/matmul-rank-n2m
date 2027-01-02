"""Generate the four-component lift test for window 0.1, n=5."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from frozen import basis, comp, group, induced, kernel, path, read, rows, span, tensor, windows
from projected import mul, reduce_rows


def fixed_groups():
    name, src, l, d, F, *_ = next(w for w in windows() if w[0] == '0.1')
    assert set(F) == {u for u in range(1, 64) if not u & 16}
    fixed = [(u, v) for u, v, _ in comp(induced(read(src), l, d), 0) if u not in F]
    assert all(v >> 15 == 0 for u, v in fixed)
    B = basis(path(u, v) for u, v in fixed)
    pure = [(p, c, x) for p in range(4, 8) for c in (1, 2) for x in group(B, p, c)]
    assert len(basis(tensor(p, x) << (45*c) for p, c, x in pure)) == len(B) == 19
    T = list(kernel(tensor(f, x) for p, _, x in pure for f in range(1, 8)
                    if not (p & f).bit_count() % 2))
    axes = [t for t in span(T) if len(basis(rows(t, 3, 15))) == 1]
    assert sorted(sum(1 << i for i, x in enumerate(rows(t, 3, 15)) if x)
                  for t in axes) == [4, 5, 6]
    Z = basis(axes + T)[3:]
    assert len(Z) == 4 and len(basis(x for t in axes + Z for x in rows(t, 3, 15))) == 15
    groups = defaultdict(list)
    for p, c, x in pure:
        # All exterior points have top bit one in the original coordinates.
        value = sum(((rows(t, 3, 15)[2] & x).bit_count() % 2) << j
                    for j, t in enumerate(Z))
        value |= (sum((max(rows(t, 3, 15)) & x).bit_count() for t in axes) % 2) << 4
        groups[p-4, c].append(value)
    return {k: sum(1 << x for x in span(v)) for k, v in groups.items()}


def pack(p, q):
    return [((p >> i) & 1) + 2*((q >> i) & 1) for i in range(3)]


def cross(l, z):
    return tuple(mul(l[i], z[j]) ^ mul(l[j], z[i]) for i, j in ((1, 2), (2, 0), (0, 1)))


def outer(p, x):
    return sum(x << (6*i) for i in range(6) if p >> i & 1)


def projected_path(p, q, x, y):
    return outer(p, x) | outer(q, y) << 18 | outer(p ^ q, x ^ y) << 36


def outside(q):
    return q.bit_count() % 2


def contains(B, x):
    for a in sorted(B, reverse=True):
        x = min(x, x ^ a)
    return x == 0


def candidates(data):
    # Two distinct p at s=0 give independent equations for the two unknowns.
    equations = set()
    for p, q, x, y, l, v, Z in data:
        if p and p == x and outside(q):
            i, j = [a for a in range(3) if p >> a & 1]
            equations.add(tuple(mul(v[k], l[i]*(k == j) ^ l[j]*(k == i)) for k in range(2)))
    result = {}
    for r, t in product(equations, repeat=2):
        if [x % 2 for x in r] == [x % 2 for x in t]:
            continue
        for u, v in product(range(8), repeat=2):
            R = reduce_rows([r+(u,), t+(v,)])
            key = R[0][-1], R[1][-1]
            # Solve the same system over F2 at zero. No field specialization needed.
            A = reduce_rows([[x % 2 for x in row] for row in (r+(u,), t+(v,))])
            shift = A[0][-1] + 2*A[1][-1]
            previous = result.setdefault(key, shift)
            assert previous == shift
    return result


def narrow(U):
    # Enlarge B0 independently on the axis and complement coordinates.
    B = basis([outer(p, x) << j for p in (1, 2, 4, 7) for x in (p, 8*p)
         if p != 7 or x == 56 for j in (18, 36)])
    while True:
        spaces = {(p, f): basis(B + [projected_path(*r) for r in U
                                     if r[0] == p and outside(r[1]) == f])
                  for p in (3, 5, 6) for f in range(2)}
        V = [r for r in U if contains(spaces[r[0], 1-outside(r[1])] if r[0] else B,
                                      projected_path(*r))]
        if U == V:
            return U
        U = V


def lifts(lam):
    data = []
    for p, q in product(range(8), repeat=2):
        if not (p | q) or outside(p):
            continue
        l = pack(p, q)
        Z = defaultdict(list)
        for z, w in product(range(8), repeat=2):
            Z[cross(l, pack(z, w))].append((z, w))
        for x, y in product(range(8), repeat=2):
            v = pack(x, y)
            if not any(cross(l, [mul(a, b) for a, b in zip(lam, v)])):
                data.append((p, q, x, y, l, v, Z))
    C = candidates(data)
    assert len(C) == (448 if lam[-1] == 1 else 176)
    tau = [outer(1 << i, 8 << j) ^ outer(8 << i, 1 << j)
           for i, j in product(range(3), repeat=2)]
    fixed = [outer(p, x) for i in (1, 2, 4) for p in (i, 8*i) for x in (i, 8*i)]
    for (a, b), shift in sorted(C.items()):
        U = narrow([(p, q, x+8*z, y+8*w) for p, q, x, y, l, v, Z in data
                    for z, w in Z[cross(l, [mul(a, v[0]), mul(b, v[1]), 0])]])
        Q = basis([outer(p | q << 3, (x & 7) | ((y & 7) << 3)) for p, q, x, y in U] + fixed)
        if len(basis(Q+tau)) > len(Q):
            continue
        if len({p for p, q, x, y in U if p and outside(q) and (x & 7) == p}) < 2:
            continue
        assert all(not p or outside(q) or q in (0, p) or not (x | y) for p, q, x, y in U)
        yield shift, U


@lru_cache(None)
def decompose(p, q, y):
    # Return the unique coefficients of the exterior squares modulo p tensor A.
    choices = []
    for a in range(16):
        v = outer(q, y)
        for i, k in enumerate((1, 2, 4, 7)):
            if a >> i & 1:
                v ^= outer(k, k)
        if v in [outer(p, z) for z in range(8)]:
            choices.append(a)
    assert len(choices) <= 1
    return choices[0] if choices else None


def mask(p, q, x, y, at_zero):
    a = decompose(p, q, y)
    b = decompose(p, p ^ q, x ^ y)
    assert at_zero in (0, p)
    if a is not None and b is not None:
        return a | (b << 4) | (256 if at_zero else 0)


def emit(L, groups, order):
    print(len(L))
    for c in (1, 2):
        for i in order:
            print(groups[i, c])
    records = defaultdict(lambda: [set() for _ in L])
    for i, (shift, U) in enumerate(L):
        for p, q, x, y in U:
            if not p or not outside(q):
                continue
            r = mask(p, q, x & 7, y & 7, x & 7)
            s = mask(p, q, x >> 3, y >> 3, (x >> 3) ^ (x & shift))
            if r is not None and s is not None:
                records[p, q, r][i].add(s)
    print(len(records))
    for (p, q, r), options in sorted(records.items()):
        assert all(len(s) <= 2 for s in options)
        print(p, q, r, *[z for s in options for z in sorted(s)+[-1]*(2-len(s))])


groups = fixed_groups()
emit(list(lifts((1, 1, 1))), groups, (0, 1, 2, 3))
twisted = list(lifts((1, 1, 3)))
for order in ((0, 1, 2, 3), (0, 2, 1, 3), (1, 2, 0, 3)):
    emit(twisted, groups, order)
# The substitution s -> s/(1+s) interchanges the last two fixed colors.
swapped = {(p, 3-c): value for (p, c), value in groups.items()}
for order in ((0, 1, 2, 3), (0, 2, 1, 3), (1, 2, 0, 3)):
    emit(twisted, swapped, order)
