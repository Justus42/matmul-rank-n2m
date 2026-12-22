"""Satz 1 to 3, Hilfssatz K, Satz U and a consequence used in part 2, on own
product spans with two packets (theta = 2) over bases the report did not use.

There is no binary algorithm with packets.  As in the report, two packets are put
on top of a span with theta = 0, but with an own construction: packets with
random values, packets that plant an active Omega on the packet line, and packets
that plant an active Omega off the packet line (a foreign representative).
"""
import random
import sys
import time
from collections import Counter
from itertools import permutations
from gf2 import Basis, rank
from tensor import POINTS, LINES, ot, prod, tau, values
from span import Span
from bau import load, direct_sum


def packet_products(P, r):
    a, b, c = r                     # colour values P(x)a, P(x)b, P(x)c
    return [(P, P, b, a), (P, 0, a ^ c, a), (0, P, b, b ^ c)]


def plant_off_line(S0, P, rng):
    """Values r for a packet at P such that an Omega with l_alpha = P, l_beta = Q,
    l_gamma = P + Q and labels (e, 0, e) in colours (alpha, beta, gamma) lies in R."""
    cand = []
    for Q in POINTS:
        if Q == P:
            continue
        for al, be, ga in permutations(range(3)):
            if S0.W[Q, be].dim and S0.W[Q, ga].dim:
                cand.append((Q, al, be, ga))
    if not cand:
        return None
    Q, al, be, ga = rng.choice(cand)
    y = rng.choice(S0.W[Q, be].vecs()) ^ (rng.choice(S0.W[Q, be].vecs()) if rng.random() < .3 else 0)
    s = rng.choice(S0.W[Q, ga].vecs())
    if not y or not s:
        return None
    r = [rng.randrange(1, 1 << S0.m) for _ in range(3)]
    r[al], r[ga] = y ^ s, s
    return tuple(r)


def build(S0, base_terms, rng):
    m = S0.m
    same = rng.random() < 0.25
    P1 = rng.choice(POINTS)
    P2 = P1 if same else rng.choice([Q for Q in POINTS if Q != P1])
    mode = rng.choice(["random", "off", "off", "on"] if not same else ["random", "off", "off"])
    if mode == "on":
        # Omega (P1, P2) with labels (e1, e2, e1+e2): r_10 = x, r_21 = y, r_12 = r_22 = x+y
        x, y = rng.randrange(1, 1 << m), rng.randrange(1, 1 << m)
        r1 = (x, rng.randrange(1, 1 << m), x ^ y)
        r2 = (rng.randrange(1, 1 << m), y, x ^ y)
    else:
        rs = []
        for P in (P1, P2):
            r = plant_off_line(S0, P, rng) if mode == "off" and rng.random() < 0.8 else None
            rs.append(r or tuple(rng.randrange(1, 1 << m) for _ in range(3)))
        r1, r2 = rs
    packets = [(P1, r1), (P2, r2)]
    terms = list(base_terms)
    for P, r in packets:
        terms += packet_products(P, r)
    S = Span(m, terms, packets)
    if S.V.dim != S0.V.dim + 4 or S.beta != S0.beta or S.theta != 2:
        return None, mode
    if any(S.D[c].dim != S.beta[c] + 2 for c in range(3)):
        return None, mode
    # normal form of the report: the Y products of R span exactly the pair span plus
    # the six packet products (no further Y).  Spans outside it are counted, not used.
    Yb = Basis()
    for c, (mk1, mk2) in enumerate([((1, 1, 0, 0), (0, 1, 0, 1)),
                                     ((0, 0, 1, 1), (1, 0, 1, 0)),
                                     ((1, 0, 0, 0), (0, 0, 0, 1))]):
        for v in S.B[c].vecs():
            for mk in (mk1, mk2):
                Yb.add(sum(v << (k * 3 * m) for k in range(4) if mk[k]))
    for P, r in packets:
        for t in packet_products(P, r):
            Yb.add(prod(*t, m))
    assert all(S.R.contains(v) for v in Yb.vecs())
    if Yb.dim != 2 * sum(S.beta) + 6:
        return None, "dependent-Y"
    if Yb.dim != S.Ysp.dim:
        return None, "extra-Y"
    return S, mode


def label(S, c, d):
    m = S.m
    for t in range(4):
        v = d
        for i, (P, r) in enumerate(S.packets):
            if t >> i & 1:
                v ^= ot(P, r[c], m)
        if S.B[c].contains(v):
            return t
    raise AssertionError("value not in hull")


FAIL = Counter()


def ok(cond, name):
    if not cond:
        FAIL[name] += 1


