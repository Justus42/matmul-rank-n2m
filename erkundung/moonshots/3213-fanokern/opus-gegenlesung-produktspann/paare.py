"""Pure spaces W_{P,c}, pair products, padded spans (own implementation)."""
import random

import eigen as E


def pure_spaces(m, Ve):
    """W[(P, c)] = basis of {y : (P (x) y)_c in V}."""
    w = 3 * m
    out = {}
    for c in range(3):
        for P in range(1, 8):
            e = E.Ech()
            sols = []
            for k in range(m):
                z = E.tens(P, 1 << k, m) << (c * w)
                r = Ve.full_reduce(z)
                r, tag = e.reduce(r, 1 << k)
                if r:
                    e.rows[r.bit_length()] = (r, tag)
                else:
                    sols.append(tag)
            out[(P, c)] = sols
    return out


def pure_basis(m, W):
    """Greedy basis of B_c from pure tensors: list of (P, y, c)."""
    basis = []
    for c in range(3):
        e = E.Ech()
        for P in range(1, 8):
            for y in W[(P, c)]:
                if e.add(E.tens(P, y, m)):
                    basis.append((P, y, c))
    return basis


def pair_terms(P, y, c):
    """The two Y terms with path (P (x) y)_c, one of each class c' != c."""
    out = []
    for cp in range(3):
        if cp == c:
            continue
        l1, l2 = [(0, P), (P, 0), (P, P)][cp]
        for b0 in (0, y):
            for b1 in (0, y):
                t = (l1, l2, b0, b1)
                L, Rr = E.colours(t)
                if L[cp] == 0 and Rr[c] == y and all(Rr[x] == 0 for x in range(3) if x not in (c, cp)):
                    out.append(t)
                    break
            else:
                continue
            break
    assert len(out) == 2
    return out


def padded_spans(rng, names, trials, extra=(1, 2)):
    """HK spans plus one or two random rank one paths; keep product spans."""
    res = []
    for name in names:
        m, terms, _ = E.load_json(name)
        base = [E.path(t, m) for t in terms]
        for _ in range(trials):
            k = rng.choice(extra)
            ext = list(base)
            for _ in range(k):
                l1, l2 = rng.choice(E.LEFTS)
                ext.append(E.path((l1, l2, rng.getrandbits(m), rng.getrandbits(m)), m))
            Ve = E.Ech()
            for z in ext:
                Ve.add(z)
            spaces = E.rank_one_spaces(m, Ve)
            if E.span_rank(m, spaces) != len(Ve) + 3 * m:
                continue
            res.append((name, m, Ve, spaces))
    return res


def colour_dims(m, Ve):
    basis = [v for v, _ in Ve.rows.values()]
    D = [E.rank2([E.channel(b, c, m) for b in basis]) for c in range(3)]
    V0 = E.rank2([E.channel(b, c, m) for b in basis for c in range(3)])
    return D, V0
