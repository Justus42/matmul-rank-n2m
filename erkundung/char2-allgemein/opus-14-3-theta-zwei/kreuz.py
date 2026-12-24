"""Mechanics of the class formula (Lemma K) at m = 14, checked on bit level.

A product is A ⊗ B with A in F_2^{3x2}, B in F_2^{2xm}.  Left values
l_c = A v_c, right values rho_c = B^T J v_c with v_0 = e1, v_1 = e2,
v_2 = e1 + e2 and J the swap.  Path Pi = (l_c ⊗ rho_c)_c, cross term
N^(c,c') = l_c' ⊗ rho_c.  tau(e_i ⊗ e_l) = sum_j E_ij ⊗ E_jl.

Checked: Pi∘tau = 0 and N^(c,c')∘tau = id on all 3m basis vectors of E;
for random Dreierpakete (Y_0, Y_1, Y_2 at P with rights r_0, r_1, r_2):
path sum zero, N^(c,c')(Y_0+Y_1+Y_2) = P ⊗ (r_0+r_1+r_2) for all six
ordered colour pairs, and the product-space identity
Y_0 + Y_1 + Y_2 = tau(P ⊗ (r_0+r_1+r_2)).
Elements of the product space F_2^6 ⊗ F_2^{2m} are sets of index pairs.
"""
import random

M = 14
V = [(1, 0), (0, 1), (1, 1)]


def apply_vec(A, v):        # A: two columns as 3-bit ints
    out = 0
    if v[0]:
        out ^= A[0]
    if v[1]:
        out ^= A[1]
    return out


def right(B, v):            # B: two rows as m-bit ints; returns B^T J v
    w = (v[1], v[0])
    out = 0
    if w[0]:
        out ^= B[0]
    if w[1]:
        out ^= B[1]
    return out


def outer(a, b, nb):        # a ⊗ b as frozenset of (i, l)
    return frozenset((i, l) for i in range(3) if (a >> i) & 1
                     for l in range(nb) if (b >> l) & 1)


def symdiff(x, y):
    return x ^ y


def product_tensor(A, B):
    """A ⊗ B in F_2^{3x2} ⊗ F_2^{2xm}: index (i, j, j2, l) for A_ij B_j2l."""
    s = set()
    for i in range(3):
        for j in range(2):
            if (A[j] >> i) & 1:
                for j2 in range(2):
                    for l in range(M):
                        if (B[j2] >> l) & 1:
                            s.add((i, j, j2, l))
    return frozenset(s)


def path(A, B):
    return tuple(outer(apply_vec(A, V[c]), right(B, V[c]), M) for c in range(3))


def cross(A, B, c, c2):
    return outer(apply_vec(A, V[c2]), right(B, V[c]), M)


def tau_basis(i, l):
    """tau(e_i ⊗ e_l) = sum_j E_ij ⊗ E_jl as list of (A, B)."""
    out = []
    for j in range(2):
        A = [0, 0]
        A[j] = 1 << i
        B = [0, 0]
        B[j] = 1 << l
        out.append((A, B))
    return out


def lin_path(prods):
    acc = [frozenset(), frozenset(), frozenset()]
    for A, B in prods:
        p = path(A, B)
        acc = [acc[c] ^ p[c] for c in range(3)]
    return acc


def lin_cross(prods, c, c2):
    acc = frozenset()
    for A, B in prods:
        acc ^= cross(A, B, c, c2)
    return acc


def lin_tensor(prods):
    acc = frozenset()
    for A, B in prods:
        acc ^= product_tensor(A, B)
    return acc


def packet(P, r):
    """Y_c with null colour c at P, visible rights r_c' (c' != c)."""
    r0, r1, r2 = r
    return [([0, P], [r1, r1 ^ r2]),      # null colour 0: rho_1 = r1, rho_2 = r2
            ([P, 0], [r0 ^ r2, r0]),      # null colour 1: rho_0 = r0, rho_2 = r2
            ([P, P], [r1, r0])]           # null colour 2: rho_0 = r0, rho_1 = r1


def main():
    pairs = [(c, c2) for c in range(3) for c2 in range(3) if c != c2]
    bad = 0
    for i in range(3):
        for l in range(M):
            t = tau_basis(i, l)
            if any(lin_path(t)):
                bad += 1
            for c, c2 in pairs:
                if lin_cross(t, c, c2) != outer(1 << i, 1 << l, M):
                    bad += 1
    print('m = %d: Pi o tau = 0 and N^(c,c\') o tau = id on %d basis vectors, '
          'violations: %d' % (M, 3 * M, bad))
    rnd = random.Random(14)
    bad = 0
    trials = 300
    for _ in range(trials):
        P = rnd.randrange(1, 8)
        r = [rnd.randrange(1 << M) for _ in range(3)]
        ys = packet(P, r)
        # visible components as stated in the report
        for c, (A, B) in enumerate(ys):
            p = path(A, B)
            for c2 in range(3):
                want = frozenset() if c2 == c else outer(P, r[c2], M)
                if p[c2] != want:
                    bad += 1
        if any(lin_path(ys)):
            bad += 1
        npack = outer(P, r[0] ^ r[1] ^ r[2], M)
        for c, c2 in pairs:
            if lin_cross(ys, c, c2) != npack:
                bad += 1
        s = r[0] ^ r[1] ^ r[2]
        taus = [(A, B) for i in range(3) if (P >> i) & 1
                for l in range(M) if (s >> l) & 1
                for (A, B) in tau_basis(i, l)]
        if lin_tensor(ys) != lin_tensor(taus):
            bad += 1
    print('random Dreierpakete: %d trials, violations: %d' % (trials, bad))


if __name__ == '__main__':
    main()
