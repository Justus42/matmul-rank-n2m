"""Block 1: exact small lemmas behind sections 2-4 of the reviewed text.

L1  ker Pi = tau(E); pair sum = tau; Pi is injective on (A (x) kappa) (x) X^2.
L2  An Omega with one colour right zero is the sum of two Y with pure paths
    (the step "(p,q) = (q,q) + (p+q,0)" in 3.2).
L3  Outer-row lemma: f(l_c) g(rho_c) = 0 for all three colours forces
    (f(l1), f(l2)) (x) (g(b0), g(b1)) = 0, so every product is killed by
    every functional f (x) g (x) mu, while tau(n (x) x) is not.
L4  The seven P^2 span Sym^2(F2^3) with the single relation sum = 0.
L5  Normal-span lemma of 3.3: rank of the normal span <= 2 dim U - 9 s,
    dim U = sum dim N_P - s; consequences 3n <= 2 dim U and the
    collision bound with Sym^2 (x) <alpha> inside U.
L6  Packet kernels for t <= 3 with all point patterns: pairwise trivial L_c,
    no packet vector in L, F_c injective on each point block.
"""
import itertools
import random

import gemein as G

out = []


def say(*a):
    s = " ".join(str(x) for x in a)
    out.append(s)
    print(s)


# ---------------------------------------------------------------- L1
def l1():
    for m in (2, 3):
        # matrix of Pi on the 12m basis tensors of A^2 (x) X^2
        imgs = []
        basis = []
        for i in range(3):
            for j in range(2):
                for k in range(2):
                    for l in range(m):
                        l1, l2 = ((1 << i, 0), (0, 1 << i))[j]
                        b0, b1 = ((1 << l, 0), (0, 1 << l))[k]
                        t = (l1, l2, b0, b1)
                        basis.append(G.product_vec(t, m))
                        imgs.append(G.path(t, m))
        ker = G.kernel2(imgs)
        kerv = G.Ech([G.combo(basis, c) for c in ker])
        tau = G.tau_basis(m)
        assert len(ker) == 3 * m and len(kerv) == 3 * m
        assert all(kerv.contains(x) for x in tau) and G.rank2(tau) == 3 * m
        # pair sum = tau in every colour, for every pure N
        for c in range(3):
            for P in range(1, 8):
                for y in range(1, 1 << m):
                    a, b = G.pair_terms(P, y, c)
                    assert G.path(a, m) == G.path(b, m) == G.put(G.tens(P, y, m), c, m)
                    s = G.product_vec(a, m) ^ G.product_vec(b, m)
                    assert kerv.contains(s) and s != 0
        # injectivity on fixed inner direction kappa (null colour nc)
        for nc in range(3):
            vecs = []
            for P in (1, 2, 4):
                l1, l2 = [(0, P), (P, 0), (P, P)][nc]
                for b0, b1 in [((1 << l), 0) for l in range(m)] + [(0, (1 << l)) for l in range(m)]:
                    vecs.append(G.path((l1, l2, b0, b1), m))
            assert G.rank2(vecs) == 6 * m
            # and the null channel is zero
            assert all(G.channel(v, nc, m) == 0 for v in vecs)
    say("L1 ker Pi = tau(E) (dim 3m), pair sum in tau(E), Pi injective on each",
        "(A (x) kappa) (x) X^2 onto the two visible channels: m = 2, 3 exhaustive")


# ---------------------------------------------------------------- L2
def l2():
    m = 3
    cnt = 0
    for l1 in range(1, 8):
        for l2 in range(1, 8):
            if l1 == l2:
                continue
            for c in range(3):
                for r in range(1, 1 << m):
                    # right with colour c zero: rho = (b1, b0, b0^b1)
                    b0, b1 = [(r, 0), (0, r), (r, r)][c]
                    t = (l1, l2, b0, b1)
                    L, R = G.colours(t)
                    assert R[c] == 0
                    # split the left along the other two colours
                    others = [x for x in range(3) if x != c]
                    # find two Y terms with same right whose sum is t
                    found = False
                    for a1 in range(8):
                        for a2 in range(8):
                            ya = (a1, a2, b0, b1)
                            yb = (l1 ^ a1, l2 ^ a2, b0, b1)
                            if G.ydata(ya) is None or G.ydata(yb) is None:
                                continue
                            if (a1, a2) in ((0, 0), (l1, l2)):
                                continue
                            pa, pb = G.path(ya, m), G.path(yb, m)
                            pure = lambda z: sum(1 for x in range(3) if G.channel(z, x, m)) == 1
                            if pure(pa) and pure(pb) and pa ^ pb == G.path(t, m):
                                found = True
                    assert found
                    cnt += 1
    say("L2 every Omega with a zero colour right is a sum of two Y with pure",
        "paths and the same right:", cnt, "cases, m = 3")


