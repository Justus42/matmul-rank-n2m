#!/usr/bin/env python3
"""Finite checks for Satz K (report opus-satz-k-d-allgemein.md).

Pure Python 3, no third-party packages.

  1  weights: for lambda = (s(s+t), t(s+t), st) the inverses eps_c = 1/lambda_c
     sum to zero (checked over GF(256) for all s, t with st(s+t) != 0)
  2  label identity of Teil A over GF(16): for every eps_0, eps_1 with
     eps_2 = eps_0 + eps_1 != 0, every rank-one shape with left values in the
     plane L = ker f, every solution of the three contracted equations
         l_c (x) a_c = eps_c g(t_c),   t_2 = t_0 + t_1,
     satisfies  Z := q (x) a_0 = eps_0 g(t_1).  dim M = 1 suffices because the
     equations are coordinatewise in M.
  3  Teil C (all products aligned): exhaustive for small sizes, sampled for
     larger ones.  E: X -> A (x) M binary, M = F_2^a.  If the span of all
     aligned rank-one products contains tau(A (x) X), then
         E(X) = A (x) M_bin,  M_bin = sum_f (f (x) id) E(X),
     hence rank E is divisible by three.  Also: no aligned image of
     codimension one or two in A (x) M.
Exit code 0 iff every assertion holds.
"""

import random
import sys

# ------------------------------------------------------------------ fields


def gf_mul(a, b, poly, deg):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> deg & 1:
            a ^= poly
    return r


def gf_inv(a, poly, deg):
    # brute force, fields are tiny
    for b in range(1, 1 << deg):
        if gf_mul(a, b, poly, deg) == 1:
            return b
    raise ZeroDivisionError


P16, D16 = 0b10011, 4          # x^4 + x + 1
P256, D256 = 0x11B, 8          # x^8 + x^4 + x^3 + x + 1


def section1():
    print("== 1. weights lambda = (s(s+t), t(s+t), st) ==")
    mul = lambda a, b: gf_mul(a, b, P256, D256)
    inv = {a: gf_inv(a, P256, D256) for a in range(1, 256)}
    n = 0
    for s in range(1, 256):
        for t in range(1, 256):
            if s == t:
                continue
            l0 = mul(s, s ^ t)
            l1 = mul(t, s ^ t)
            l2 = mul(s, t)
            assert inv[l0] ^ inv[l1] ^ inv[l2] == 0
            n += 1
    print(f"sum of inverses is zero for all {n} pairs (s, t) in GF(256): ok")
    # F_2-independence of lambda_0, lambda_1, lambda_2 as polynomials:
    # s^2+st, st+t^2, st have monomial supports {s^2,st}, {st,t^2}, {st};
    # their 0/1 coefficient vectors are independent.
    vecs = [0b110, 0b011, 0b010]   # bits: s^2, st, t^2
    span = {0}
    for v in vecs:
        assert v not in span
        span |= {x ^ v for x in span}
    print("lambda_0, lambda_1, lambda_2 are F_2-independent polynomials: ok")


