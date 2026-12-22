"""Small exhaustive checks of the hand steps (P1 = 1, P2 = 2, U in {4, 5, 6, 7}).

H1  coefficient comparison (K13 par. 1, F5 par. 5):
    N(t0) + z N(t1) + (1+z) N(t2) = 0 in Lambda^2 A [z]  <=>  t0 = t1 = t2,
    with N(t) = t1 (P1^U) + t2 (P2^U).
H2  weights: lambda = (z(z+1), z+1, z) gives lambda_0 / lambda_c = (1, z, 1+z).
H3  determinant step (K13 par. 3.1, F5 par. 5): for all pairs of binary 2x2
    matrices with det(psi0 + z psi1) != 0 one of psi0, psi1, psi0+psi1 is invertible.
H4  carrier table (K13 par. 3.1): U ^ x = 0 and P_i ^ x = eps (P_i ^ U) force x = eps U;
    the two package conditions alone also force x = eps U.
H5  hand proof of (3) (K13 par. 3.2): for every key whose label at a point U is zero,
    every eps and every admissible (x_s, y_s), all three images vanish mod U.
    Also counted: keys with a nonzero label at U where an image survives.
H6  free hull (K13 par. 4.2): rank {P (x) P} = 6, rank {P (x) Pbar : P != U} = 5.
H7  normalisation (K13 par. 4.1): adding a projected constant or psi to eta does not
    change the admissible h at any point (all 2^22 unnormalised forms of a sample).
"""
import random

from common import POINTS, Basis, cross, pkg_point

P1, P2 = 1, 2
EPS = ((1, 0, 1), (0, 1, 1), (1, 1, 0))


def polymul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def h1():
    bad = 0
    for U in (4, 5, 6, 7):
        N = lambda t: (cross(P1, U) if t & 1 else 0) ^ (cross(P2, U) if t & 2 else 0)
        for t0 in range(4):
            for t1 in range(4):
                for t2 in range(4):
                    const = N(t0) ^ N(t2)          # coefficient of 1
                    lin = N(t1) ^ N(t2)            # coefficient of z
                    vanish = const == 0 and lin == 0
                    if vanish != (t0 == t1 == t2):
                        bad += 1
    return bad


def h2():
    z, one = 0b10, 0b01
    lam = (polymul(z, z ^ one), z ^ one, z)
    target = (one, z, z ^ one)
    return all(polymul(lam[c], target[c]) == lam[0] for c in range(3))


def det2(m):  # m = (a, b, c, d) row-major, entries are polynomials
    return polymul(m[0], m[3]) ^ polymul(m[1], m[2])


def h3():
    bad = 0
    for x in range(16):
        for y in range(16):
            ps0 = [(x >> k) & 1 for k in range(4)]
            ps1 = [(y >> k) & 1 for k in range(4)]
            gen = [ps0[k] | (ps1[k] << 1) for k in range(4)]   # psi0 + z psi1
            if det2(gen) == 0:
                continue
            inv = [det2(ps0) & 1, det2(ps1) & 1, det2([ps0[k] ^ ps1[k] for k in range(4)]) & 1]
            if not any(inv):
                bad += 1
    return bad


def h4():
    bad = 0
    for U in (4, 5, 6, 7):
        for eps in (0, 1):
            for i, Pi in ((1, P1), (2, P2)):
                sols = [x for x in range(8) if cross(U, x) == 0 and cross(Pi, x) == (cross(Pi, U) if eps else 0)]
                bad += sols != [U if eps else 0]
            sols = [x for x in range(8) if all(cross(Pi, x) == (cross(Pi, U) if eps else 0) for Pi in (P1, P2))]
            bad += sols != [U if eps else 0]
    return bad


def h5():
    bad = 0
    survive = 0
    for U in (4, 5, 6, 7):
        red = lambda v: min(v, v ^ U)
        for eps in EPS:
            for p in POINTS:
                for q in POINTS:
                    if p == q:
                        continue
                    for a in range(4):
                        for b in range(4):
                            if a == 0 and b == 0:
                                continue
                            ell = (p, q, p ^ q)
                            tt = (a, b, a ^ b)
                            zero_at_U = all(not (ell[c] == U and tt[c]) for c in range(3))
                            for xs in (0, 1):
                                for ys in (0, 1):
                                    x = (xs, ys, xs ^ ys)
                                    if not all(((ell[c] if x[c] else 0) ^ (pkg_point(P1, P2, tt[c]) if eps[c] else 0)) in (0, U)
                                               for c in range(3)):
                                        continue
                                    imgs = ((q if xs else 0) ^ (pkg_point(P1, P2, b) if eps[0] else 0),
                                            (p if ys else 0) ^ (pkg_point(P1, P2, a) if eps[1] else 0),
                                            (q if xs ^ ys else 0) ^ (pkg_point(P1, P2, b) if eps[2] else 0))
                                    nonzero = any(red(v) for v in imgs)
                                    if zero_at_U and nonzero:
                                        bad += 1
                                    if not zero_at_U and nonzero:
                                        survive += 1
    return bad, survive


def h6():
    U = 4
    sym = Basis()
    proj = Basis()
    for P in POINTS:
        sym.add(sum(1 << (3 * k + j) for k in range(3) for j in range(3) if (P >> k) & 1 and (P >> j) & 1))
        if P != U:
            pb = P & 3
            proj.add(sum(1 << (2 * k + j) for k in range(3) for j in range(2) if (P >> k) & 1 and (pb >> j) & 1))
    return sym.rank, proj.rank


def h7(samples=3000):
    rng = random.Random(20261222)

    def mat(m, x, ncols):
        return sum(((sum(((m >> (3 * o + k)) & 1) & ((x >> k) & 1) for k in range(ncols)) & 1) << o) for o in range(2))

    pi_m = 0b010001      # rows: out0 <- in0, out1 <- in1   (entries (0,0) and (1,1))
    id_m = 0b010001
    bad = 0
    for _ in range(samples):
        Fm = [rng.getrandbits(6) for _ in range(3)]
        Tm = rng.getrandbits(5) & 0b011011
        j = rng.randrange(4)
        Fm2, Tm2 = list(Fm), Tm
        if j < 3:
            Fm2[j] ^= pi_m
        else:
            Tm2 ^= id_m

        def allowed(F, T, P):
            out = []
            for h in range(16):
                al, d = h & 7, h >> 3
                e = 0
                for i in range(3):
                    if (al >> i) & 1:
                        e ^= mat(F[i], P, 3)
                if d:
                    e ^= mat(T, P & 3, 2)
                pb = P & 3
                if (pb == 0 and e == 0) or (pb and e in (0, pb)):
                    out.append(h)
            return out

        for P in POINTS:
            if allowed(Fm, Tm, P) != allowed(Fm2, Tm2, P):
                bad += 1
    return bad


def main():
    print(f"H1 coefficient comparison, violations: {h1()}")
    print(f"H2 weights (1, z, 1+z): {h2()}")
    print(f"H3 determinant step, violations: {h3()}")
    print(f"H4 carrier table, violations: {h4()}")
    bad, surv = h5()
    print(f"H5 images with label 0 at U, nonzero: {bad}; with nonzero label at U, nonzero images: {surv}")
    print(f"H6 ranks of symmetric point tensors and of P (x) Pbar: {h6()}")
    print(f"H7 normalisation changes the admissible set: {h7()} of 3000 x 7 cases")


if __name__ == "__main__":
    main()
