"""D par.2: universal F4 span test for a rank-two relation at v=(1,w).

Own encoding (independent of chatgpt-14-8-bueschel/check.py).
GF(4) elements as integers 0..3: bit0 = coefficient of 1, bit1 = coefficient of w, w^2 = w + 1.
E = GF(4)^3 (forms j,k,i) as 6 binary coordinates: coordinate 2*f + c  (f in j,k,i ; c = 1-part, w-part).
A product A (x) B: A binary 3x2 (6 bits, bit 3*col+row), B binary 2xE (12 bits, bit 6*row+e).
Tensor coordinate: 12*abit + bbit  (72 coordinates).
"""
import itertools

def gmul(a, b):
    r = 0
    if b & 1: r ^= a
    if b & 2:
        # a*w : (x + y w) w = x w + y (w+1) = y + (x+y) w
        x, y = a & 1, (a >> 1) & 1
        r ^= y | ((x ^ y) << 1)
    return r

W = 2  # the element w

def vec_to_gf(v6):
    """binary 6-bit E vector -> tuple of three GF(4) elements"""
    return tuple((v6 >> (2 * f)) & 3 for f in range(3))

def form(coeffs, vec):
    r = 0
    for c, x in zip(coeffs, vec):
        r ^= gmul(c, x)
    return r

def rank_insert(basis, x):
    for b in basis:
        x = min(x, x ^ b)
    if x:
        basis.append(x)
        basis.sort(reverse=True)
        return True
    return False

def reduce(basis, x):
    for b in basis:
        x = min(x, x ^ b)
    return x

def run(mode):
    if mode == 0:
        X, Y = (1, 0, 0), (0, 1, 0)
    else:
        X, Y = (W, 1, 0), (0, 0, 1)
    XY = tuple(a ^ b for a, b in zip(X, Y))
    basis = []
    nprod = 0
    for A in range(1, 64):
        col0 = [(A >> r) & 1 for r in range(3)]
        col1 = [(A >> (3 + r)) & 1 for r in range(3)]
        ell = tuple(c0 ^ gmul(W, c1) for c0, c1 in zip(col0, col1))  # A(1,w)
        lx, ly, lxy = form(X, ell), form(Y, ell), form(XY, ell)
        for B in range(1, 1 << 12):
            b0, b1 = B & 63, B >> 6           # rows 0 and 1 of B (images under J)
            g0, g1 = vec_to_gf(b0), vec_to_gf(b1)
            rho = tuple(gmul(W, x) ^ y for x, y in zip(g0, g1))  # w*row0 + row1
            jv, kv, iv = rho
            e1 = gmul(lx, jv)
            e2 = gmul(ly, kv)
            e3 = gmul(lxy, iv)
            if e1 == e2 == e3:
                nprod += 1
                t = 0
                for ab in range(6):
                    if A >> ab & 1:
                        t |= B << (12 * ab)
                rank_insert(basis, t)
    targets = []
    for y in range(64):
        ok = True
        for p in range(3):
            # (p e0^T) (x) (e0 y) + (p e1^T) (x) (e1 y)
            t = (y << (12 * p)) | ((y << 6) << (12 * (3 + p)))
            if reduce(basis, t):
                ok = False
                break
        if ok:
            targets.append(y)
    return nprod, len(basis), targets

for mode in (0, 1):
    n, r, ts = run(mode)
    print("mode", mode, "allowed nonzero products", n, "span rank", r, "admissible y", ts,
          "as GF4 triples", [vec_to_gf(y) for y in ts])

# Controls.
# (a) GL3(F2) has exactly two orbits on the 21 points of PG(2,4): 7 binary, 14 non-binary.
def normalize(v):
    for c in v:
        if c:
            inv = {1: 1, 2: 3, 3: 2}[c]
            return tuple(gmul(inv, x) for x in v)
pts = {normalize(v) for v in itertools.product(range(4), repeat=3) if any(v)}
mats = [m for m in itertools.product(range(2), repeat=9)
        if (m[0]*(m[4]*m[8]+m[5]*m[7]) + m[1]*(m[3]*m[8]+m[5]*m[6]) + m[2]*(m[3]*m[7]+m[4]*m[6])) % 2]
def apply(m, v):
    return tuple(form(m[3*i:3*i+3], v) for i in range(3))
seen, orbs = set(), []
for P in sorted(pts):
    if P in seen:
        continue
    O = {normalize(apply(m, P)) for m in mats}
    seen |= O
    orbs.append(len(O))
print("GL3(F2) orbits on PG(2,4):", sorted(orbs), "group order", len(mats))
# (b) the null points of the two modes: X=Y=0
for mode, (X, Y) in enumerate((((1, 0, 0), (0, 1, 0)), ((W, 1, 0), (0, 0, 1)))):
    null = [P for P in pts if form(X, P) == 0 and form(Y, P) == 0]
    print("mode", mode, "null point", null, "binary" if all(c in (0, 1) for c in null[0]) else "non-binary")
# (c) negative control: without the condition (P4) every y is admissible.
basis = []
for A in range(1, 64):
    for B in range(1, 1 << 12):
        t = 0
        for ab in range(6):
            if A >> ab & 1:
                t |= B << (12 * ab)
        rank_insert(basis, t)
        if len(basis) == 72:
            break
    if len(basis) == 72:
        break
print("control without (P4): span rank", len(basis))