def section2():
    print("== 2. label identity Z = eps_0 g(t_1) over GF(16) ==")
    mul = lambda a, b: gf_mul(a, b, P16, D16)
    inv = {a: gf_inv(a, P16, D16) for a in range(1, 16)}

    def tens(p, a):           # p in A = F_2^3 (int), a in M = GF(16)
        return tuple(a if p >> k & 1 else 0 for k in range(3))

    def add(u, v):
        return tuple(x ^ y for x, y in zip(u, v))

    def scal(c, u):
        return tuple(mul(c, x) for x in u)

    L = [1, 2, 3]             # the plane ker f, f = third coordinate
    cnt_omega = cnt_y = 0
    for e0 in range(1, 16):
        for e1 in range(1, 16):
            e2 = e0 ^ e1
            if e2 == 0:
                continue
            # Omega shapes: p, q independent in L
            for p in L:
                for q in L:
                    if p == q:
                        continue
                    sols = 0
                    for a0 in range(16):
                        for a1 in range(16):
                            G0 = tens(p, mul(a0, inv[e0]))   # forced by colour 0
                            G1 = tens(q, mul(a1, inv[e1]))   # forced by colour 1
                            lhs = tens(p ^ q, a0 ^ a1)
                            rhs = scal(e2, add(G0, G1))       # g(t_2) = g(t_0)+g(t_1)
                            if lhs != rhs:
                                continue
                            sols += 1
                            Z = tens(q, a0)
                            assert Z == scal(e0, G1)
                            assert mul(a0, inv[e0]) == mul(a1, inv[e1])  # s_0 = s_1
                            cnt_omega += 1
                    assert sols == 16
            # Y shapes, point P in L
            for P in L:
                for a in range(16):
                    # (P, P): colour 2 component zero, t_0 = t_1 = t
                    G = tens(P, mul(a, inv[e0]))          # from colour 0
                    a1 = mul(e1, mul(a, inv[e0]))         # colour 1: P a1 = e1 G
                    assert tens(P, a1) == scal(e1, G)
                    Z = tens(P, a)
                    assert Z == scal(e0, G)
                    # (0, P): t_0 = 0, t_1 = t_2 = t; x = rho_1 + rho_2
                    G = tens(P, mul(a, inv[e1]))          # colour 1: P a1 = e1 G, a1 = a
                    a2 = mul(e2, mul(a, inv[e1]))         # colour 2: P a2 = e2 G
                    Z = tens(P, a ^ a2)                   # q (x) f E(x), f E(x) = a1 + a2
                    assert Z == scal(e0, G)
                    # (P, 0): Z = 0 and t_1 = 0
                    cnt_y += 1
    print(f"Omega solutions checked: {cnt_omega}; Y cases checked: {cnt_y}; all"
          " satisfy Z = eps_0 g(t_1): ok")


# ------------------------------------------------------------- section 3

def rank_basis(vectors):
    basis = {}
    for v in vectors:
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                break
    return basis


def reduce(v, basis):
    while v:
        h = v.bit_length() - 1
        if h in basis:
            v ^= basis[h]
        else:
            return v
    return 0


def check_E(cols, a, m):
    """cols[i] = E(e_i) as int with bit (k*a + j) for e_k (x) mu_j.
    Returns (hyp, concl, rankE)."""
    nx = 1 << m
    Ex = [0] * nx
    for x in range(nx):
        v = 0
        for i in range(m):
            if x >> i & 1:
                v ^= cols[i]
        Ex[x] = v
    # p (x) M values
    def ptens(p, mu):
        v = 0
        for k in range(3):
            if p >> k & 1:
                v |= mu << (a * k)
        return v
    pM = [set(ptens(p, mu) for mu in range(1 << a)) for p in range(8)]
    S = [[x for x in range(nx) if (p == 0 or Ex[x] in pM[p])] for p in range(8)]
    Sset = [set(s) for s in S]
    # encode A (x) X: bit (k*m + i) for e_k (x) x_i; product blocks of 3m bits
    W = 3 * m
    def tAX(p, x):
        v = 0
        for k in range(3):
            if p >> k & 1:
                v |= x << (m * k)
        return v
    basis = {}
    full = 4 * W
    for p in range(8):
        for q in range(8):
            if p == 0 and q == 0:
                continue
            for x in S[p]:
                for y in S[q]:
                    if (x ^ y) not in Sset[p ^ q]:
                        continue
                    if x == 0 and y == 0:
                        continue
                    vec = (tAX(p, x) | (tAX(p, y) << W) | (tAX(q, x) << (2 * W))
                           | (tAX(q, y) << (3 * W)))
                    v = vec
                    while v:
                        h = v.bit_length() - 1
                        if h in basis:
                            v ^= basis[h]
                        else:
                            basis[h] = v
                            break
                    if len(basis) == full:
                        break
    hyp = True
    for k in range(3):
        for i in range(m):
            t = (1 << (m * k + i))
            tau = (t << W) | (t << (2 * W))
            if reduce(tau, basis):
                hyp = False
                break
        if not hyp:
            break
    # conclusion: E(X) == A (x) M_bin
    imgE = rank_basis(cols)
    rankE = len(imgE)
    slices = []
    for c in cols:
        for k in range(3):
            slices.append((c >> (a * k)) & ((1 << a) - 1))
    mb = rank_basis(slices)
    AMb = [ptens(1 << k, mu) for k in range(3) for mu in mb.values()]
    concl = (len(rank_basis(AMb)) == rankE and all(reduce(v, imgE) == 0 for v in AMb))
    return hyp, concl, rankE


