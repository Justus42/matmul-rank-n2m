"""Checks for opus-14-3-normalen.md (profile 14.3 over F_2, theta >= 1).

Standard library only.  Blocks:
  zweige    branch arithmetic: hull bounds, forced equality, point price vs |Omega|
  inj       injectivity of alpha at alpha = 0 (no Omega-shaped vector over K)
  variante  Satz B under direct colour hulls only (s_c >= 1 allowed), random tests
  kappa     counter-check: one extra dimension on the (8,8,8) coupling model
  karte     m = 13, 14, 15: what direct colour hulls would give

Notation as in the report: A = F_2^3 (points 1..7 as bitmasks), K = F_2^2,
M = F_2^4, colours 0, 1, 2; an Omega with left matrix (p, q) sits at p in
colour 0, at q in colour 1 and at p + q in colour 2.

Usage: python3 normalen.py BLOCK [--counter-check]
"""
import os
import sys
import json
import random
from itertools import product, combinations

PTS = list(range(1, 8))
KN = [1, 2, 3]
HERE = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------- GF(2)
def rank(vecs):
    piv = {}
    for v in vecs:
        while v:
            hb = v.bit_length() - 1
            if hb in piv:
                v ^= piv[hb]
            else:
                piv[hb] = v
                break
    return len(piv)


def span(vecs):
    out = {0}
    for v in vecs:
        if v not in out:
            out |= {x ^ v for x in out}
    return out


def basis(sub):
    b = []
    for v in sorted(sub):
        if v and rank(b + [v]) > len(b):
            b.append(v)
    return b


def dot(x, y):
    return bin(x & y).count("1") % 2


# ---------------------------------------------------------------- tensors
def tensor(a, b, nb):
    """a (x) b with a in F_2^3, b in F_2^nb, as a 3*nb bit vector"""
    v = 0
    for i in range(3):
        if a >> i & 1:
            v |= b << (nb * i)
    return v


def _sq(r, alpha):
    """r (x) r (x) alpha in A (x) A (x) M, 36 bits"""
    v = 0
    for i in range(3):
        for j in range(3):
            if (r >> i & 1) and (r >> j & 1):
                v |= alpha << (4 * (3 * i + j))
    return v


def normal(p, q):
    n = [x for x in PTS if not dot(x, p) and not dot(x, q)]
    assert len(n) == 1
    return n[0]


# ================================================================ zweige
def splits(total, lower):
    out = []
    for b in product(*[range(lo, total + 1) for lo in lower]):
        if sum(b) == total:
            out.append(b)
    return out


def zweige(counter):
    """Hull bounds u_c <= dim D_c - kappa_c, sum of bounds, point price."""
    print("== Block zweige ==")
    print("Rule (A*): sum_c u_c >= 24 always; sum = 24 iff the colour hulls are direct;")
    print("then O <= 2 min_c (u_c + s_c) <= 16.  At theta = 1: sum_c u_c = 28 - sum_c kappa_c.")
    rows = []
    # H2 (b): pi' = 3, (0,0,1), Q = R, beta = 24, delta = (2,1,1), kappa = (0,2,2)
    for b in splits(24, (6, 8, 8)):
        rows.append(("H2(b)", "billig/billig", b, (2, 1, 1), (0, 2, 2), 16))
    # H3b: pi' = 4, (0,1,1), beta = 23, delta = (1,2,2), order (c0, d, third)
    for b in splits(23, (9, 7, 6)):
        rows.append(("H3b", "billig c0/billig d", b, (1, 2, 2), (2, 2, 0), 17))
    for b in splits(23, (9, 6, 6)):
        rows.append(("H3b", "zweimal billig in c0", b, (1, 2, 2), (4, 0, 0), 17))
    # pi' = 4, theta = 1: packet collision of rank-2 type (H3a and H3b alike)
    for b in splits(23, (9, 6, 6)):
        rows.append(("pi'=4", "Paketkollision Rang 2", b, (1, 2, 2), (4, 0, 0), 17))
    # pi' = 4, theta = 1: packet collision collinear cheap, nothing else known
    for b in splits(23, (9, 6, 6)):
        rows.append(("H3a", "Paketkollision kollinear", b, (1, 2, 2), (2, 0, 0), 17))
    if counter:
        # counter-check: forget the K-content of the collisions (wrong input)
        rows = [(z, t + " [ohne K-Anteil]", b, d, (0, 0, 0), o)
                for (z, t, b, d, k, o) in rows]
    print("%-6s %-28s %-12s %-12s %4s %4s %6s %4s  %s" % (
        "Zweig", "Zeile", "beta", "u <=", "Sum", "dir", "2min", "|Om|", "Ergebnis"))
    for z, t, b, d, k, om in rows:
        ub = tuple(bi + di - ki for bi, di, ki in zip(b, d, k))
        tot = sum(ub)
        direct = tot == 24
        if tot < 24:
            res = "Widerspruch schon zu sum u >= 24"
        elif direct:
            # s_c >= 1 needs u_c >= 11; all bounds here are <= 10
            assert max(ub) <= 10
            cap = 2 * min(ub)
            res = "ausgeschlossen (%d < %d)" % (cap, om) if cap < om else \
                "Schranke %d = |Omega|, B allein reicht nicht" % cap
        else:
            cap = None
            res = "nicht direkt erzwungen (fehlen %d)" % (tot - 24)
        print("%-6s %-28s %-12s %-12s %4d %4s %6s %4d  %s" % (
            z, t, str(b), str(ub), tot, "ja" if direct else "nein",
            "-" if cap is None else str(cap), om, res))


