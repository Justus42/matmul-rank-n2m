"""Block 5: is the frame profile an invariant of the product span?

For one product span R several bases of rank one tensors are drawn (random
order of the 63 left matrices and of the right solutions); the frame profile
(v,g,d,e,h*,n,s) and |Omega| are printed for each basis.
"""
import random
import sys
from collections import Counter

from kern import load_json, load_txt, path, product, profile, brent_ok
from gf2 import rank, echelon
from spann import span_data


def random_basis(m, spaces, rng, y_first=None):
    keys = list(spaces)
    rng.shuffle(keys)
    if y_first is not None:
        keys.sort(key=lambda c: (bool(c[0] and c[1] and c[0] != c[1])) != (not y_first))
    ech, terms = {}, []
    for cols in keys:
        sols = list(spaces[cols])
        # random basis of the solution space
        mix = []
        for _ in range(len(sols) + 2):
            rows = [0, 0]
            for s in sols:
                if rng.getrandbits(1):
                    rows = [rows[0] ^ s[0], rows[1] ^ s[1]]
            mix.append(rows)
        for rows in mix + sols:
            v = product(list(cols), rows, m)
            while v:
                h = v.bit_length()
                if h not in ech:
                    ech[h] = v
                    terms.append((list(cols), rows))
                    break
                v ^= ech[h]
    return terms


def study(label, m, terms, rng, draws):
    w = 3 * m
    full = [path(t[0], t[1], m) for t in terms]
    full = [z[0] | z[1] << w | z[2] << (2 * w) for z in full]
    vb = list(echelon(full).values())
    rk, ny, nom, spaces = span_data(m, vb)
    print(f"{label}: m={m} dim R={rk} rank one generators: Y {ny}, Omega {nom}")
    tally = Counter()
    for k in range(draws):
        mode = (None, True, False)[k % 3]
        tt = random_basis(m, spaces, rng, mode)
        assert len(tt) == rk
        prof = profile(m, tt, seed=k)
        om = sum(1 for c, r in tt if c[0] and c[1] and c[0] != c[1])
        tally[(om, prof["v"], prof["g"], prof["d"], prof["e"], prof["h*"], prof["n"], prof["s"])] += 1
    for key, cnt in sorted(tally.items()):
        print("   |Omega| =", key[0], " (v,g,d,e,h*,n,s) =", key[1:], " x", cnt)


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    m, terms = load_json("verfahren/3x2x5-r25-hk71.json")
    study("HK m=5", m, terms, rng, 30)
    m, terms = load_json("erkundung/moonshots/3213-fanokern/frobenius-pruefer/bin69.json")
    study("69er m=13", m, terms, rng, 12)
    m, terms = load_txt("erkundung/moonshots/3213-fanokern/69-gegen-65-pruefer/in65.txt")
    study("65er m=13", m, terms, rng, 12)
    m, terms = load_json("erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json")
    study("79er m=16", m, terms, rng, 9)


if __name__ == "__main__":
    main()