def section3():
    print("== 3. Teil C: aligned products spanning tau(E) force E(X) = A (x) M_bin ==")
    rng = random.Random(20261225)
    runs = [(1, 1, None), (1, 2, None), (1, 3, None), (2, 1, None), (2, 2, None),
            (1, 4, 400), (2, 3, 400), (3, 2, 400), (3, 3, 150)]
    tot_hyp = 0
    ranks_hyp = set()
    for a, m, sample in runs:
        nb = 3 * a
        if sample is None:
            space = range(1 << (nb * m))
            def gen():
                for code in space:
                    yield [(code >> (nb * i)) & ((1 << nb) - 1) for i in range(m)]
            it = gen()
            label = "exhaustive"
        else:
            def gen2():
                for _ in range(sample):
                    yield [rng.randrange(1 << nb) for _ in range(m)]
            it = gen2()
            label = f"sample {sample}"
        n = h = c = hc = 0
        nonaligned_image = 0
        for cols in it:
            hyp, concl, rk = check_E(cols, a, m)
            n += 1
            h += hyp
            c += concl
            if hyp:
                assert concl, (a, m, cols)
                ranks_hyp.add((a, rk))
                hc += 1
            if not concl:
                nonaligned_image += 1
        tot_hyp += h
        print(f"a={a} m={m} ({label}): {n} maps, hypothesis holds {h},"
              f" conclusion holds {c}, image not of form A(x)M_bin: {nonaligned_image}")
        assert nonaligned_image > 0 or a == 1 and m == 1
    # hand-built maps of image codimension one and two in A (x) M (a = 2):
    # aligned products cannot span tau(E)
    for a, m, cols in [(2, 5, [0b000001, 0b000010, 0b000100, 0b001000, 0b110000]),
                       (2, 4, [0b000011, 0b000100, 0b011000, 0b100001])]:
        hyp, concl, rk = check_E(cols, a, m)
        print(f"a={a} m={m} image rank {rk} of {3 * a}: hypothesis {hyp},"
              f" conclusion {concl}")
        assert rk in (3 * a - 1, 3 * a - 2) and not hyp and not concl
    # full-rank positive controls with a = 2: E surjective onto A (x) M = F_2^6
    unit = [1 << i for i in range(6)]
    for m, cols in [(6, unit), (7, unit + [0b101101]), (7, unit + [0])]:
        hyp, concl, rk = check_E(cols, 2, m)
        print(f"a=2 m={m} surjective E (rank {rk}): hypothesis {hyp}, conclusion {concl}")
        assert rk == 6 and hyp and concl
        ranks_hyp.add((2, rk))
    # codimension one with a = 2 and m = 6 (one column repeated)
    hyp, concl, rk = check_E(unit[:5] + [unit[0]], 2, 6)
    print(f"a=2 m=6 image rank {rk}: hypothesis {hyp}, conclusion {concl}")
    assert rk == 5 and not hyp and not concl
    print("ranks of E where the hypothesis holds (a, rank):", sorted(ranks_hyp))
    assert all(rk % 3 == 0 for _, rk in ranks_hyp)
    assert tot_hyp > 0
    print("whenever aligned products span tau(E): E(X) = A (x) M_bin, rank in 3Z: ok")


def main():
    section1()
    section2()
    section3()
    print("ALL CHECKS PASSED (satz_k_proben.py)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
