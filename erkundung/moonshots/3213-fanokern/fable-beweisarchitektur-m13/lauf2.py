"""Block 2: flip walks from known algorithms; invariants of the visited product spans.

A flip on two terms with equal output matrix changes the span R of the
products; flips on equal left or right factors keep R.  For every new R the
basis-free numbers are printed once:
  dimV, D_c, dim V0, theta = sum D_c - dimV, pure parts, frame profile.
"""
import random
import sys
from collections import Counter

from kern import (load_json, load_txt, binary_invariants, pure_part, profile,
                  brent_ok, product)
from gf2 import rank, echelon


def left_int(cols):
    return cols[0] | cols[1] << 3


def walk(m, terms, steps, rng, label, limit):
    terms = [(list(c), list(r), o) for c, r, o in terms]
    seen = {}
    stats = Counter()
    for step in range(steps):
        i, j = rng.sample(range(len(terms)), 2)
        (c1, r1, o1), (c2, r2, o2) = terms[i], terms[j]
        kind = None
        if c1 == c2:
            kind = "A"
            terms[i] = (c1, [r1[0] ^ r2[0], r1[1] ^ r2[1]], o1)
            terms[j] = (c2, r2, o1 ^ o2)
        elif r1 == r2:
            kind = "B"
            terms[i] = ([c1[0] ^ c2[0], c1[1] ^ c2[1]], r1, o1)
            terms[j] = (c2, r2, o1 ^ o2)
        elif o1 == o2:
            kind = "C"
            terms[i] = ([c1[0] ^ c2[0], c1[1] ^ c2[1]], r1, o1)
            terms[j] = (c2, [r1[0] ^ r2[0], r1[1] ^ r2[1]], o2)
        if kind is None:
            continue
        stats[kind] += 1
        if kind != "C":
            continue
        # degenerate terms (zero factor) would shorten the algorithm
        if any((t[0][0] | t[0][1]) == 0 or (t[1][0] | t[1][1]) == 0 or t[2] == 0 for t in terms):
            print(label, "term vanished at step", step)
            return seen
        key = tuple(sorted(echelon([product(t[0], t[1], m) for t in terms]).values()))
        if key in seen:
            continue
        res, zs, full, om, ys = binary_invariants(m, terms)
        pp = pure_part(m, full)
        prof = profile(m, terms, seed=step)
        sig = (res["dimV"], tuple(res["D"]), res["dimV0"], res["theta"], tuple(pp),
               prof["v"], prof["g"], prof["d"], prof["e"], prof["h*"], prof["n"], prof["s"])
        seen[key] = sig
        if len(seen) >= limit:
            break
    assert brent_ok(m, terms)
    print(label, "flips", dict(stats), "distinct spans", len(seen))
    return seen


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    starts = [
        ("HK5", load_json("verfahren/3x2x5-r25-hk71.json")),
        ("HK6", load_json("verfahren/3x2x6-r30-hk71.json")),
        ("HK7", load_json("verfahren/3x2x7-r35-hk71.json")),
        ("65er", load_txt("erkundung/moonshots/3213-fanokern/69-gegen-65-pruefer/in65.txt")),
        ("79er", load_json("erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json")),
    ]
    for label, (m, terms) in starts:
        seen = walk(m, terms, 400000, rng, label, 60)
        tally = Counter(seen.values())
        print(" dimV  D            dimV0 theta pure          (v,g,d,e,h*,n,s)   count")
        for sig, cnt in sorted(tally.items()):
            print(" ", sig[0], sig[1], sig[2], sig[3], sig[4], sig[5:], cnt)


main()
