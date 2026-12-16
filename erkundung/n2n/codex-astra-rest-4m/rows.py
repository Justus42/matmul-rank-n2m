"""Enumerate the two scalar components of the return identity."""
from itertools import product


def check(p):
    # v is the first coordinate, a_* = x1 + z x2.
    # lambda is normalized to 1 by scaling the right pencil.
    field = range(p)
    count = 0
    directions = set()
    for u, w in product(field, repeat=2):
        if not (u or w):
            continue
        for a, b, c, d in product(field, repeat=4):
            A, C = (u, a, b), (w, c, d)
            if all((w*x-u*y) % p == 0 for x, y in zip(A, C)):
                continue
            for B, J, D, L in product(field, repeat=4):
                # Divisibility at homogeneous root (w,-u), on two basis vectors.
                left = [(w*x-u*y) % p for x, y in zip(A, C)]
                if any((x*r-y*s) % p for x, y in zip(left, (0, w, -u))
                       for r, s in ((w*B-u*J, w), (w*D-u*L, -u))):
                    continue
                scale = (left[1]*pow(w, -1, p) if w else
                         left[2]*pow(-u, -1, p)) % p
                assert scale
                inv = pow(scale, -1, p)
                for x, y, i, j in zip(A, C, (0, 1, 0), (0, 0, 1)):
                    q = ((x-scale*i)*pow(u, -1, p) if u else
                         (y-scale*j)*pow(w, -1, p)) % p
                    for r, s, h, k in ((B, J, 1, 0), (D, L, 0, 1)):
                        # Test CB difference modulo the two E coefficients.
                        delta = y*r-j*h-inv*q*(w*h-u*k)
                        # b_t(E) = a_t times f + inv*q*b_*.
                        f = ((r-inv*h)*pow(u, -1, p) if u else
                             (s-inv*k)*pow(w, -1, p)) % p
                        assert (r-inv*h-u*f) % p == (s-inv*k-w*f) % p == 0
                        assert (delta-u*(y*f+inv*q*k)) % p == 0
                directions.add((w*inv % p, -u*inv % p))
                count += 1
    assert len(directions) == p**2-1
    print(f"GF({p}): {count} rows, {len(directions)} nonzero corrections")


for prime in (2, 3):
    check(prime)