# ---------------------------------------------------------------- L3
def l3():
    bad = 0
    for a in itertools.product((0, 1), repeat=2):
        for b in itertools.product((0, 1), repeat=2):
            # colours: (l1, rho=b1), (l2, b0), (l1+l2, b0+b1)
            fa = (a[0], a[1], a[0] ^ a[1])
            gb = (b[1], b[0], b[0] ^ b[1])
            if all(fa[c] * gb[c] == 0 for c in range(3)):
                if any(a[i] * b[k] for i in range(2) for k in range(2)):
                    bad += 1
    assert bad == 0
    # tau(n (x) x) is seen by f (x) g (x) mu with mu = diagonal coefficient
    m = 2
    a, b = G.pair_terms(1, 1, 0)
    s = G.product_vec(a, m) ^ G.product_vec(b, m)
    # coefficient of (i=0, j, k, l=0) with j == k
    diag = sum(s >> (((0 * 2 + j) * 2 + j) * m) & 1 for j in range(2))
    assert diag % 2 == 0 and any(s >> (((0 * 2 + j) * 2 + j) * m) & 1 for j in range(2))
    say("L3 f(l_c) g(rho_c) = 0 in all colours => f(l) (x) g(rho) = 0 (16 cases);",
        "tau(n (x) x) has nonzero diagonal block coefficient")


# ---------------------------------------------------------------- L4
SYM = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]


def sq(P):
    """P^2 as 6-bit symmetric matrix coordinates."""
    return sum(((P >> i & 1) & (P >> k & 1)) << s for s, (i, k) in enumerate(SYM))


def l4():
    vecs = [sq(P) for P in range(1, 8)]
    ker = G.kernel2(vecs)
    assert G.rank2(vecs) == 6 and ker == [0b1111111]
    say("L4 the seven P^2: rank 6, single relation 1111111")


# ---------------------------------------------------------------- L5
def perp(P):
    """Basis of {n in A* : n(P) = 0} as 3-bit functionals."""
    return [n for n in range(1, 8) if bin(n & P).count("1") % 2 == 0]


def u_data(NP, n):
    """NP: dict P -> list of basis ints of N_P (subspace of F2^n).
    Returns (dimU, Ns (closure), s, normal rank)."""
    # U = sum P^2 (x) N_P, vectors in Sym^2 (x) N: bit s*n + k
    gens = []
    for P, B in NP.items():
        for eta in B:
            gens.append(sum(((sq(P) >> s) & 1) * (eta << (s * n)) for s in range(6)))
    U = G.Ech(gens)
    # closure N_P(U) = {eta : P^2 (x) eta in U}
    Ncl = {}
    for P in range(1, 8):
        e = G.Ech()
        for eta in range(1, 1 << n):
            v = sum(((sq(P) >> s) & 1) * (eta << (s * n)) for s in range(6))
            if U.contains(v):
                e.add(eta)
        Ncl[P] = e.basis()
    inter = None
    for P in range(1, 8):
        S = set()
        sp = {0}
        for b in Ncl[P]:
            sp |= {x ^ b for x in sp}
        inter = sp if inter is None else inter & sp
    s = len(inter).bit_length() - 1
    # normal span in A* (x) N: bit a*n + k for functional coordinate a
    nv = []
    for P in range(1, 8):
        for nfun in perp(P):
            for eta in Ncl[P]:
                nv.append(sum(((nfun >> a) & 1) * (eta << (a * n)) for a in range(3)))
    nr = G.rank2(nv)
    dimU = len(U)
    assert dimU == sum(len(Ncl[P]) for P in range(1, 8)) - s
    assert nr <= 2 * dimU - 9 * s
    return dimU, s, nr