def checks(S, st):
    m = S.m
    pk = S.packets
    (P1, r1), (P2, r2) = pk
    # Satz 1 (1): Pi(Y) = V and E_Y = B^E (+) <P_i (x) s_i>
    from tensor import Pi
    ok(rank([Pi(prod(*t, m), m) for t in S.ys]) == S.V.dim, "Pi(Y) = V")
    BE = [v for b in S.B for v in b.vecs()]
    Sv = [ot(P, r[0] ^ r[1] ^ r[2], m) for P, r in pk]
    ok(rank(BE) == sum(S.beta), "B^E direct")
    ok(S.EY.dim == sum(S.beta) + 2 and rank(BE + Sv) == S.EY.dim, "dim E_Y = beta + 2, E_Y = B^E + S")
    ok(all(S.EY.contains(v) for v in BE + Sv), "B^E + S in E_Y")
    # Satz 1 (2): class formula in all three colours, for every rank-one Omega
    reps = []
    for t in S.omegas:
        p, q, r0, r1_ = t
        x, y = r1_, r0                      # report: colour 0 = p (x) x, colour 1 = q (x) y
        val = values(*t)
        lab = [label(S, c, ot(val[c][0], val[c][1], m)) for c in range(3)]
        ok(lab[0] ^ lab[1] ^ lab[2] == 0, "labels sum to zero")
        n = [ot(q, x, m), ot(p, y, m), ot(q, x ^ y, m)]
        for i, (P, r) in enumerate(pk):
            if lab[1] >> i & 1:
                n[0] ^= ot(P, r[0], m)
                n[2] ^= ot(P, r[2], m)
            if lab[0] >> i & 1:
                n[1] ^= ot(P, r[1], m)
        pr = prod(*t, m)
        for c in range(3):
            ok(S.Ysp.contains(pr ^ tau(n[c], m)), "class formula")
            ok(all(S.Whc[c].contains(s) for s in __import__("tensor").slices(n[c], m)), "representative in A (x) What_c")
        reps.append(n[0])
        if lab[0] or lab[1]:
            st["active"] += 1
        st["omegas"] += 1
    # Satz 1 (3): the classes span Q = E / E_Y
    ok(rank(S.EY.vecs() + reps) == 3 * m, "classes span Q")
    # Satz 2 and the hull formula
    nq = 3 * m - S.EY.dim
    ex = []
    for c in range(3):
        aw = [ot(P, u, m) for P in (1, 2, 4) for u in S.Whc[c].vecs()]
        ok(rank(S.EY.vecs() + aw) == 3 * m, "colour span")
        e = 3 * S.Whc[c].dim - S.beta[c] - nq
        inter = S.EY.dim + 3 * S.Whc[c].dim - 3 * m
        ok(e == inter - S.beta[c] and e >= 0, "excess formula, e_c >= 0")
        ok(rank(S.Wc[c].vecs() + [r1[c], r2[c]]) == S.Whc[c].dim, "What_c = W_c + <r_1c, r_2c>")
        ex.append(e)
    # Satz 3 (R2) and the degree bound for point-direct colours
    for c in range(3):
        if not S.point_direct(c):
            continue
        st["pd"] += 1
        for t in S.omegas:
            val = values(*t)
            l = val[c][0]
            tl = label(S, c, ot(l, val[c][1], m))
            allowed = 0
            for i, (P, r) in enumerate(pk):
                if P == l:
                    allowed |= 1 << i
            ok(tl & ~allowed == 0, "foreign representative in a point-direct colour")
        for b in range(3):
            if b != c:
                delta = sum(2 * S.Wh[P, c].dim - S.rkP(c, b, P) for P in POINTS)
                ok(delta <= ex[c], "degree bound")
                if ex[c] == 0:
                    st["rigid_like"] += 1
    # Hilfssatz K, on every rank-one Omega (all combinations of the basis solutions
    # of each left matrix, up to 2^10 of them)
    allom = []
    for (p, q), ss in S.sols.items():
        if not (p and q and p != q):
            continue
        k = min(len(ss), 10)
        for cb in range(1, 1 << k):
            r0 = r1_ = 0
            for j in range(k):
                if cb >> j & 1:
                    r0 ^= ss[j][0]; r1_ ^= ss[j][1]
            allom.append((p, q, r0, r1_))
    for t in allom:
        val = values(*t)
        for c in range(3):
            l = val[c][0]
            tl = label(S, c, ot(l, val[c][1], m))
            if not tl:
                continue
            if P1 != P2:
                for i, (P, r) in enumerate(pk):
                    if tl == 1 << i and l != P:
                        st["K"] += 1
                        ok(S.Wc[c].contains(r[c]), "Hilfssatz K")
            elif l != P1:
                st["K"] += 1
                v = (r1[c] if tl & 1 else 0) ^ (r2[c] if tl & 2 else 0)
                ok(S.Wc[c].contains(v), "Hilfssatz K, equal points")
    # consequence (part 2): two right-direct colours force t <= 1 in the third, if an
    # active Omega leaves the packet line (any active Omega when P1 = P2)
    line12 = [L for L in LINES if P1 in L and P2 in L]
    off_active = False
    for t in S.omegas:
        val = values(*t)
        labs = [label(S, c, ot(val[c][0], val[c][1], m)) for c in range(3)]
        pts = {val[c][0] for c in range(3)}
        if any(labs) and (P1 == P2 or pts != set(line12[0])):
            off_active = True
    direct = [S.Whc[c].dim == S.beta[c] + 2 for c in range(3)]
    for c in range(3):
        if off_active and sum(direct[d] for d in range(3) if d != c) == 2:
            st["two_direct"] += 1
            ok(S.Whc[c].dim <= S.Wc[c].dim + 1, "two right-direct colours")
    # Satz U on these spans
    for a, b, c in permutations(range(3)):
        u = S.satz_u(a, b, c)
        ok(u["step1"] and u["holds"] and u["chain"], "Satz U with packets")
    st["spans"] += 1


