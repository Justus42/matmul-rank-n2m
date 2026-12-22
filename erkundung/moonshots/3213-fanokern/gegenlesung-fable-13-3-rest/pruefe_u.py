"""Colour quotient inequality (Satz U) and its step 1 on spans not used in the report."""
import random
import sys
import time
from itertools import permutations
from collections import Counter
from bau import load, load65, direct_sum, coloured_trivial, random_product
from span import Span

ORDERS = list(permutations(range(3)))


def check(label, m, terms, stats, verbose=False):
    S = Span(m, terms)
    rows = []
    for a, b, c in ORDERS:
        u = S.satz_u(a, b, c)
        assert u["step1"], (label, a, b, c, "step 1")
        assert u["holds"] and u["chain"], (label, a, b, c, u)
        slack = u["ubar"] + u["delta"] - u["lhs"]
        stats["orders"] += 1
        stats["slack"][min(slack, 9)] += 1
        if slack == 0 and u["z"] > 0 and u["lhs"] > 0:
            stats["tight_nontrivial"] += 1
            if len(stats["tight_examples"]) < 4:
                stats["tight_examples"].append((label, (a, b, c), u["z"], u["Gb"], u["ubar"], u["delta"]))
        if u["delta"] == 0:
            stats["delta0"] += 1
            if slack == 0:
                stats["delta0_tight"] += 1
        rows.append(f"({a}{b}{c}) 3*{u['z']}-{u['Gb']}<= {u['ubar']}+{u['delta']}")
    for b in range(3):
        for c in range(3):
            if b != c:
                assert S.step1_identity(b, c), (label, b, c)
                assert S.omega_mod_hull_pairs(b, c), (label, b, c)
    stats["spans"] += 1
    if verbose:
        print(f"  {label}: m={m} dim V={S.V.dim} theta={S.theta} beta={S.beta}"
              f" w={[x.dim for x in S.Wc]} what={[x.dim for x in S.Whc]}"
              f" Omega basis solutions={len(S.omegas)}")
        print("     " + "; ".join(rows))
    return S


def main(n):
    rng = random.Random(4242)
    stats = {"spans": 0, "orders": 0, "slack": Counter(), "delta0": 0, "delta0_tight": 0,
             "tight_nontrivial": 0, "tight_examples": []}
    t0 = time.time()
    print("A: Hopcroft-Kerr m = 6 and m = 7 (not used in the report)")
    for name in ("HK6", "HK7"):
        m, terms = load(name)
        check(name, m, terms, stats, verbose=True)
    print("B: direct sums with own colour permutation and GL(A) per summand, then GL(X)")
    pool = ["HK5", "HK6", "HK7", "HK8"]
    shown = 0
    for k in range(n):
        names = [rng.choice(pool) for _ in range(rng.choice([2, 2, 3]))]
        while sum(load(x)[0] for x in names) > 21:
            names.pop()
        parts = [load(x) for x in names]
        m, terms = direct_sum(parts, rng)
        check("+".join(names), m, terms, stats, verbose=shown < 3)
        shown += 1
    m65, t65 = load65()
    for name in ("HK5", "HK6"):
        m, terms = direct_sum([(m65, t65), load(name)], rng)
        check("65er+" + name, m, terms, stats, verbose=True)
    print(f"   after A, B: {stats['spans']} spans")
    print("C: non-minimal spans: a direct sum plus one to three random rank-one products")
    for k in range(n):
        names = [rng.choice(pool) for _ in range(2)]
        m, terms = direct_sum([load(x) for x in names], rng)
        terms = terms + [random_product(m, rng) for _ in range(rng.randint(1, 3))]
        check("+".join(names) + "+rand", m, terms, stats, verbose=k < 2)
    print(f"   after C: {stats['spans']} spans")
    print("D: small m, pairs in random colours plus random rank-one products")
    for k in range(20 * n):
        m = rng.choice([2, 3, 4])
        m, terms = coloured_trivial(m, rng, rng.randint(0, 4))
        check(f"triv m={m}", m, terms, stats, verbose=k < 2)
    print(f"   after D: {stats['spans']} spans")
    print(f"ordered colour triples checked: {stats['orders']}")
    print("slack ubar_a + Delta_a - (3 z_c - dim G_b), counts (9 = 9 or more):",
          dict(sorted(stats["slack"].items())))
    print(f"slack 0 with z_c > 0 and positive left side: {stats['tight_nontrivial']};"
          f" examples (span, (a,b,c), z_c, dim G_b, ubar_a, Delta_a): {stats['tight_examples']}")
    print(f"orders with Delta_a = 0: {stats['delta0']}, of these with slack 0: {stats['delta0_tight']}")
    print(f"Satz U, its chain bound, step 1 (G_a + G_b = A (x) Z_c, E = D + K) and"
          f" 'Omega = tau(l_b (x) rho_c) mod hull pairs, Y in hull pairs' hold everywhere"
          f" ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 30)