def l5(rng):
    for n in (1, 2, 3, 4):
        subs = [sorted(x) for x in G.subspaces(n)]
        subs_b = []
        for sp in subs:
            subs_b.append(G.Ech([x for x in sp if x]).basis())
        exhaustive = len(subs) ** 7 <= 100000
        it = itertools.product(range(len(subs)), repeat=7) if exhaustive else (
            tuple(rng.randrange(len(subs)) for _ in range(7)) for _ in range(30000))
        best_full = None
        best_alpha = None
        cnt = 0
        for idx in it:
            NP = {P: subs_b[idx[P - 1]] for P in range(1, 8)}
            dimU, s, nr = u_data(NP, n)
            cnt += 1
            if nr == 3 * n:
                assert 3 * n <= 2 * dimU
                best_full = dimU if best_full is None else min(best_full, dimU)
                # collision type: all seven N_P contain a common alpha != 0
                if s >= 1:
                    best_alpha = dimU if best_alpha is None else min(best_alpha, dimU)
        # structured candidates for the minima
        if n == 4:
            # three pairwise complementary planes at a basis triangle
            spread = [[1, 2], [4, 8], [1 ^ 4, 2 ^ 8]]
            NP = {P: [] for P in range(1, 8)}
            for P, B in zip((1, 2, 4), spread):
                NP[P] = B
            dimU, s, nr = u_data(NP, n)
            assert nr == 12 and dimU == 6
            best_full = min(best_full, dimU) if best_full else dimU
        bound_full = -(-3 * n // 2)
        bound_alpha = 6 + -(-3 * (n - 1) // 2)
        assert best_full is None or best_full >= bound_full
        assert best_alpha is None or best_alpha >= bound_alpha
        say("L5 n =", n, ("exhaustive" if exhaustive else "random"), cnt,
            "tuples: dim U = sum dim N_P - s and normal rank <= 2 dim U - 9 s",
            "always; full normal span: min dim U found", best_full,
            "(bound", str(bound_full) + "); with common alpha: min found",
            best_alpha, "(bound", str(bound_alpha) + ")")


# ---------------------------------------------------------------- L6
def set_partitions(seq):
    if not seq:
        yield []
        return
    first, rest = seq[0], seq[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


def l6():
    for t in (1, 2, 3):
        subs = G.subspaces(t)
        res = {}
        for part in set_partitions(list(range(t))):
            blocks = []
            for b in part:
                sp = {0}
                for i in b:
                    sp |= {x ^ (1 << i) for x in sp}
                blocks.append(frozenset(sp))
            for Ls in itertools.product(subs, repeat=3):
                if any(len(Ls[a] & Ls[b]) > 1 for a, b in ((0, 1), (0, 2), (1, 2))):
                    continue
                Lsum = {0}
                for Lc in Ls:
                    for x in Lc:
                        Lsum |= {y ^ x for y in Lsum}
                if any((1 << i) in Lsum for i in range(t)):
                    continue
                if any(len(Lc & bl) > 1 for Lc in Ls for bl in blocks):
                    continue
                # direct computation of the packet defect rank: image of
                # {(a0,a1,a2) : a0+a1+a2 = 0} under (a_c mod L_c)
                def cls(a, Lc):
                    return min(a ^ x for x in Lc)
                img = set()
                for a0 in range(1 << t):
                    for a1 in range(1 << t):
                        a2 = a0 ^ a1
                        img.add((cls(a0, Ls[0]), cls(a1, Ls[1]), cls(a2, Ls[2])))
                drank = len(img).bit_length() - 1
                dL = G.sdim(frozenset(Lsum))
                formula = 2 * t - sum(G.sdim(x) for x in Ls) + dL
                assert drank == formula
                colour_ranks = sum(t - G.sdim(x) for x in Ls)
                theta = colour_ranks - drank
                assert theta == t - dL
                key = (drank, theta, tuple(sorted(G.sdim(x) for x in Ls)), dL,
                       tuple(sorted(len(b) for b in part)))
                res[key] = res.get(key, 0) + 1
        say("L6 t =", t, ": (defect rank, theta, colour nullities, dim L, point blocks) -> count")
        for k in sorted(res):
            say("   ", k, res[k])
        if t == 2:
            assert all(k[0] == 4 for k in res)
        if t == 3:
            five = [k for k in res if k[0] == 5]
            assert all(k[1] == 1 and k[2] == (1, 1, 1) and k[3] == 2 and k[4] == (1, 1, 1)
                       for k in five)
    say("L6 t = 2: packet defect rank always 4; t = 3, rank 5: only theta = 1,",
        "three lines in L = even plane, three distinct points")


if __name__ == "__main__":
    rng = random.Random(20261221)
    l1()
    l2()
    l3()
    l4()
    l5(rng)
    l6()
    say("Block 1: all assertions passed")
