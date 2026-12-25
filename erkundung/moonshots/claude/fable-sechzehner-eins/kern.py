"""Checks for erkundung/moonshots/claude/fable-sechzehner-eins.md.

Part A  (every scheme, also not straight):  Brent, frame numbers, the kernel theorem
        dim K(l) >= n - k - g - s at random points, at the seven binary points and on the seven
        Fano lines; transporters = linear syzygies of the net.
Part B  (straight schemes, everything binary):  Hilbert function of the kernel module, degrees of
        a free basis, jumps on the Fano lines, the identity  sum (delta_i - 1) = h* + k + g - tau,
        Hilbert function of the row syzygies.
Part C  (the four saving blocks):  supports of the Omega relations as sub-objects, quotients,
        additivity of the kernel rank.
Part D  (schemes of width >= 16 with transporters):  the pairing formula of section 8,
        tau_x(G) = s^-1 (a_1 + s^2 a_2), for all group relations x and a basis of the transporters.
"""
import itertools
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import gfk
import verfahren as V

S_GEN = 0x2B5D          # the generic colour phi = (1, S_GEN)
LINES = sorted({tuple(sorted((P, Q, P ^ Q))) for P in range(1, 8) for Q in range(1, 8) if P != Q})


def rand_point(rng):
    return [rng.randrange(2, gfk.Q + 1) for _ in range(3)]


def bin_point(P):
    return [(P >> i) & 1 for i in range(3)]


def line_point(P, Q, lam):
    return [((P >> i) & 1) ^ (lam if (Q >> i) & 1 else 0) for i in range(3)]


def linear_syzygies(F):
    """dim {(Y_1, Y_2, Y_3) in Syz^3 : sum_i l_i l^T Y_i = 0 for all l} computed directly."""
    m = F.m
    ns = len(F.Syz)
    rows = []
    for a in range(3):
        for b in range(a, 3):
            for j in range(m):
                row = [0] * (3 * ns)
                for q, Y in enumerate(F.Syz):
                    # coefficient of l_a l_b in sum_i l_i (l^T Y_i)_j : Y_a[b][j] + Y_b[a][j]
                    row[a * ns + q] ^= Y[b * m + j]
                    if a != b:
                        row[b * ns + q] ^= Y[a * m + j]
                rows.append(row)
    return 3 * ns - gfk.rank(rows, 3 * ns)


def part_a(name, m, prods, rng, out):
    assert V.brent_ok(m, prods), name
    assert V.independent(m, prods), name
    F = V.Frame(m, prods, S_GEN)
    bound = F.n - F.k - F.g - F.s_def
    gen = [F.kernel_dim(rand_point(rng)) for _ in range(3)]
    binp = [F.kernel_dim(bin_point(P)) for P in range(1, 8)]
    onl = [F.kernel_dim(line_point(P, Q, rng.randrange(2, gfk.Q + 1))) for (P, Q, _) in LINES]
    kappa = min(gen)
    # heart of the proof: at a fixed point the Koszul syzygies give at most 2n conditions
    if F.n:
        assert gfk.rank(F.net_rows(rand_point(rng), F.Kos), m) <= 2 * F.n
    assert min(gen + binp + onl) >= bound, (name, "kernel theorem fails")
    assert linear_syzygies(F) == F.n, (name, "linear syzygies")
    # relations of l rho^T supported on the Y places: K^0(l), of codimension <= theta + sigma_3 - g - u in K(l)
    slack = F.theta + F.sigma3 - F.g - F.u
    assert len(F.omega) == m + F.k + F.theta + F.sigma3 and slack >= 0
    ky = min(F.kernel_dim_y(rand_point(rng)) for _ in range(2))
    assert ky >= kappa - slack and ky <= kappa, (name, "Y kernel")
    if F.straight:
        assert ky == kappa
    assert F.hstar == m + F.k + F.g - 3 * F.n + F.s_def
    out.append("%-28s m=%2d r=%2d k=%2d |Om|=%2d theta=%d sigma3=%d u=%d g=%d n=%d s=%d h*=%d  bound=%d kappa=%d kappaY=%d  "
               "binary points %s  lines %s"
               % (name, m, F.r, F.k, len(F.omega), F.theta, F.sigma3, F.u, F.g, F.n, F.s_def, F.hstar, bound, kappa, ky,
                  "".join(map(str, binp)), "".join(map(str, onl))))
    return F, kappa, onl