def lemma_h_k(rng, n):
    """Lemma H and Hilfssatz K as pure linear algebra on random point spaces."""
    from gf2 import kernel_combos
    hk = 0
    for _ in range(n):
        m = rng.choice([2, 3, 4, 5])
        # Lemma H: solutions of sum_P P (x) v_P = 0 are v_P = x(P) + x0
        imgs, lab = [], []
        for P in POINTS:
            for k in range(m):
                imgs.append(ot(P, 1 << k, m)); lab.append((P, k))
        sol = kernel_combos(imgs)
        assert len(sol) == 4 * m
        for cb in sol:
            v = {P: 0 for P in POINTS}
            for idx, (P, k) in enumerate(lab):
                if cb >> idx & 1:
                    v[P] |= 1 << k
            x0 = v[1] ^ v[2] ^ v[3]          # a line sums to x0
            assert all(v[P] ^ v[Q] ^ v[P ^ Q] == x0 for P in POINTS for Q in POINTS if P != Q)
        # Hilfssatz K: R (x) rho + P (x) r in sum_Q Q (x) W_Q (R != P) forces r in sum W_Q
        Wq = {Q: Basis(rng.randrange(1 << m) for _ in range(rng.randint(0, 2))) for Q in POINTS}
        R, P = rng.sample(POINTS, 2)
        gens = [ot(Q, u, m) for Q in POINTS for u in Wq[Q].vecs()]
        imgs = gens + [ot(R, 1 << k, m) for k in range(m)] + [ot(P, 1 << k, m) for k in range(m)]
        Wsum = Basis(u for Q in POINTS for u in Wq[Q].vecs())
        g = len(gens)
        for cb in kernel_combos(imgs):
            r = sum(1 << k for k in range(m) if cb >> (g + m + k) & 1)
            assert Wsum.contains(r)
            hk += 1
    return hk


def main(n):
    rng = random.Random(777)
    st = Counter()
    t0 = time.time()
    bases = []
    for name in ("HK6", "HK7"):
        m, terms = load(name)
        bases.append((name, m, terms))
    for _ in range(4):
        names = [rng.choice(["HK5", "HK6", "HK7"]) for _ in range(2)]
        m, terms = direct_sum([load(x) for x in names], rng)
        bases.append(("+".join(names), m, terms))
    modes = Counter()
    for name, m, terms in bases:
        S0 = Span(m, terms)
        assert S0.theta == 0
        done = tries = 0
        while done < n and tries < 30 * n:
            tries += 1
            S, mode = build(S0, terms, rng)
            if S is None:
                if mode == "extra-Y":
                    modes["discarded: further Y products"] += 1
                if mode == "dependent-Y":
                    modes["discarded: packet products dependent on the pairs"] += 1
                continue
            checks(S, st)
            modes[mode] += 1
            done += 1
        print(f"{name}: m={m}, {done} spans with two packets ({tries} tries)")
    print("modes:", dict(modes))
    print(f"rank-one Omega products checked: {st['omegas']}, active among them: {st['active']}")
    print(f"point-direct colours: {st['pd']}, with excess 0: {st['rigid_like']} (ordered pairs)")
    print(f"foreign representatives tested against Hilfssatz K: {st['K']}")
    print(f"third colours under two right-direct colours with an active Omega off the line: {st['two_direct']}")
    print(f"Lemma H and Hilfssatz K on random point spaces: {lemma_h_k(rng, 300)} kernel vectors")
    print(f"failed checks: {dict(FAIL) if FAIL else 'none'} ({time.time() - t0:.0f} s)")
    assert not FAIL


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 25)