# ================================================================ inj
def tk(a, k):
    """a (x) k in A (x) K as 6-bit vector"""
    return tensor(a, k, 2) if k else 0


def omega_shaped(E):
    """all (p, q, x, y), (x, y) != 0, with p(x)x in E0, q(x)y in E1, (p+q)(x)(x+y) in E2"""
    hits = []
    for p, q in product(PTS, repeat=2):
        if p == q:
            continue
        for x, y in product(range(4), repeat=2):
            if x == 0 and y == 0:
                continue
            if tk(p, x) in E[0] and tk(q, y) in E[1] and tk(p ^ q, x ^ y) in E[2]:
                hits.append((p, q, x, y))
    return hits


def line_space(pts, k):
    return span([tk(a, k) for a in pts])


def lemma_h_relations():
    """cheap relations sum_R R (x) w_R = 0, w_R in K, admissible under f_1 <= 1"""
    rels = []
    for imgs in product(range(4), repeat=3):
        def x(r):
            v = 0
            for i in range(3):
                if r >> i & 1:
                    v ^= imgs[i]
            return v
        rk = {1: 0, 2: 1, 4: 2}[len({x(r) for r in range(8)})]
        for x0 in range(4):
            w = {r: x(r) ^ x0 for r in PTS}
            for P, Q in combinations(PTS, 2):
                if not w[P] or not w[Q]:
                    continue
                pure = [(r, w[r]) for r in PTS if r not in (P, Q) and w[r]]
                ks = [kk for _, kk in pure]
                if not pure or len(ks) != len(set(ks)):
                    continue
                typ = "kollinear" if rk == 1 else "rang2"
                vecs = [tk(P, w[P]), tk(Q, w[Q])] + [tk(r, kk) for r, kk in pure]
                rels.append((typ, P, Q, span(vecs)))
    return rels


def inj(counter):
    print("== Block inj ==")
    pairs = list(combinations(PTS, 2))
    zero = {0}
    stats = {}

    def run(name, configs):
        n = bad = 0
        for E in configs:
            n += 1
            if omega_shaped(E):
                bad += 1
        stats[name] = (n, bad)
        print("%-34s configurations %6d  with Omega-shaped K-vector %d" % (name, n, bad))

    # H2 (b): E0 = 0, E_c = <P,Q> (x) k_c, k1 != k2 (k1 = k2 as counter-check)
    def h2b():
        for (P, Q) in pairs:
            for k1, k2 in product(KN, repeat=2):
                if (k1 == k2) != counter:
                    continue
                yield [zero, line_space((P, Q), k1), line_space((P, Q), k2)]
    run("H2(b)" + (" k1 = k2" if counter else ""), h2b())

    # H3b billig c0 / billig d: two colours with <.,.> (x) k, k distinct, third 0
    def h3b_two_colours():
        for c0, d in product(range(3), repeat=2):
            if c0 == d:
                continue
            for pq, pq2 in product(pairs, repeat=2):
                for k0, kd in product(KN, repeat=2):
                    if k0 == kd:
                        continue
                    E = [zero, zero, zero]
                    E[c0] = line_space(pq, k0)
                    E[d] = line_space(pq2, kd)
                    yield E
    run("H3b billig c0/billig d", h3b_two_colours())

    def h3b_twice():
        for c0 in range(3):
            for pq, pq2 in product(pairs, repeat=2):
                for k, k2 in product(KN, repeat=2):
                    if k == k2:
                        continue
                    E = [zero, zero, zero]
                    E[c0] = span(list(line_space(pq, k)) + list(line_space(pq2, k2)))
                    yield E
    run("H3b zweimal billig in c0", h3b_twice())

    rels = lemma_h_relations()
    dims = {}
    for typ, P, Q, sp in rels:
        dims.setdefault(typ, set()).add(rank(list(sp)))
    print("Lemma H relations: kollinear %d (K-dims %s), rang2 %d (K-dims %s)" % (
        sum(1 for r in rels if r[0] == "kollinear"), sorted(dims["kollinear"]),
        sum(1 for r in rels if r[0] == "rang2"), sorted(dims["rang2"])))

    def rang2():
        for c0 in range(3):
            for typ, P, Q, sp in rels:
                if typ != "rang2":
                    continue
                E = [zero, zero, zero]
                E[c0] = sp
                yield E
    run("Paketkollision Rang 2 (E sonst 0)", rang2())

    # always shown: three cheap colours over the three lines of K (not a case of
    # the report): Omega-shaped vectors exist, so the test is not vacuous
    E = [line_space((1, 2), 1), line_space((1, 2), 2), line_space((1, 2), 3)]
    hits = omega_shaped(E)
    print("drei billige Farben ueber allen drei Kerngeraden: %d Omega-foermige Vektoren, z.B. %s"
          % (len(hits), hits[0] if hits else None))


