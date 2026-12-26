"""Reconstruct the binary basis and check both relations and the subspace bound."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1] / "steigung-fuenf/pappus/3x2x16-r79-gf2.json"
M = 176
MASK = (1 << M) - 1
# Each line gives one right vector, first block in the low bits.
LIFTS = [
    "b064 7370 b129 916e 2860 804f 6481 8c84 4016 9b0b 2fd5",
    "6bef 7d60 cfeb 9849 e836 255c 1eac 50ef e113 d4cc f7ef",
    "a00a cc24 42f3 bdb7 365d a363 7bc5 eed5 3ebb 88f2 e631",
    "3191 ce77 bb5c 172a cd19 1a31 63a9 b99c 93c3 25a5 c5cf",
    "3180 bf13 ad9c bb30 49dd 65ea cd82 149c 1732 13ec 4629",
    "4791 bc99 a998 381e d544 9d87 0da4 f2fd 87f3 7480 1a4b",
    "7c01 4d88 d36f 6864 d21c f176 1fe3 46b2 6a28 a66c f4ed",
]
# (p,q,u,v), with u,v masks on the first four or last three lifts.
X = [(1,4,1,3), (1,5,10,0), (1,6,6,0), (1,7,14,0),
     (1,4,0,2), (1,5,3,9), (2,4,15,1), (2,5,15,9)]
Y = [(2,1,1,2), (2,6,1,6), (5,1,5,2), (5,6,5,6)]


def require(ok, label):
    if not ok:
        raise ValueError(label)


def bits(x):
    while x:
        low = x & -x
        yield low.bit_length() - 1
        x ^= low


def combine(mask, vectors):
    result = 0
    for i in bits(mask):
        result ^= vectors[i]
    return result


def pack(values, width):
    return sum(x << (width*i) for i, x in enumerate(values))


def outer(p, u, width=M):
    return sum(u << (width*i) for i in bits(p))


def reduce(x, pivots):
    mask = 0
    while x and x.bit_length() in pivots:
        y, coeff = pivots[x.bit_length()]
        x ^= y
        mask ^= coeff
    return x, mask


def eliminate(columns):
    pivots = {}
    relations = []
    for i, col in enumerate(columns):
        x, mask = reduce(col, pivots)
        mask ^= 1 << i
        if x:
            pivots[x.bit_length()] = x, mask
        else:
            relations.append(mask)
    return pivots, relations


def basis(columns):
    return [x for x, _ in eliminate(columns)[0].values()]


def orthogonal(equations, width):
    """Solve the homogeneous system, one vector per free variable."""
    rows = sorted(basis(equations))
    used = {x.bit_length()-1 for x in rows}
    for j in range(width):
        if j not in used:
            y = 1 << j
            for x in rows:
                if (y & x).bit_count() % 2:
                    y ^= 1 << (x.bit_length()-1)
            yield y


def build():
    def binary(values):
        return pack((int(x) % 2 for x in values), 1)

    block = []
    for term in json.loads(BASE.read_text(encoding="utf-8"))["products"]:
        p, q = map(binary, zip(*term["u"]))
        v, u = map(binary, term["v"])
        block.append((p, q, u, v))
    require(len(block) == 79, "base length")
    old = [(p, q, u << (16*i), v << (16*i))
           for i in range(11) for p, q, u, v in block]
    lifts = [pack((int(z, 16) for z in line.split()), 16) for line in LIFTS]
    require(len(basis(lifts)) == 7, "lift rank")
    extra = [(p, q, combine(u, data), combine(v, data))
             for group, data in [(X, lifts[:4]), (Y, lifts[4:])]
             for p, q, u, v in group]
    # Remove products 5 and 15 in blocks 1 and 2 (one-based).
    require(all(p and q and p != q for p, q, _, _ in (old[4], old[79+14])), "exchange")
    rows = [r for i, r in enumerate(old) if i not in (4, 79+14)] + extra
    require(all(0 <= p < 8 and 0 <= q < 8 and 0 <= u <= MASK and 0 <= v <= MASK
                for p, q, u, v in rows), "range")
    return rows, lifts


def brent(rows):
    # Input tensor order: (p,q) on the left and (v,u) on the right.
    products = [outer(p | q << 3, v | u << M, 2*M) for p, q, u, v in rows]
    pivots, relations = eliminate(products)
    require(len(products) == 5*M-1 and not relations, "product basis")
    used = 0
    for j in range(3):
        for k in range(M):
            target = (1 << (2*M*j+k)) | (1 << (2*M*(j+3)+M+k))
            rem, coeff = reduce(target, pivots)
            require(rem == 0 and combine(coeff, products) == target, "Brent")
            used |= coeff
    require(used == (1 << len(rows))-1, "zero output")


def slots(row):
    p, q, u, v = row
    return [(p, u), (q, v), (p ^ q, u ^ v)]


def path(row):
    return pack((outer(p, u) for p, u in slots(row)), 3*M)


def group(rows):
    sums = {}
    n = 0
    for row in rows:
        p, q, _, v = row
        require(p and q and p != q, "Omega")
        n ^= outer(p, v)
        for c, (point, right) in enumerate(slots(row)):
            key = c, point
            sums[key] = sums.get(key, 0) ^ right
    require(not any(sums.values()), "group")
    return n


def apply_g(u, block):
    return pack((((u >> (16*block)) & row).bit_count() % 2
                 for row in (100, 96, 36)), 1)


def cross(x, y):
    result = 0
    for i in range(3):
        j = (i+1) % 3
        bit = ((x >> i & y >> j) ^ (x >> j & y >> i)) & 1
        result |= bit << ((i+2) % 3)
    return result


def transporter(rows):
    # Coefficients of (p+s*q) cross (G0+s*G1)(u+s*v).
    for p, q, u, v in rows:
        a = apply_g(u, 0)
        b = apply_g(v, 0) ^ apply_g(u, 1)
        c = apply_g(v, 1)
        coeffs = (cross(p, a), cross(p, b) ^ cross(q, a),
                  cross(p, c) ^ cross(q, b), cross(q, c))
        require(not any(coeffs), "transporter")


def check_x(rows, lifts):
    require(group(rows) == outer(3, lifts[3]), "N(x)")
    require((apply_g(lifts[3], 0), apply_g(lifts[3], 1)) == (0, 1), "pairing")
    errors = []
    for i, (p, q, u, v) in enumerate(rows):
        a, b = int(i < 4), int(i >= 4)
        e = apply_g(v, 0) ^ (a*q)
        require(e and apply_g(u, 0) == a*p and apply_g(v, 1) == b*q
                and apply_g(u, 1) == (b*p ^ e), "gamma")
        errors.append(e)
    require(errors == [4, 5, 6, 7, 1, 1, 1, 1], "errors")
    require(len(basis(cross(row[0], e) for row, e in zip(rows, errors))) == 2
            and all((cross(row[1], e) | cross(row[0], e)) & 1 == 0
                    for row, e in zip(rows, errors)), "error rank")
    require(len(basis(u for row in rows for u in row[2:])) == 4, "support")
    require(len(basis(map(path, rows))) == 7, "local paths")


def check_y(rows, lifts):
    require(group(rows) == outer(7, lifts[6]), "N(y)")
    require(len(set(rows)) == 4, "four corners")
    for p, q, u, v in rows:
        i, j = int(p == 5), int(q == 6)
        require(p == 2 ^ (7*i) and q == 1 ^ (7*j)
                and u == lifts[4] ^ (i*lifts[6])
                and v == lifts[5] ^ (j*lifts[6]), "grid")


def slot_rows(z):
    return [(z >> (j*M)) & MASK for j in range(9)]


def generic_rank(paths):
    # At s^2=s+1 the path weights are (1+s,1,s).
    def columns():
        for z in paths:
            a, b, c = [(z >> (j*3*M)) & ((1 << (3*M))-1) for j in range(3)]
            d, e = a ^ b, a ^ c
            yield d | e << (3*M)
            yield e | (d ^ e) << (3*M)
    return len(basis(columns())) // 2


def subspaces(paths, masks):
    rows = [slot_rows(z) for z in paths]
    images = [pack((combine(mask, w) for mask in masks), M) for w in rows]
    require(len(basis(images)) == len(paths), "contraction")
    # Keep annihilators of the successive possible equality spaces.
    ann = []
    dims = [M]
    while len(ann) < M:
        equations = [pack(((w[j] & a).bit_count() % 2 for w in rows), 1)
                     for a in ann for j in range(9)]
        restricted = [combine(c, images) for c in orthogonal(equations, len(rows))]
        ann = basis(piece for n in orthogonal(restricted, 2*M)
                    for piece in (n & MASK, n >> M))
        require(M-len(ann) < dims[-1], "equality space")
        dims.append(M-len(ann))
    return dims


def main():
    rows, lifts = build()
    brent(rows)
    transporter(rows)
    x, y = rows[-12:-4], rows[-4:]
    check_x(x, lifts)
    check_y(y, lifts)
    paths = basis(map(path, rows))
    require(len(paths) == 351 and generic_rank(paths) == 351, "generic rank")
    colors = [[outer(*slots(row)[c]) for row in rows] for c in range(3)]
    ranks = [len(basis(channel)) for channel in colors]
    total = len(basis(z for channel in colors for z in channel))
    ypaths = [path(row) for row in rows if 0 in (row[0], row[1], row[0] ^ row[1])]
    u = len(paths) - len(basis(ypaths))
    a = len(rows) - len(ypaths) - u - (3*M - len(paths))
    dims = subspaces(paths, (259, 37))
    lines = [f"m={M} r={len(rows)} independent, {3*M} Brent slices, all outputs nonzero",
             f"dim V={len(paths)} g=0 colors={ranks} theta={sum(ranks)-len(paths)} dim V0={total}",
             f"Omega={len(rows)-len(ypaths)} u={u} a={a}",
             "x: support dimension 4, path rank 7, N(x)=3 x r4, G(s)r4=s e1",
             "y: grid, N(y)=7 x r7",
             f"contraction rank={len(paths)} equality bounds={dims}"]
    for fn, args, label in [(group, (x[1:],), "group"),
                            (subspaces, (paths, (259, 259)), "contraction")]:
        try:
            fn(*args)
        except ValueError as exc:
            require(str(exc) == label, "unexpected rejection")
            lines.append("rejected: " + label)
        else:
            raise ValueError("negative control accepted")
    output = ("\n".join(lines) + "\n").encode("ascii")
    require(output == (HERE / "reference.txt").read_bytes(), "reference mismatch")
    sys.stdout.buffer.write(output)


if __name__ == "__main__":
    main()
