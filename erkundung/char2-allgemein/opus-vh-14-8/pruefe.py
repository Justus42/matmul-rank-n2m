"""Driver: recomputes every table of the report opus-vh-14-8.md.

Output on stdout is deterministic and is compared with ref/ausgabe.txt by
run.sh.  Timings go to stderr only.

Sections (report section in brackets):
  K   positive controls on two known binary decompositions        [6.1]
  S   symmetric alternative (Sym_3 model), 385 primitive normals  [3.2]
  P   (f, g) projection lemma, 30 coprime pairs                   [3.3]
  D   Dot's slice (g = 1, z = 2) and Dot's 15 price-one forms     [3.4]
  F1  degree-one rank-one type, all relation planes               [3.4]
  FB  free constant blocks on the survivors                       [3.4]
  F2  degree-two rank-one type, all relation planes               [3.5]
  Z   two moving generators (t = 2), all relation planes          [3.5]
  GM  counter-model of hang point H1 (three price-one orbits)     [5.1]
  OM  Omega count by left-pair blocks on the counter-model        [5.1]
  I1  injective case: single-relation closures                    [4.3]
  I2  injective case: pair closures (lin, quad, mixed, full)      [4.3]
  IS  injective case: exhaustive search quad, mixed               [4.4]
  IR  injective case: random samples lin, full (fixed seeds)      [4.5]
  PF  each of the 12 kept (f, g) pairs over all relation planes   [3.3]
Usage: python3 pruefe.py [SECTION ...]   (default: all)
"""

import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from collections import Counter

import grad1
import injektiv
import kontrolle
import paare
import symmetrisch
import gegenmodell
from gf2 import subspaces, nullspace, rank, echelon, reduce_vec, basis
from modell import Model, ann, det3, apply, tau, outer, LEFT_PAIRS, dependent


def out(*a):
    print(*a, flush=True)


def sec_K():
    for path in ["erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json",
                 "erkundung/moonshots/claude/opus-vh-ersparnis-eins/zeuge-verdreht.json"]:
        info = kontrolle.control(path)
        out(os.path.basename(path), sorted(info.items()))


def sec_S():
    symmetrisch.main()


def sec_P():
    paare.main(full=False)


DOT15 = [(16, 3), (24, 3), (8, 5), (24, 5), (8, 7), (16, 7), (21, 8), (23, 8),
         (16, 11), (24, 11), (24, 13), (16, 15), (16, 8, 3), (16, 8, 5), (16, 8, 7)]


def sec_D():
    H = Counter()
    n = 0
    for Ssub in subspaces(5, 5):
        vecs = []
        for v in Ssub:
            x = 0
            for i in range(5):
                if v >> i & 1:
                    x |= 1 << (i + 1)
            vecs.append(x)
        if not any(x >> 3 & 1 for x in grad1.span_set(vecs)):
            continue
        n += 1
        res = grad1.evaluate(1, 2, vecs)
        H[(len(vecs), res[0], res[1] if res[0] == 'price' else None)] += 1
    out("Dot slice forms", n)
    for k in sorted(H, key=str):
        out(" ", k, H[k])
    G = grad1.group_elements()

    def key(g, z, U):
        return min((ct[g], zt[z], tuple(sorted(ct[u] for u in U))) for ct, zt in G)

    keys = {}
    prices = Counter()
    for B in DOT15:
        cols = [((v >> 3) << 1) | ((v & 7) << 3) for v in B]
        U = grad1.span_set(cols + [1])
        res = grad1.evaluate(1, 2, cols)
        prices[res] += 1
        keys.setdefault(key(1, 2, U), []).append(B)
    out("Dot 15 forms: verdicts", sorted(prices.items(), key=str),
        "orbits", len(keys), "sizes", sorted(len(v) for v in keys.values()))


SURV1 = []


def sec_F1():
    reps = grad1.orbits(4)
    out("orbit representatives (g, z, U)", len(reps))
    H = Counter()
    zs = Counter()
    SURV1.clear()
    for g, z, U in reps:
        Sb = grad1.complement_basis(U, g)
        res = grad1.evaluate(g, z, Sb)
        if res is None:
            H['dependent'] += 1
            continue
        H[(len(Sb), res[0], res[1] if res[0] == 'price' else None)] += 1
        if res[0] == 'price':
            SURV1.append((g, z, sorted(U), res[1]))
    for k in sorted(H, key=str):
        out(" ", k, H[k])
    # are all survivors' (g, z) in the orbit of Dot's normalisation (1, 2)?
    G = grad1.group_elements()
    pair_orbit = {(ct[1], zt[2]) for ct, zt in G}
    out("survivors", len(SURV1), "with (g, z) in the orbit of (1, 2):",
        sum(1 for g, z, U, p in SURV1 if (g, z) in pair_orbit))


def sec_FB():
    if not SURV1:
        sec_F1_quiet()
    stable = 0
    for g, z, U, p in SURV1:
        Sb = grad1.complement_basis(set(U), g)
        ok = True
        for nf in range(0, 4 - len(Sb) + 1):
            M, rel, d = grad1.build(g, z, list(Sb) + [0] * nf)
            W = ann(rel, d)
            Wf, seq = M.input_fixpoint(W)
            if len(Wf) < len(W) or M.price(W) != p:
                ok = False
        stable += ok
    out("survivors with unchanged input verdict and price under 0..4-r free "
        "constant blocks:", stable, "of", len(SURV1))


def sec_F1_quiet():
    reps = grad1.orbits(4)
    for g, z, U in reps:
        Sb = grad1.complement_basis(U, g)
        res = grad1.evaluate(g, z, Sb)
        if res is not None and res[0] == 'price':
            SURV1.append((g, z, sorted(U), res[1]))


