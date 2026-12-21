"""Block A: Satz I.  For several rank one bases of the same product span:
(i) dim S equals the rank of the evaluation of V (colour weights lambda);
(ii) n from the two normalised equations, from the three minors and from
     the image of the evaluation of V alone agree; the same for s;
(iii) (v, g, h*, n, s, d+e) agree over all bases; d is tallied.
Also: with the identity as outer basis some l_{v,0}(t) vanish; then the
normalised two-equation form is compared with the minor form.
"""
import random
import sys
import time
from collections import Counter

import eigen as E


def study(label, m, terms, draws, rng):
    t0 = time.time()
    Ve = E.Vech_of(terms, m)
    spaces = E.rank_one_spaces(m, Ve)
    dimR = E.span_rank(m, spaces)
    assert dimR == len(Ve) + 3 * m == len(terms)
    tally = Counter()
    inv = set()
    checks = Counter()
    for k in range(draws):
        tt = terms if k == 0 else E.random_basis(m, spaces, rng, dimR=dimR)
        assert E.Vech_of(tt, m).rows.keys() == Ve.rows.keys() or len(E.Vech_of(tt, m)) == len(Ve)
        p = E.profile(m, tt, seed=1000 + k)
        for f in p["raw"]:
            checks["dimS=rank ev(V)"] += f["dimS"] == f["dimS_V"]
            checks["n two-eq = n minors"] += f["n"] == f["n_minors"]
            checks["n = n from ev(V) only"] += f["n"] == f["n_V"]
            checks["s = s from ev(V) only"] += f["s"] == f["s_V"]
            checks["l_v0(t) != 0 all t"] += f["l0"]
            checks["points"] += 1
        om = sum(E.is_omega(t) for t in tt)
        inv.add((p["v"], p["g"], p["hs"], p["n"], p["s"], p["dpe"]))
        tally[(om, p["v"], p["g"], p["d"], p["e"], p["hs"], p["n"], p["s"])] += 1
    print(f"{label}: m={m} r={len(terms)} dim V={len(Ve)} bases={draws}  ({time.time()-t0:.0f}s)")
    print("   point checks:", dict(checks))
    print("   invariant classes (v,g,h*,n,s,d+e):", sorted(inv))
    assert len(inv) == 1
    for key, cnt in sorted(tally.items()):
        print(f"   |Omega|={key[0]} (v,g,d,e,h*,n,s)={key[1:]} x{cnt}")
    # identity outer basis
    rng2 = random.Random(7)
    diff = zero = 0
    for k in range(6):
        u = E.random_point(rng2)
        f = E.frame_at(m, terms, u, None)
        if not f["l0"]:
            zero += 1
            diff += f["n"] != f["n_minors"]
    print(f"   identity outer basis: points with some l_v0(t)=0: {zero}/6, of these n(two-eq) != n(minors): {diff}")


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    m, t, _ = E.load_json("verfahren/3x2x5-r25-hk71.json")
    study("HK m=5", m, t, 20, rng)
    m, t, _ = E.load_txt("erkundung/moonshots/3213-fanokern/69-gegen-65-pruefer/in65.txt")
    study("65er m=13", m, t, 12, rng)
    m, t, _ = E.load_json("erkundung/moonshots/3213-fanokern/frobenius-pruefer/bin69.json")
    study("69er m=13", m, t, 6, rng)
    m, t, _ = E.load_json("erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json")
    study("79er m=16", m, t, 4, rng)


if __name__ == "__main__":
    main()
