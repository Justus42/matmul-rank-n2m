"""Binary Q11 control. Quotient and completion after codex-gf3/bau.py
and chatgpt-f108-zertifikat.md §3, implemented here with binary row masks.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# A point, B point, weight. C is A xor B. Grouped by normal 1,...,7.
CORE = (
    (6, 2, 1),
    (5, 1, 2),
    (3, 7, 3), (7, 3, 1), (7, 3, 2),
    (3, 1, 3),
    (5, 2, 1), (5, 7, 3), (7, 2, 1), (7, 5, 3),
    (6, 1, 1), (7, 1, 1), (7, 1, 2),
    (3, 5, 3), (5, 3, 1), (5, 3, 2), (6, 3, 1),
)


def xor(rows):
    result = 0
    for row in rows:
        result ^= row
    return result


def bit(x, j):
    return x >> j & 1


def eliminate(rows):
    """Gauss-Jordan with first nonzero bit as pivot, maintaining row order of basis."""
    basis = {}
    chosen = []
    for i, x in enumerate(rows):
        for j, b in basis.items():
            if bit(x, j):
                x ^= b
        if not x:
            continue
        k = (x & -x).bit_length() - 1
        for j, b in basis.items():
            if bit(b, k):
                basis[j] ^= x
        basis[k] = x
        chosen.append(i)
    return basis, chosen


def quotient():
    ell = len(CORE)
    stars = {}
    for i, (g, h, a) in enumerate(CORE):
        rho, s = 1 << i, 1 << (i + ell)
        for c, (point, row) in enumerate(((g, s), (h, rho), (g ^ h, rho ^ s))):
            stars.setdefault((c, point), []).append((row, a))
    relations = []
    for star in stars.values():
        relations.extend(xor(x for x, a in star if bit(a, k)) for k in range(2))
    basis, _ = eliminate(relations)
    free = [i for i in range(2 * ell) if i not in basis]
    assert len(free) == 16
    images = [sum(bit(basis.get(i, 1 << i), j) << k for k, j in enumerate(free))
              for i in range(2 * ell)]
    assert all(xor(x for i, x in enumerate(images) if bit(r, i)) == 0 for r in relations)
    print('rank N', len(basis), 'm', len(free))
    return len(free), images[:ell], images[ell:]


def outer(x, y, width):
    return sum(y << (i * width) for i in range(x.bit_length()) if bit(x, i))


def matrix(x, n, m):
    return [[str(bit(x, i*m + j)) for j in range(m)] for i in range(n)]


def build():
    m, rho, s = quotient()
    assert all(a and b and a != b for a, b in zip(rho, s))
    pairs = [((g, b), (h, a), (g ^ h, a ^ b))
             for (g, h, _), a, b in zip(CORE, rho, s)]
    colors = list(zip(*pairs))
    rows = [outer(g, a, m) for (g, _, _), a in zip(CORE, rho)]
    corners = [[outer(x, y, m) for x, y in color] for color in colors]
    choices = [eliminate(c)[1] for c in corners]
    for c, indices in zip(corners, choices):
        rows.extend(c[i] for i in indices)
    n = 3*m
    assert len(rows) == n
    inv, _ = eliminate(x | (1 << (n+i)) for i, x in enumerate(rows))
    dual = [sum(bit(inv[k], n+j) << k for k in range(n)) for j in range(n)]
    assert all((x & y).bit_count() % 2 == (i == j)
               for i, x in enumerate(rows) for j, y in enumerate(dual))
    print('P', list(map(len, choices)), 'dim U', n)

    products = []

    def emit(u, v, w):
        assert u and v and w
        products.append(dict(u=matrix(u, 3, 2), v=matrix(v, 2, m), w=matrix(w, 3, m)))

    for i, (g, h, _) in enumerate(CORE):
        emit(outer(g, 1, 2) ^ outer(h, 2, 2), rho[i] | s[i] << m, dual[i])
    j = len(CORE)
    split = ((1, 3, 3, 2), (3, 1, 2, 3), (1, 1, 2, 2))
    for color, c, indices, (u, v, uu, vv) in zip(colors, corners, choices, split):
        for i in indices:
            x, y = color[i]
            d = dual[j]
            z = xor(dual[t] for t, b in enumerate(c) if (b & d).bit_count() % 2)
            emit(outer(x, u, 2), outer(v, y, m), d)
            emit(outer(x, uu, 2), outer(vv, y, m), d ^ z)
            j += 1
    assert j == n and len(products) == 79
    name = '3x2x16-r79-gf2-codex'
    header = dict(format_version=1, id=name, n=3, k=2, m=m, rank=len(products),
                  ring='GF(2)', origin=dict(source='codex-f2/bau.py', method='Q11'))
    data = json.dumps(header, indent=2)[:-2] + ',\n  "products": [\n'
    data += ',\n'.join('    ' + json.dumps(t, separators=(',', ':')) for t in products)
    (ROOT / (name + '.json')).write_text(data + '\n  ]\n}\n')


if __name__ == '__main__':
    build()
