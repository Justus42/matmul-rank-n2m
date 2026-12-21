"""Block B: (H2) pair sums, (H3) colour hull, (H4) pair basis, (H5),
and the choice of pure vectors in (H4)."""
import random
import sys
import time
from collections import Counter

import eigen as E
import paare as Pq


def pair_basis(m, Ve, spaces, extra_first=()):
    W = Pq.pure_spaces(m, Ve)
    pb = Pq.pure_basis(m, W)
    e, terms = E.Ech(), []
    for t in list(extra_first) + [t for (P, y, c) in pb for t in Pq.pair_terms(P, y, c)]:
        if e.add(E.product(t, m)):
            terms.append(t)
    npair = len(terms)
    for key, sols in spaces.items():
        if not E.is_omega((key[0], key[1], 0, 0)):
            continue
        for b0, b1 in sols:
            t = (key[0], key[1], b0, b1)
            if e.add(E.product(t, m)):
                terms.append(t)
    for key, sols in spaces.items():          # Y completion (should be empty)
        for b0, b1 in sols:
            t = (key[0], key[1], b0, b1)
            if e.add(E.product(t, m)):
                terms.append(t)
    return terms, npair, pb, W


def check_H2(m, Ve):
    W = Pq.pure_spaces(m, Ve)
    ok = cnt = 0
    for (P, c), ys in W.items():
        for y in ys:
            a, b = Pq.pair_terms(P, y, c)
            cnt += 1
            ok += (E.path(a, m) == E.path(b, m) == E.tens(P, y, m) << (c * 3 * m)
                   and E.product(a, m) ^ E.product(b, m) == E.tau(E.tens(P, y, m), m))
    return ok, cnt


def extra_pure(m, Ve, pb, W):
    """A pure vector whose C-vector P (x) w is not in the span of the C-vectors
    of the pure basis (w in V-coordinates); returns its two pair terms."""
    heads = sorted(Ve.rows)
    be = E.Ech()
    for i, h in enumerate(heads):
        be.add(Ve.rows[h][0], 1 << i)
    dimV = len(heads)

    def cvec(P, y, c):
        _, tag = be.reduce(E.tens(P, y, m) << (c * 3 * m))
        return sum(tag << (i * dimV) for i in range(3) if P >> i & 1)

    C0 = E.Ech()
    for P, y, c in pb:
        C0.add(cvec(P, y, c))
    for (P, c), ys in W.items():
        n = len(ys)
        if n > 10:
            continue
        for mask in range(1, 1 << n):
            y = 0
            for i in range(n):
                if mask >> i & 1:
                    y ^= ys[i]
            if not C0.contains(cvec(P, y, c)):
                return (P, y, c)
    return None


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    t0 = time.time()
    print("(a) known algorithms: H2, pair basis (H4), choice of pure vectors")
    for label, loader, name in (("HK m=5", E.load_json, "verfahren/3x2x5-r25-hk71.json"),
                                ("HK m=6", E.load_json, "verfahren/3x2x6-r30-hk71.json"),
                                ("65er", E.load_txt, "erkundung/moonshots/3213-fanokern/69-gegen-65-pruefer/in65.txt"),
                                ("69er", E.load_json, "erkundung/moonshots/3213-fanokern/frobenius-pruefer/bin69.json"),
                                ("79er", E.load_json, "erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json")):
        m, terms, _ = loader(name)
        Ve = E.Vech_of(terms, m)
        spaces = E.rank_one_spaces(m, Ve)
        D, V0 = Pq.colour_dims(m, Ve)
        theta = sum(D) - len(Ve)
        ok, cnt = check_H2(m, Ve)
        tt, npair, pb, W = pair_basis(m, Ve, spaces)
        assert len(tt) == len(terms)
        om = sum(E.is_omega(t) for t in tt)
        p = E.profile(m, tt, seed=5)
        print(f"  {label}: dim V={len(Ve)} D={D} V0={V0} theta={theta}; H2 {ok}/{cnt};"
              f" pair products {npair} (dimV+dimV0={len(Ve)+V0}), Omega {om} (3m-dimV0={3*m-V0}),"
              f" pair basis (g,d)=({p['g']},{p['d']})")
        ex = extra_pure(m, Ve, pb, W) if theta == 0 else None
        if ex:
            P, y, c = ex
            tt2, npair2, _, _ = pair_basis(m, Ve, spaces, extra_first=Pq.pair_terms(P, y, c))
            p2 = E.profile(m, tt2, seed=6)
            om2 = sum(E.is_omega(t) for t in tt2)
            print(f"      pairs on a pure vector outside the chosen basis first: pair products {npair2},"
                  f" Omega {om2}, (g,d)=({p2['g']},{p2['d']})")
        else:
            print("      no pure vector with new C-vector found (or theta > 0)")
    print("(b) padded spans: H3 (hull), H4/H5")
    spans = Pq.padded_spans(rng, ["verfahren/3x2x5-r25-hk71.json", "verfahren/3x2x6-r30-hk71.json"], 60)
    tally = Counter()
    for name, m, Ve, spaces in spans:
        D, V0 = Pq.colour_dims(m, Ve)
        dimV = len(Ve)
        r = dimV + 3 * m
        theta = sum(D) - dimV
        # hull
        basis = [v for v, _ in Ve.rows.values()]
        H = E.Ech()
        w = 3 * m
        for b in basis:
            for c in range(3):
                H.add(E.channel(b, c, m) << (c * w))
        hs = E.rank_one_spaces(m, H)
        hull_ok = E.span_rank(m, hs) == len(H) + 3 * m == r + theta
        tt, npair, pb, W = pair_basis(m, Ve, spaces)
        p = E.profile(m, tt, seed=11)
        ds = [p["d"]]
        bad_bridge = 0
        for k in range(4):
            t2 = E.random_basis(m, spaces, rng, dimR=r)
            q = E.profile(m, t2, seed=20 + k)
            ds.append(q["d"])
            om = sum(E.is_omega(t) for t in t2)
            if q["g"] == 0 and q["d"] == 0 and om != 6 * m - r:
                bad_bridge += 1
        g = p["g"]
        key = (m, r, g, theta, p["d"], min(ds), hull_ok, bad_bridge)
        tally[key] += 1
    print("  m r g theta d(pair basis) d_min hull_ok bridge_violations : count")
    for key, cnt in sorted(tally.items()):
        print("  ", *key, ":", cnt)
    print(f"  ({time.time()-t0:.0f}s)")


if __name__ == "__main__":
    main()