# ================================================================ variante
def hulls(M):
    U = []
    for c in range(3):
        U.append([_sq(r, a) for r in PTS for a in basis(M[c][r - 1])])
    return U


def analyse(M):
    U = hulls(M)
    u = [rank(Uc) for Uc in U]
    tot = rank(U[0] + U[1] + U[2])
    s = []
    for c in range(3):
        inter = set(range(16))
        for r in PTS:
            inter &= M[c][r - 1]
        s.append(rank(list(inter)))
    Z = {}
    for p, q in product(PTS, repeat=2):
        if p != q:
            Z[p, q] = M[0][p - 1] & M[1][q - 1] & M[2][(p ^ q) - 1]
    nr = rank([tensor(normal(p, q), a, 4) for (p, q), S in Z.items() for a in S])
    O = sum(rank(list(S)) for S in Z.values())
    return u, tot, s, Z, nr, O


def row_test(M, Z):
    """for each colour c and point R: is F_{c,R} injective; returns list of
    (c, R, sum dim Z in row, rank of the image, bound 2 dim M_{c,R})"""
    out = []
    for c in range(3):
        for R in PTS:
            imgs, d = [], 0
            for (p, q), S in Z.items():
                pt = (p, q, p ^ q)[c]
                if pt != R:
                    continue
                b = basis(S)
                d += len(b)
                imgs += [tensor(normal(p, q), a, 4) for a in b]
            out.append((c, R, d, rank(imgs), 2 * rank(list(M[c][R - 1]))))
    return out


def random_model(rng, full_colour):
    gens = [[[] for _ in PTS] for _ in range(3)]
    for _ in range(rng.randint(4, 9)):
        p, q = rng.sample(PTS, 2)
        a = rng.randint(1, 15)
        gens[0][p - 1].append(a)
        gens[1][q - 1].append(a)
        gens[2][(p ^ q) - 1].append(a)
    if full_colour is not None:
        m = rng.randint(1, 15)
        for r in PTS:
            gens[full_colour][r - 1].append(m)
    return [[span(g) for g in col] for col in gens]


def variante(counter):
    print("== Block variante ==")
    rng = random.Random(143)
    tested = direct_n = with_s = nonvac = fails = bound_fail = 0
    for it in range(3000):
        full = None if it % 2 == 0 else it % 3
        M = random_model(rng, full)
        u, tot, s, Z, nr, O = analyse(M)
        tested += 1
        if tot != sum(u):
            continue
        direct_n += 1
        if max(s) >= 1:
            with_s += 1
        for c, R, d, rk, cap in row_test(M, Z):
            if d >= 2:
                nonvac += 1
            if rk != d:
                fails += 1
            if d > cap:
                bound_fail += 1
    print("random models %d, colour hulls direct %d, of these with some s_c >= 1: %d" % (
        tested, direct_n, with_s))
    print("rows with sum dim Z >= 2: %d; rows with non-injective F: %d; rows above 2 dim M: %d" % (
        nonvac, fails, bound_fail))
    # explicit model without directness: alpha at (1,2) and (1,3), n(1,2) = n(1,3)
    M = [[set([0]) for _ in PTS] for _ in range(3)]
    a = 1
    for c, r in [(0, 1), (1, 2), (1, 3), (2, 3), (2, 2)]:
        M[c][r - 1] = {0, a}
    u, tot, s, Z, nr, O = analyse(M)
    bad = [t for t in row_test(M, Z) if t[2] != t[3]]
    print("explicit non-direct model: sum u = %d, dim of sum = %d, rows with non-injective F: %s"
          % (sum(u), tot, [(c, R) for c, R, _, _, _ in bad]))
    if counter:
        # counter-check: the same random models without the directness filter
        rng = random.Random(143)
        f2 = 0
        for it in range(3000):
            full = None if it % 2 == 0 else it % 3
            M = random_model(rng, full)
            u, tot, s, Z, nr, O = analyse(M)
            f2 += sum(1 for t in row_test(M, Z) if t[2] != t[3])
        print("counter-check without directness filter: rows with non-injective F: %d" % f2)