def sec_F2():
    reps = grad1.orbits(4)
    H = Counter()
    for g, z, U in reps:
        Sb = grad1.complement_basis(U, g)
        res = grad1.evaluate_family('grad2', [g], z, Sb)
        if res is None:
            H['dependent'] += 1
            continue
        H[(len(Sb), res[0], res[1] if res[0] == 'price' else None)] += 1
    for k in sorted(H, key=str):
        out(" ", k, H[k])


def sec_Z():
    reps = grad1.orbits_two(3)
    out("orbit representatives (g1, g2, z, U)", len(reps))
    H = Counter()
    for g1, g2, z, U in reps:
        Sb = grad1.complement_basis2(U, [g1, g2])
        res = grad1.evaluate_family('zwei', [g1, g2], z, Sb)
        if res is None:
            H['dependent'] += 1
            continue
        H[(len(Sb), res[0], res[1] if res[0] == 'price' else None)] += 1
    for k in sorted(H, key=str):
        out(" ", k, H[k])


def sec_GM():
    gegenmodell.main()


def sec_OM():
    for g, z, Sb in gegenmodell.PRICE_ONE:
        M, rel, d = grad1.build(g, z, list(Sb) + [0] * (4 - len(Sb)))
        W = nullspace(rel, d)
        PY = echelon(M.products(W, only_dependent=True))
        dims = []
        allv = []
        for p, q in LEFT_PAIRS:
            if dependent(p, q):
                continue
            left = p | (q << 3)
            vs = [reduce_vec(outer(left, u | (v << d), d), PY) for u, v in M.rights(p, q, W)]
            b = basis(vs)
            dims.append(len(b))
            allv += b
        taus = [reduce_vec(tau(1 << a, w, d), PY) for a in range(3) for w in W]
        out("model", Sb, "sum of block dims", sum(dims), "dim of their sum", rank(allv),
            "rank [tau] mod P_Y", rank(taus), "nonzero blocks", sum(1 for x in dims if x))


def sec_I1():
    for typ in ['lin', 'quad', 'mixed', 'full']:
        reps = injektiv.single_relations(typ)
        H = Counter()
        ok = []
        for hs, E in reps:
            res = injektiv.closure(typ, hs, E)
            if res is None:
                continue
            c, ind, seq = res
            H[(c, ind)] += 1
            if c <= 4 and ind:
                ok.append((hs, E, c))
        out(typ, "single relations", len(reps), sorted(H.items()))
        out("  allowed", ok)


def sec_I2(types=('lin', 'quad', 'mixed', 'full')):
    for typ in types:
        nu = injektiv.TYPES[typ][0]
        reps = injektiv.pair_orbits(typ, 6 - nu)
        H = Counter()
        allowed = 0
        for gs, Sb in reps:
            res = injektiv.pair_closure(typ, gs, Sb)
            if res is None:
                H['dependent'] += 1
                continue
            c, ind, seq = res
            H[(c, ind)] += 1
            if c <= 4 and ind:
                allowed += 1
        out(typ, "pair orbits", len(reps), "allowed", allowed,
            sorted(H.items(), key=str))


def sec_IS():
    for typ in ['quad', 'mixed']:
        for filt in (True, False):
            st, sv = injektiv.search_t1(typ, rank2_filter=filt)
            out(typ, "rank-two filter" if filt else "no filter",
                sorted(((str(k), v) for k, v in st.items() if k != 'dimV1/VU')),
                "survivors", len(sv))


def sample(typ, seed, N):
    rnd = random.Random(seed)
    nu = injektiv.TYPES[typ][0]
    M = injektiv.build(typ, 6 - nu)
    d = M.d
    H = Counter()
    while sum(H.values()) < N:
        rel = [rnd.getrandbits(d) for _ in range(4)]
        Uparts = [r & ((1 << (3 * nu)) - 1) for r in rel]
        if rank(Uparts) < 4:
            continue
        R_U = [tuple((r >> (3 * i)) & 7 for i in range(nu)) for r in Uparts]
        if not injektiv.kH_ok(typ, R_U):
            H['kH'] += 1
            continue
        W = nullspace(rel, d)
        k = len(W)
        rows = []
        for Mh in M.hull:
            for b in range(3):
                row = 0
                for a in range(3):
                    for i in range(k):
                        if det3(1 << a, 1 << b, apply(Mh, W[i])):
                            row |= 1 << (a * k + i)
                rows.append(row)
        rk = rank(rows)
        if rk < len(rows):
            H['cross map not injective'] += 1
            continue
        Wf, seq = M.input_fixpoint(W)
        if len(Wf) < len(W):
            H['input'] += 1
            continue
        H[('price', M.price(W))] += 1
    return H


def sec_IR():
    for typ, N in (('lin', 150), ('full', 100)):
        for seed in (1, 2):
            H = sample(typ, seed, N)
            out(typ, "seed", seed, sorted(((str(k), v) for k, v in H.items())))


def sec_PF():
    paare.main(full=True)


SECTIONS = [('K', sec_K), ('S', sec_S), ('P', sec_P), ('D', sec_D), ('F1', sec_F1),
            ('FB', sec_FB), ('F2', sec_F2), ('Z', sec_Z), ('GM', sec_GM),
            ('OM', sec_OM), ('I1', sec_I1), ('I2', sec_I2), ('IS', sec_IS),
            ('IR', sec_IR), ('PF', sec_PF)]


def main(argv):
    want = set(argv) if argv else None
    for name, fn in SECTIONS:
        if want is not None and name not in want:
            continue
        t = time.time()
        out("== section", name)
        fn()
        sys.stderr.write("section %s: %.1f s\n" % (name, time.time() - t))


if __name__ == "__main__":
    main(sys.argv[1:])