def monos(d):
    return [a for a in itertools.product(range(d + 1), repeat=3) if sum(a) == d]


def kernel_module(perp, m, delta):
    """Binary sections rho(l) of degree delta with l (x) rho(l) in the space with annihilator perp."""
    mon_in, mon_out = monos(delta), monos(delta + 1)
    idx = {a: i for i, a in enumerate(mon_in)}
    mask = (1 << m) - 1
    rows = []
    for Mb in perp:
        for b in mon_out:
            row = 0
            for i in range(3):
                if b[i]:
                    a = list(b)
                    a[i] -= 1
                    row ^= ((Mb >> (i * m)) & mask) << (idx[tuple(a)] * m)
            rows.append(row)
    return len(mon_in) * m - gfk.rank2(rows)


def row_syzygies(perp, m, delta):
    """Binary forms sum x^a Y_a of degree delta with Y_a in perp and sum_i l_i l^T Y(l) = 0."""
    mon_in, mon_out = monos(delta), monos(delta + 1)
    idx = {a: i for i, a in enumerate(mon_in)}
    ns = len(perp)
    rows = []
    for b in mon_out:
        for j in range(m):
            row = 0
            for i in range(3):
                if b[i]:
                    a = list(b)
                    a[i] -= 1
                    base = idx[tuple(a)] * ns
                    for q, Y in enumerate(perp):
                        if (Y >> (i * m + j)) & 1:
                            row ^= 1 << (base + q)
            rows.append(row)
    return len(mon_in) * ns - gfk.rank2(rows)