# ================================================================ kappa
def kappa(counter):
    print("== Block kappa ==")
    fn = os.path.join(HERE, "..", "opus-14-3-acht", "kappa-modell-888.txt")
    line = open(fn).read().split("MODELL ")[1]
    M0 = [[set(S) | {0} for S in col] for col in json.loads(line)["M"]]
    u, tot, s, Z, nr, O = analyse(M0)
    print("kappa model (8,8,8): u = %s, dim sum = %d, s = %s, normal rank %d, O = %d, 2 min(u+s) = %d"
          % (u, tot, s, nr, O, 2 * min(x + y for x, y in zip(u, s))))
    best = None
    count = 0
    for c in range(3):
        for r in PTS:
            for a in range(1, 16):
                if a in M0[c][r - 1]:
                    continue
                M = [[set(S) for S in col] for col in M0]
                M[c][r - 1] = span(list(M[c][r - 1]) + [a])
                u, tot, s, Z, nr, O = analyse(M)
                if nr != 12:
                    continue
                count += 1
                cap = 2 * min(x + y for x, y in zip(u, s))
                key = (O - cap, O)
                if best is None or key > best[0]:
                    best = (key, c, r, a, u, tot, s, O, cap)
    key, c, r, a, u, tot, s, O, cap = best
    print("one extra vector, %d models with normal rank 12" % count)
    print("best: colour %d, point %d, vector %d: u = %s (sum %d), dim of sum %d, s = %s, O = %d, 2 min(u+s) = %d"
          % (c, r, a, u, sum(u), tot, s, O, cap))
    print("point price O <= 2 min(u+s) %s for every one-vector extension" % (
        "fails" if O > cap else "holds"))
    # random models with full normal rank and spanning hulls, not direct
    rng = random.Random(7)
    best = None
    viol = n = 0
    for it in range(20000):
        gens = [[[] for _ in PTS] for _ in range(3)]
        for _ in range(rng.randint(6, 14)):
            p, q = rng.sample(PTS, 2)
            a = rng.randint(1, 15)
            gens[0][p - 1].append(a)
            gens[1][q - 1].append(a)
            gens[2][(p ^ q) - 1].append(a)
        M = [[span(g) for g in col] for col in gens]
        u, tot, s, Z, nr, O = analyse(M)
        if nr != 12 or tot != 24:
            continue
        n += 1
        cap = 2 * min(x + y for x, y in zip(u, s))
        if (O > cap) != counter:
            viol += 1
            if best is None or sum(u) < best[0]:
                best = (sum(u), u, s, O, cap)
    print("random models with normal rank 12 and sum of hulls 24: %d; with O > 2 min(u+s): %d"
          % (n, viol))
    print("smallest sum u among them: %s" % (best,))


# ================================================================ karte
def karte(counter):
    print("== Block karte ==")
    print("m  dim V  sum dim D_c (theta=1)  kappa for direct hulls  |Omega| = m+1+s  s allowed by O <= 16")
    for m in (13, 14, 15):
        dimV = 2 * m - 1
        need = dimV + 1 - 24
        smax = 15 - m if not counter else 16 - m
        print("%2d %5d %10d %22d %14s %14s" % (m, dimV, dimV + 1, need, "%d + s" % (m + 1),
                                               "s <= %d" % smax))


BLOCKS = {"zweige": zweige, "inj": inj, "variante": variante, "kappa": kappa, "karte": karte}

if __name__ == "__main__":
    args = sys.argv[1:]
    counter = "--counter-check" in args
    names = [a for a in args if not a.startswith("--")] or list(BLOCKS)
    for nm in names:
        BLOCKS[nm](counter)
