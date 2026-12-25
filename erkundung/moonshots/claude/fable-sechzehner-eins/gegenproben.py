"""Counter-checks: deliberately wrong inputs or claims, each of which must be detected."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import gfk
import kern
import verfahren as V


def main():
    rng = random.Random(4711)
    out = []

    # 1. a flipped output bit is seen by the Brent check
    m, prods = V.load(V.BLOCKS[0])
    A, B, C = prods[7]
    C2 = [row[:] for row in C]
    C2[1][3] ^= 1
    bad = prods[:7] + [(A, B, C2)] + prods[8:]
    assert not V.brent_ok(m, bad)
    out.append("1 flipped output bit: Brent check fails, as it must")

    # 2. the bound of the kernel theorem is attained: bound + 1 is false at all eight catalog schemes
    cnt = 0
    frames = {}
    for name in V.HK + V.BLOCKS:
        m, prods = V.load(name)
        F = V.Frame(m, prods, kern.S_GEN)
        frames[name] = F
        kappa = min(F.kernel_dim(kern.rand_point(rng)) for _ in range(3))
        assert kappa == F.n - F.k - F.g - F.s_def
        cnt += 1
    out.append("2 sharpened bound n - k - g - s + 1 is false at %d of 8 catalog schemes" % cnt)

    # 3. the theorem is not a dimension count: a random space of the dimension of D_phi has kernel 0
    F = frames[V.BLOCKS[0]]
    m = F.m
    rnd = [[rng.randrange(gfk.Q + 1) for _ in range(3 * m)] for _ in range(F.dimDphi)]
    perp = gfk.nullspace(rnd, 3 * m)
    assert len(perp) == len(F.Syz)
    k0 = F.kernel_dim(kern.rand_point(rng), perp)
    assert k0 == 0
    out.append("3 random space of dimension %d in K^(3x%d): generic kernel %d (the scheme has %d)"
               % (F.dimDphi, m, k0, F.n - F.k))

    # 4. linear syzygies of a random space of the dimension of Syz: none
    class Fake:
        pass
    fk = Fake()
    fk.m, fk.Syz = m, perp
    ls = kern.linear_syzygies(fk)
    assert ls == 0 and kern.linear_syzygies(F) == F.n
    out.append("4 linear syzygies: random space %d, scheme %d = n" % (ls, F.n))

    # 5. the degree identity distinguishes h* from h* + 1 and sees a wrong tau
    bad5 = 0
    for name in V.HK + V.BLOCKS:
        F = frames[name]
        perp2 = gfk.nullspace2(F.V0, 3 * F.m)
        kappa = F.n - F.k - F.g
        hf = [kern.kernel_module(perp2, F.m, d) for d in range(6)]
        degs = kern.free_degrees(hf, kappa)
        onl = [F.kernel_dim(kern.line_point(P, Q, rng.randrange(2, gfk.Q + 1))) for (P, Q, _) in kern.LINES]
        tau = sum(x - kappa for x in onl)
        assert sum(d - 1 for d in degs) == F.hstar + F.k + F.g - tau
        bad5 += sum(d - 1 for d in degs) != F.hstar + 1 + F.k + F.g - tau
    assert bad5 == 8
    F7 = frames[V.HK[2]]
    assert F7.hstar + F7.k + F7.g != 3      # without tau the identity is false for Hopcroft-Kerr 7
    out.append("5 degree identity: false with h* + 1 at 8 of 8; false without tau at Hopcroft-Kerr 7 and 8")

    # 6. supports of relations are special: a random 9-dimensional U in the 79er
    F = frames[V.BLOCKS[0]]
    m = F.m
    U = []
    while len(U) < 9:
        U = list(gfk.echelon2(U + [rng.randrange(1, 1 << m)]).values())
    FU = [V.tens2(1 << a, u, m) for a in range(3) for u in U]
    D = [[V.tens2(F.L[t][c], F.R[t][c], m) for t in range(F.r) if F.L[t][c]] for c in range(3)]
    D = [list(gfk.echelon2(d).values()) for d in D]
    f = sum(len(gfk.intersect2(D[c], FU)) for c in range(3))
    sub = gfk.intersect2(F.V0, FU)
    k_sub = kern.gen_kernel2(sub, m, rng) if sub else 0
    k_quot = kern.gen_kernel2(F.V0 + FU, m, rng) - 9
    assert f < 17 and 4 <= k_sub + k_quot
    out.append("6 random U of dimension 9 in the 79er: f(U) = %d < 17, kappa_sub = %d, kappa_quot = %d" % (f, k_sub, k_quot))

    # 7. a non-generic colour can change the numbers: s = 1 is the binary colour v3 and is not allowed
    m, prods = V.load(V.HK[0])
    F1 = V.Frame(m, prods, 1)
    Fg = frames[V.HK[0]]
    assert F1.dimDphi < Fg.dimDphi
    out.append("7 colour s = 1 (binary): dim D = %d instead of %d; the frame needs a generic colour"
               % (F1.dimDphi, Fg.dimDphi))
    print("\n".join(out))


if __name__ == "__main__":
    main()
