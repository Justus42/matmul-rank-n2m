"""Exact measurements. Run with Python 3.10+ and NumPy."""
import json
from collections import Counter
from functools import cache
from pathlib import Path
from random import Random
from time import monotonic

import numpy as np

HERE = Path(__file__).resolve().parent


def hk(m):
    k = 6 if m == 3 else m
    path = HERE.parents[1] / "verfahren" / f"3x2x{k}-r{5*k}-hk71.json"
    terms = json.loads(path.read_text())["products"][:5*m]
    return tuple(np.array([t[key] for t in terms], dtype=int)[:, :, :m]
                 for key in "uvw")


def indices(x):
    while x:
        yield (x & -x).bit_length() - 1
        x &= x - 1


def pack(a):
    return sum(int(x % 2) << i for i, x in enumerate(a.flat))


def unpack(s, m):
    return tuple(np.array([[(term[k] >> i) & 1 for i in range(h*w)]
                           for term in s]).reshape(-1, h, w)
                 for k, (h, w) in enumerate(((3, 2), (2, m), (3, m))))


def hk4():
    # M2 appendix A, binary row-major masks
    uv = []
    for i, x in enumerate((1, 4, 16, 21)):
        y = (4, 16, 21, 1)[i]
        a, b = 1 << i, 1 << ((i+1) % 4)
        d, e = x ^ y, a ^ b
        if i % 2:
            uv.extend([(3*x, a*16), (x, a*17), (2*d, 16*e), (d, e),
                       (x ^ (2*y), b+16*a)])
        else:
            uv.extend([(2*x, a*17), (3*x, a), (2*x ^ y, a+16*b),
                       (2*d, 16*e), (d, e)])
    rows = []
    for i in range(6):
        for j in range(8):
            lhs = sum(((a >> i) & (b >> j) & 1) << t
                      for t, (a, b) in enumerate(uv))
            rhs = 1 << (4*(i//2)+j%4) if i%2 == j//4 else 0
            rows.append(lhs | (rhs << 20))
    for i in range(20):
        pivot = next(r for r in rows[i:] if r >> i & 1)
        rows.remove(pivot)
        rows = [r ^ pivot if r >> i & 1 else r for r in rows]
        rows.insert(i, pivot)
    return [(a, b, r >> 20) for (a, b), r in zip(uv, rows)]


@cache
def tensor(a, b, c, m):
    return sum(c << ((2*m*i+j)*3*m) for i in indices(a) for j in indices(b))


def standard(m):
    return [(1 << (2*i+k), 1 << (k*m+j), 1 << (i*m+j))
            for i in range(3) for j in range(m) for k in range(2)]


def profile(s, m):
    result = target = 0
    for a, b, c in standard(m):
        target ^= tensor(a, b, c, m)
    for a, b, c in s:
        result ^= tensor(a, b, c, m)
    if result != target:
        raise ValueError("binary Brent")
    counts = Counter()
    for a, b, c in s:
        x, y = a & 21, (a >> 1) & 21
        u, v = b % (1 << m), b >> m
        counts[len({0, x, y})-1, len({0, u, v})-1] += 1
    ab, ba, both = counts[1, 2], counts[2, 1], counts[2, 2]
    return ba+both-m, ab+both-m, ab, ba


def step(s, rng, plus):
    # Group by shared factor. Prefer pair reductions.
    seen, pairs = {}, []
    for i, term in enumerate(s):
        for k, x in enumerate(term):
            group = seen.setdefault((k, x), [])
            for j in group:
                for d in ((k+1) % 3, (k+2) % 3):
                    if term[d] == s[j][d]:
                        z = 3-k-d
                        t = list(s.pop(i))
                        t[z] ^= s[j][z]
                        if t[z]:
                            s[j] = tuple(t)
                        else:
                            s.pop(j)
                        return
                pairs.append((i, j, k))
            group.append(i)
            if len(group) >= 3:
                for d in ((k+1) % 3, (k+2) % 3):
                    pivots = {}
                    for j in group:
                        v, mask = s[j][d], 1 << j
                        while v in pivots:
                            w, u = pivots[v]
                            v, mask = v ^ w, mask ^ u
                        if v:
                            pivots[v] = v, mask
                        else:
                            z = 3-k-d
                            for h in indices(mask ^ (1 << j)):
                                t = list(s[h])
                                t[z] ^= s[j][z]
                                s[h] = tuple(t)
                            s.pop(j)
                            s[:] = [t for t in s if all(t)]
                            return
    if plus or not pairs:
        i, j = rng.sample(range(len(s)), 2)
        k = rng.randrange(3)
    else:
        i, j, k = rng.choice(pairs)
    x, y = list(s[i]), list(s[j])
    # Split off the difference before flipping if factors differ.
    if x[k] != y[k]:
        extra = x.copy()
        extra[k] ^= y[k]
        s.append(tuple(extra))
        x[k] = y[k]
    d = (k+rng.choice((1, 2))) % 3
    x[d] ^= y[d]
    y[3-k-d] ^= x[3-k-d]
    s[i], s[j] = tuple(x), tuple(y)
    if not all(x) or not all(y):
        s[:] = [t for t in s if all(t)]


def search(m, deadline, limit, naive):
    rng = Random(7100+m)
    start = hk4() if m == 4 else [tuple(map(pack, t)) for t in zip(*hk(3))]
    s, found = (standard(m) if naive else start.copy()), {}
    last = 0
    pool = [start]
    for i in range(limit):
        if monotonic() >= deadline:
            break
        if len(s) == 5*m:
            key = tuple(sorted(s))
            if key not in found:
                found[key] = profile(key, m)
            last = i
        if len(s) > (6*m+2 if naive else 5*m+2) or i-last > (1500 if naive else 400):
            s = standard(m) if naive else list(rng.choice(pool))
            last = i
        if i % 1000 == 0:
            pool = list(found)
        step(s, rng, rng.random() < (0.4 if len(s) == 5*m else (0.0004 if naive else 0.008)))
    print("walk", m, "standard" if naive else "HK", i+1, len(found))
    return found


def walks():
    deadline = monotonic()+1200
    results = {}
    for m in (3, 4):
        found = {}
        for naive, steps in [(False, 250000), (True, 3000000)]:
            if monotonic() >= deadline:
                break
            found.update(search(m, deadline, steps, naive))
        results[m] = found
    return results


@cache
def field(p):
    # Binary data embed into GF(256), polynomial x^8+x^4+x^3+x+1.
    size = 256 if p == 2 else p
    values = np.arange(size)
    if p == 2:
        add = np.bitwise_xor.outer(values, values)
        mul = np.zeros_like(add)
        for i in range(1, size):
            row = mul[i//2] << 1
            mul[i] = row ^ ((row >> 8)*0x11b) ^ ((i & 1)*values)
    elif p == 81:
        # GF(3^4), x^4 + x + 2, ternary digits in ascending order.
        powers = 3**np.arange(4)
        digits = values[:, None] // powers % 3
        add = ((digits[:, None] + digits) % 3) @ powers
        prod = np.zeros((7, size, size), dtype=int)
        for i in range(4):
            for j in range(4):
                prod[i+j] += np.outer(digits[:, i], digits[:, j])
        for k in (6, 5, 4):
            prod[k-4] += prod[k]
            prod[k-3] -= prod[k]
        mul = np.einsum("ijk,i->jk", prod[:4] % 3, powers)
    else:
        add = np.add.outer(values, values) % p
        mul = np.multiply.outer(values, values) % p
    inv = (mul == 1).argmax(axis=1)
    assert np.all(mul[values[1:], inv[1:]] == 1)
    neg = (add == 0).argmax(axis=1)
    return add, mul, inv, neg


def rank(rows, p):
    add, mul, inv, neg = field(p)
    a = rows.copy()
    k = 0
    for j in range(a.shape[1]):
        hits = np.flatnonzero(a[k:, j])
        if len(hits):
            i = k + hits[0]
            a[[k, i]] = a[[i, k]]
            factors = mul[a[k+1:, j], neg[inv[a[k, j]]]]
            a[k+1:] = add[a[k+1:], mul[factors[:, None], a[k]]]
            k += 1
            if k == len(a):
                break
    return k


def brent(terms, p):
    a, b, c = (x % p for x in terms)
    r, n, m = c.shape
    assert a.shape == (r, n, 2) and b.shape == (r, 2, m)
    assert all(x.any(axis=(1, 2)).all() for x in (a, b, c))
    e = c.reshape(r, n*m)
    blocks = np.einsum("tia,tbj->abijt", a, b).reshape(2, 2, n*m, r) % p
    expected = np.eye(2, dtype=int)[:, :, None, None]*np.eye(n*m, dtype=int)
    if not np.array_equal(blocks @ e % p, expected):
        raise ValueError("Brent")
    return a, b, e, blocks


def samples(p):
    add, mul, inv, neg = field(p)
    rng = Random(2026)
    zs = rng.sample(range(len(add)), 3)
    generic = [rng.randrange(len(add)) for _ in range(3)]
    x, y, w = generic
    return [[0, 1, neg[1], 0],
            *[[neg[z], 1, neg[mul[z, z]], z] for z in zs],
            [x, y, w, neg[x]]]


def measure(terms, p):
    a, b, e, blocks = brent(terms, p)
    r, size = e.shape
    add, mul, inv, neg = field(p)
    def full(x):
        return np.any((x[:, :, 0, None]*x[:, None, :, 1] -
                       x[:, :, 1, None]*x[:, None, :, 0]) % p, axis=(1, 2))
    ua, ub = full(a), full(b.transpose(0, 2, 1))
    counts = np.bincount(2*ua+ub, minlength=4)
    result = [r, *counts]
    for mask in (ua, ub):
        ell = int(mask.sum())
        result.extend([ell, r+ell-2*size, ell-rank(e[mask], p)])
    for i, mat in enumerate(samples(p)):
        d = np.zeros((size, r), dtype=int)
        for coef, part in zip(mat, blocks.reshape(4, size, r)):
            d = add[d, mul[coef, part]]
        if p == 2:
            product = np.bitwise_xor.reduce(mul[d[:, :, None], e], axis=1)
        else:
            product = d @ e % p
        if product.any():
            raise ValueError("D_M E")
        result.append(rank(d.T, p))
        if not i:
            result.extend([sum(~d.any(axis=0)), rank(d.T[~(ua | ub)], p)])
    return tuple(map(int, result))


def frame(terms, p):
    """Apply inner shear and scale each A so g(a)=1."""
    A, B, E, _ = brent(terms, 3 if p == 81 else p)
    add, mul, inv, neg = field(p)
    rng = Random(911)
    for _ in range(1000):
        z, *g = rng.choices(range(len(add)), k=4)
        a = add[A[:, :, 0], mul[z, A[:, :, 1]]]
        ga = dot(a, np.array(g), p)
        if ga.all():
            a = mul[a, inv[ga, None]]
            b = mul[A[:, :, 1], inv[ga, None]]
            q = add[B[:, 1], mul[neg[z], B[:, 0]]]
            return a, b, B[:, 0], q, mul[E, ga[:, None]], np.array(g), z
    raise ValueError("no frame")


def dot(a, b, p):
    if p == 81:
        add, mul, *_ = field(p)
        if b.ndim == 1:
            return dot(a, b[:, None], p)[..., 0]
        result = np.zeros(a.shape[:-1]+(b.shape[1],), dtype=int)
        for i in range(b.shape[0]):
            result = add[result, mul[a[..., i, None], b[i]]]
        return result
    if p != 2:
        return a @ b % p
    mul = field(p)[1]
    if b.ndim == 1:
        return np.bitwise_xor.reduce(mul[a, b], axis=-1)
    return np.bitwise_xor.reduce(mul[a[..., None], b], axis=-2)


def outer(a, b, p):
    return field(p)[1][a[:, :, None], b[:, None, :]].reshape(len(a), -1)


def defects(terms, p):
    if p == 3:
        p = 81
    a, b, v, q, e, g, z = frame(terms, p)
    mul = field(p)[1]
    for i, x in enumerate((a, b)):
        for j, w in enumerate((v, q)):
            target = np.eye(e.shape[1], dtype=int)*(i == j)
            assert np.array_equal(dot(outer(x, w, p).T, e, p), target)
    y = (b == mul[a, dot(b, g, p)[:, None]]).all(axis=1)
    omega = ~y
    ell = int(omega.sum())
    r, size = e.shape
    aq = outer(a, q, p)
    cols = np.hstack((aq, outer(a, v, p)))[y]
    rho = ell-rank(e[omega], p)
    dim = rank(cols, p)
    delta_y = int(y.sum())-dim
    gamma = dim-2*(size-ell+rho)
    eps = rank(dot(e[omega], aq[omega].T, p), p)
    rho_q = q.shape[1]-rank(q[y], p)
    assert r+ell-2*size == 2*rho+delta_y+gamma and rho_q <= rho
    return rho, delta_y, gamma, eps, rho_q, z, g.tolist()


def show(label, terms, p):
    row = measure(terms, p)
    print(label, p, *row)
    if terms[0].shape[1] == 3 and row[6]:
        print("extra", *defects(terms, p), "Z OK, rho_q <= rho_C OK")


def report_search(results):
    examples = []
    for m, found in results.items():
        rows = Counter()
        for key, signature in found.items():
            terms = unpack(key, m)
            row = measure(terms, 2)
            assert signature == (row[6], row[9], row[2], row[3])
            rows[row] += 1
            if (row[6] or row[9]) and len(examples) < 3:
                examples.append(terms)
                print("witness", len(examples), key)
                show(f"W{len(examples)}", terms, 2)
        print("distribution", m, sorted(Counter(found.values()).items()))
        for row, count in sorted(rows.items()):
            print("group", m, count, *row)
    for m in range(3, 9):
        show(f"HK{m}", unpack(hk4(), 4) if m == 4 else hk(m), 2)
    return examples


def alpha(p):
    data = json.loads((HERE / "alphaevolve-245.json").read_text())
    u, v, w = [np.array(x).T * pow(2, -1, p) % p for x in data["arrays"]]
    return (u.reshape(32, 2, 4).transpose(0, 2, 1),
            w.reshape(32, 5, 2).transpose(0, 2, 1), v.reshape(32, 4, 5))


def comparison():
    # Five augmented rows. Reuse the three diagonal types of HK3.
    rows = np.vstack((np.eye(4, dtype=int), np.ones(4, dtype=int)))
    kinds = [0, 0, 1, 1, 2]
    # Each column sees its diagonal and three other rows.
    edges = [(i, j) for i in range(5) for j in range(i+1, 5)
             if kinds[i] != kinds[j] and (i, j) != (0, 4)]
    pairs = [(i, i) for i in range(5)] + edges
    pairs += [(j, i) for i, j in edges] + [(4, 0)]
    weights = {}
    for j in range(5):
        used = [i for i, k in pairs if k == j]
        missing, = set(range(5))-set(used)
        for i in used:
            w = np.zeros(4, dtype=int)
            if i < 4:
                w[i] = 1
            if missing < 4:
                w[missing] = 1 if i == 4 else -1
            weights[i, j] = w
    terms = {}
    for a, b, c in zip(*hk(3)):
        support = np.flatnonzero(b.any(axis=0))
        for i, j in pairs[:-1]:
            if not c[kinds[i], kinds[j]]:
                continue
            mapping = {kinds[i]: i, kinds[j]: j}
            if not set(support) <= mapping.keys():
                raise ValueError("nonlocal HK product")
            x, y = np.zeros((4, 2), int), np.zeros((2, 5), int)
            for k in support:
                x += np.outer(rows[mapping[k]], a[k])
                y[:, mapping[k]] = b[:, k]
            key = x.tobytes(), y.tobytes()
            out = terms.setdefault(key, (x, y, np.zeros((4, 5), int)))[2]
            out[:, j] += c[kinds[i], kinds[j]]*weights[i, j]
    products = list(terms.values())
    for k in np.eye(2, dtype=int):
        products.append((np.outer(rows[4], k), np.outer(k, np.eye(5, dtype=int)[0]),
                         np.outer(weights[4, 0], np.eye(5, dtype=int)[0])))
    assert len(products) == 33
    return tuple(map(np.array, zip(*products)))


def kauers():
    data = json.loads((HERE / "kauers-moosbauer-266.json").read_text())
    u, v, w = map(np.array, zip(*[[list(map(int, a.split())) for a in line.split(";")]
                                 for line in data["certificate"]]))
    return (u.reshape(56, 2, 6).transpose(0, 2, 1),
            w.reshape(56, 6, 2).transpose(0, 2, 1), v.reshape(56, 6, 6))


def pencil(terms):
    # Evaluate M+ and Err together, expanding b and b^f in the split pieces.
    a, b, v, q, e, g, shear = frame(terms, 2)
    _, mul, inv, _ = field(2)
    beta = dot(b, g, 2)
    omega = (mul[beta[:, None], a] != b).any(axis=1)
    ell = int(omega.sum())
    delta = len(e)+ell-2*e.shape[1]
    z = outer(a[omega], q[omega], 2)
    pieces = []
    for i in range(len(e)):
        if not omega[i]:
            pieces.append((i, beta[i], a[i]))
            continue
        u, w = [j for j in range(2, 5) if j != beta[i]][:2]
        for label, other in ((u, w), (w, u)):
            x = mul[inv[u ^ w], b[i] ^ mul[other, a[i]]]
            pieces.append((i, label, x))
    idx, labels, x = map(np.array, zip(*pieces))
    gx = dot(x, g, 2)
    assert gx.all() and g[2]
    base = outer(x, q[idx], 2).T
    pairing = dot(e[idx], z.T, 2)
    matrices = []
    for j in (0, 1):
        diff = mul[x[:, j], inv[gx]][:, None] ^ a[omega, j]
        mat = dot(base, mul[mul[labels[:, None], diff], pairing], 2)
        assert not dot(g, mat.reshape(3, -1), 2).any()
        matrices.append(mat)
    m0, m1 = matrices
    # More distinct evaluation points than the degree of any minor.
    h = ell-max(rank(m0 ^ mul[t, m1], 2) for t in range(ell+1))
    # Coefficient matrices of M(t)v(t), deg v <= d.
    previous = slope = 0
    counts = []
    for d in range(ell+1):
        blocks = np.kron(np.eye(d+2, d+1, dtype=int), m0)
        blocks ^= np.kron(np.eye(d+2, d+1, -1, dtype=int), m1)
        nullity = (d+1)*ell-rank(blocks, 2)
        counts.append(nullity-previous-slope)
        slope, previous = nullity-previous, nullity
        if slope == h and d >= 2:
            break
    assert min(counts) >= 0 and sum(counts) == h
    rho, _, gamma, eps, rho_q, *_ = defects(terms, 2)
    print("h", h, "indices", counts, "short", (2*counts[0]+counts[1])/delta,
          "X/Delta", (gamma+rho+rho_q+2*eps)/delta,
          "a >=", 2*(ell-q.shape[1])-h, "+ eta, Delta=1")


def restrict(terms, coeff, p):
    # Input X = H X', output Y' = Y[:3].
    a, b, c = terms
    h = np.vstack([np.eye(3, dtype=int), coeff])
    new = (h.T @ a % p, b, c[:, :3])
    keep = np.logical_and.reduce([x.any(axis=(1, 2)) for x in new])
    return tuple(x[keep] for x in new)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    results = walks()
    print("Brent and D_M E enforced; group: m count; named rows: label p")
    print("r n11 n12 n21 n22 ellA DA uA ellB DB uB rhoX zX rho11 conic[3] sl2")
    print("extra: rhoC deltaY gamma eps1 rhoQ shear g")
    for p in (2, 3, 101):
        print("M", p, np.array(samples(p)).tolist())
    examples = report_search(results)
    for p in (3, 101):
        show("AE", alpha(p), p)
        show("HK33", comparison(), p)
    for p in (3, 101):
        show("KM", kauers(), p)
    for i, t in enumerate(examples, 1):
        print(f"W{i}", end=" ")
        pencil(t)
    rng = Random(50)
    for i in (1, 2):
        coeff = rng.choices(range(-3, 4), k=3)
        print("row", coeff)
        for p in (3, 101):
            show(f"R{i}", restrict(alpha(p), coeff, p), p)


if __name__ == "__main__":
    main()