def free_degrees(hf, kappa):
    """Degrees of a free module with Hilbert function hf (list from degree 0), or None."""
    degs = []
    for d, h in enumerate(hf):
        have = sum((d - e + 2) * (d - e + 1) // 2 for e in degs)
        if h < have:
            return None
        degs += [d] * (h - have)
    return degs if len(degs) == kappa else None


def part_b(name, F, kappa, onl, out):
    m = F.m
    perp = gfk.nullspace2(F.V0, 3 * m)
    assert len(perp) == len(F.Syz), "straight: D_phi = V_0 (x) K"
    hf = [kernel_module(perp, m, d) for d in range(6)]
    degs = free_degrees(hf, kappa)
    tau = sum(x - kappa for x in onl)
    rs = [row_syzygies(perp, m, d) for d in range(4)]
    line = "%-28s kernel module %s  degrees %s  tau=%d" % (name, hf, degs, tau)
    if degs is not None:
        lhs = sum(d - 1 for d in degs)
        assert lhs == F.hstar + F.k + F.g - tau, (name, "degree identity")
        assert sum(d + 1 for d in degs) == m - F.n - tau
        line += "  sum(delta-1)=%d = h*+k+g-tau" % lhs
    line += "  row syzygies %s (n*binom: %s)" % (rs, [F.n * d * (d + 1) // 2 for d in range(4)])
    if F.hstar == 0:
        # section 4.1: with h* = 0 and 3n = m + k + g the evaluation map rho -> (G rho)_G is bijective here
        ev = [[G[i * m + j] for j in range(m)] for G in F.G for i in range(3)]
        assert gfk.rank(ev, m) == m == 3 * F.n and degs == [1] * F.n
        line += "  h*=0: evaluation map bijective, all sections linear"
    out.append(line)
    return perp, degs


def gen_kernel2(rows, m, rng):
    """Generic kernel dimension of a binary space of 3 x m matrices (rows), at a random point."""
    perp = gfk.nullspace2(rows, 3 * m)
    l = rand_point(rng)
    mat = []
    for Mb in perp:
        mat.append([(l[0] if (Mb >> j) & 1 else 0) ^ (l[1] if (Mb >> (m + j)) & 1 else 0)
                    ^ (l[2] if (Mb >> (2 * m + j)) & 1 else 0) for j in range(m)])
    return m - gfk.rank(mat, m)


def part_c(name, F, kappa, rng, out):
    m, r, L, R = F.m, F.r, F.L, F.R
    Om = F.omega
    D = [list(gfk.echelon2([V.tens2(L[t][c], R[t][c], m) for t in range(r) if L[t][c]]).values())
         for c in range(3)]
    eqs = []
    for c in range(3):
        for P in range(1, 8):
            mem = [i for i, t in enumerate(Om) if L[t][c] == P]
            for j in range(m):
                row = sum(1 << i for i in mem if (R[Om[i]][c] >> j) & 1)
                if row:
                    eqs.append(row)
    lam = gfk.nullspace2(eqs, len(Om))
    assert len(lam) == 2
    rels = sorted([lam[0], lam[1], lam[0] ^ lam[1]], key=lambda x: (bin(x).count("1"), x))
    out.append("%-28s dim Lambda=%d sizes %s" % (name, len(lam), [bin(x).count("1") for x in rels]))
    classes = gfk.echelon2(F.V0)
    for x in rels:
        T = [Om[i] for i in range(len(Om)) if (x >> i) & 1]
        U = list(gfk.echelon2([R[t][c] for t in T for c in range(3)]).values())
        j = len(U)
        FU = [V.tens2(1 << a, u, m) for a in range(3) for u in U]
        f = sum(len(gfk.intersect2(D[c], FU)) for c in range(3))
        sub = gfk.intersect2(F.V0, FU)
        k_sub = gen_kernel2(sub, m, rng)
        k_quot = gen_kernel2(F.V0 + FU, m, rng) - j
        assert kappa <= k_sub + k_quot
        # Omega places outside T and the dimension of their classes modulo V_0 + F^3 (x) U
        rest = [t for t in Om if t not in T]
        base = F.V0 + FU
        crk = gfk.rank2(base + [V.tens2(L[t][0], R[t][1], m) for t in rest]) - gfk.rank2(base)
        assert crk == 3 * m - gfk.rank2(base)      # the classes of the remaining places span the quotient
        # dependencies among these classes: subsets T* of the remaining places with class sum zero
        nb = len(base)
        dep = [x >> nb for x in gfk.nullspace2_rows(base + [V.tens2(L[t][0], R[t][1], m) for t in rest])
               if x >> nb]
        dep = list(gfk.echelon2(dep).values())
        star = "sizes %s" % sorted(bin(d).count("1") for d in dep)
        out.append("    |T|=%2d  j=dim U_T=%2d  f(U_T)=%2d  2j-1=%2d  saving of quotient=%d  dim V0 cap F^3(x)U=%2d  "
                   "kappa_sub=%d  kappa_quot=%d  quotient width=%d  places outside T: %d with class rank %d, class dependencies of %s"
                   % (len(T), j, f, 2 * j - 1, f - (2 * j - 1), len(sub), k_sub, k_quot, m - j,
                      len(rest), crk, star))


def group_relations(F):
    m, L, R, Om = F.m, F.L, F.R, F.omega
    eqs = []
    for c in range(3):
        for P in range(1, 8):
            mem = [i for i, t in enumerate(Om) if L[t][c] == P]
            for j in range(m):
                row = sum(1 << i for i in mem if (R[Om[i]][c] >> j) & 1)
                if row:
                    eqs.append(row)
    return gfk.nullspace2(eqs, len(Om))


def part_d(name, F, out):
    """Pairing of group relations with Koszul syzygies: tau_x(G) = s^-1 (a_1 + s^2 a_2), section 8."""
    m, s, Om = F.m, F.s, F.omega
    lam = group_relations(F)
    pairs = nonzero_a = nonzero_tau = twisted = 0
    for G in F.G:
        gam, err = {}, {}
        for t in Om:
            img = [0, 0, 0]
            img2 = [0, 0, 0]
            for i in range(3):
                for j in range(m):
                    if G[i * m + j]:
                        if F.rg[t][j]:
                            img[i] ^= gfk.mul(G[i * m + j], F.rg[t][j])
                        if (F.R[t][1] >> j) & 1:
                            img2[i] ^= G[i * m + j]
            i0 = next(i for i in range(3) if F.lg[t][i])
            ga = gfk.mul(img[i0], gfk.inv(F.lg[t][i0]))
            assert all(img[i] == gfk.mul(ga, F.lg[t][i]) for i in range(3))
            gam[t] = ga
            err[t] = [img2[i] ^ (ga if (F.L[t][1] >> i) & 1 else 0) for i in range(3)]
        twisted += any(any(e) for e in err.values())
        for x in lam:
            T = [Om[i] for i in range(len(Om)) if (x >> i) & 1]
            alpha = [[0] * 8 for _ in range(3)]
            esum = [[[0, 0, 0] for _ in range(8)] for _ in range(3)]
            tau = [0, 0, 0]
            for t in T:
                N = 0                           # normal of the line: the functional vanishing on l_1, l_2
                for cand in range(1, 8):
                    if bin(cand & F.L[t][0]).count("1") % 2 == 0 and bin(cand & F.L[t][1]).count("1") % 2 == 0:
                        N = cand
                for i in range(3):
                    if (N >> i) & 1:
                        tau[i] ^= gam[t]
                for c in range(3):
                    P = F.L[t][c]
                    alpha[c][P] ^= gam[t]
                    for i in range(3):
                        esum[c][P][i] ^= err[t][i]
            coef = [s, 1, 1 ^ s]                # alpha^c_P P = coef_c E^c_P
            a = []
            for c in range(3):
                for P in range(1, 8):
                    for i in range(3):
                        assert (alpha[c][P] if (P >> i) & 1 else 0) == gfk.mul(coef[c], esum[c][P][i])
                for i in range(3):              # sum_P alpha^c_P P = 0
                    acc = 0
                    for P in range(1, 8):
                        if (P >> i) & 1:
                            acc ^= alpha[c][P]
                    assert acc == 0
                b = alpha[c][1] ^ alpha[c][2] ^ alpha[c][3]
                a.append([alpha[c][1 << i] ^ b for i in range(3)])
                for P in range(1, 8):           # affine in P
                    val = b
                    for i in range(3):
                        if (P >> i) & 1:
                            val ^= a[c][i]
                    assert val == alpha[c][P]
            s2 = gfk.mul(s, s)
            rhs = [gfk.mul(gfk.inv(s), a[0][i] ^ gfk.mul(s2, a[1][i])) for i in range(3)]
            assert rhs == tau, (name, "pairing formula")
            pairs += 1
            nonzero_a += any(any(v) for v in a)
            nonzero_tau += any(tau)
    out.append("%-28s dim Lambda=%d n=%d transporters with error vectors=%d  pairs (x,G)=%d  formula holds; "
               "a != 0 in %d, tau != 0 in %d" % (name, len(lam), F.n, twisted, pairs, nonzero_a, nonzero_tau))


def splits(rng):
    """Deterministic splittings of catalog schemes (not straight in general)."""
    res = []
    for name, picks in ((V.HK[0], 6), (V.HK[1], 4), (V.HK[3], 4), (V.BLOCKS[0], 6), (V.BLOCKS[2], 4)):
        m, prods = V.load(name)
        done = 0
        tries = 0
        while done < picks and tries < 200:
            tries += 1
            i = rng.randrange(len(prods))
            if rng.random() < 0.5:
                new = V.split_right(m, prods, i, rng.randrange(1, 1 << (2 * m)))
                kind = "R"
            else:
                new = V.split_left(m, prods, i, rng.randrange(1, 64))
                kind = "L"
            if any(not any(any(row) for row in M) for q in new for M in q[:2]):
                continue
            if not V.independent(m, new):
                continue
            res.append(("%s+%s%d" % (name.split("-")[0] + "-" + name.split("-")[1], kind, i), m, new))
            done += 1
    return res


def main():
    rng = random.Random(20261225)
    out = ["== Part A: kernel theorem and linear syzygies"]
    frames = {}
    for name in V.HK + V.BLOCKS + [V.WITNESS]:
        m, prods = V.load(name)
        frames[name] = part_a(name, m, prods, rng, out)
    nonstraight = 0
    excess = 0
    for name, m, prods in splits(rng):
        F, kappa, onl = part_a(name, m, prods, rng, out)
        frames[name] = (F, kappa, onl)
        nonstraight += F.theta > 0
        excess += kappa > F.n - F.k - F.g - F.s_def
    out.append("splittings with theta > 0: %d; with kappa above the bound: %d" % (nonstraight, excess))
    out.append("== Part B: kernel module of the straight schemes")
    for name in V.HK + V.BLOCKS:
        F, kappa, onl = frames[name]
        assert F.straight and F.theta == 0
        part_b(name, F, kappa, onl, out)
    out.append("== Part C: supports of the Omega relations and quotients")
    for name in V.BLOCKS:
        F, kappa, onl = frames[name]
        part_c(name, F, kappa, rng, out)
    out.append("== Part D: group relations against Koszul syzygies")
    for name, (F, kappa, onl) in frames.items():
        if F.n and F.k >= 0 and F.m >= 16:
            part_d(name, F, out)
    print("\n".join(out))


if __name__ == "__main__":
    main()
