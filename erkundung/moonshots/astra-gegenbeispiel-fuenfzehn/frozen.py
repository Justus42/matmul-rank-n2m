"""Transporters forced by the unchanged parts of the nine windows."""
from windows import windows, comp, induced, read, basis, span, rows, bits


def tensor(p, x):
    return sum(x << (15*j) for j in bits(p))


def path(u, v):
    p, q = (sum(((u >> (2*i+c)) & 1) << i for i in range(3)) for c in range(2))
    y, x = rows(v, 2, 15)
    return tensor(p, x) | tensor(q, y) << 45 | tensor(p ^ q, x ^ y) << 90


def group(B, p, c):
    pivots = {b.bit_length(): (b, 0) for b in B}
    for j in range(15):
        x = 1 << j
        a = tensor(p, x) << (45*c)
        while a:
            i = a.bit_length()
            if i not in pivots:
                pivots[i] = a, x
                break
            b, y = pivots[i]
            a ^= b
            x ^= y
        else:
            yield x


def kernel(equations):
    pivots = {x.bit_length()-1: x for x in basis(equations)}
    for j in range(45):
        if j not in pivots:
            y = 1 << j
            for k in sorted(pivots):
                if (pivots[k] & y).bit_count() % 2:
                    y ^= 1 << k
            yield y


def check(F, fixed):
    B = basis(path(u, v) for u, v, _ in fixed)
    pure = [(p, c, x) for p in range(1, 8) for c in range(3) for x in group(B, p, c)]
    assert len(basis(tensor(p, x) << (45*c) for p, c, x in pure)) == len(B)
    T = list(kernel(tensor(f, x) for p, _, x in pure for f in range(1, 8)
                    if not (p & f).bit_count() % 2))
    k = len(basis(x for t in T for x in rows(t, 3, 15)))
    axes = {}
    for t in span(T):
        a = rows(t, 3, 15)
        if len(basis(a)) == 1:
            axes[sum(1 << i for i, x in enumerate(a) if x)] = max(a)
    h = len(axes)
    assert len(basis(axes.values())) == h
    assert len(basis(axes)) == min(3, h)
    # The window is f(p)=0 after choosing one of the three colors as first.
    normal, = [a for a in range(1, 64) if all(not (a & u).bit_count() % 2 for u in F)]
    f = sum(1 << i for i, x in enumerate(rows(normal, 3, 2)) if x)
    assert len(set(rows(normal, 3, 2)) - {0}) == 1
    assert all((p & f).bit_count() % 2 for p in axes)
    return len(B), len(T), k, h, min(len(T)-2, (k+1)//3)


if __name__ == "__main__":
    open_ids = '0.1 0.5 0.6 0.9 2.1 2.2 2.7 2.9 2.10'.split()
    results = {}
    for name, source, l, d, F, *_ in windows():
        if name in open_ids:
            products = comp(induced(read(source), l, d), 0)
            results[name] = check(F, [t for t in products if t[0] not in F])
    print('window b t k h n_max')
    for name in open_ids:
        print(name, *results[name])
