"""Type-level scalar filter of H6 at breadth one (non-binary part).

For each label type of H6 (generator gen.types) and each placement of the
Y references, test which slot words of weight one and two survive the
breadth-one Brent test with maximal product span:

  * a product with label class d in F_2^2 has breadth-one value
    nu(d) + (element of the span of the visible slots), where
    nu(d) = d_1 nu(1) + d_2 nu(2) is given by the two references;
  * a Y reference with null colour c0 at left point P has value
    Pi(p, q, x, y) with the colour-c0 component zero;
  * a non-Y reference ranges over all Pi(p, q, x, y), p != q nonzero;
  * if d lies in K_c, the colour-c component of nu(d) lies in the span
    of the slot points of colour c;
  * the span of all rank-one preimages of the allowed values must
    contain the three tau targets [0, t, t, 0], t = 1, 2, 4.

Output: per (u, type, placement) the number of allowed single slots, the
number of allowed slot pairs and the clique number of the pair graph.
Option --drop-tau4 omits the target t = 4 (deliberately falsified test).
"""
import sys, itertools
sys.path.insert(0, __import__('os').path.dirname(__file__))
import gen

DROP = '--drop-tau4' in sys.argv


def prod(p, q, x, y):
    v = 0
    for i in range(3):
        cols = ((p >> i) & 1 & x, (p >> i) & 1 & y, (q >> i) & 1 & x, (q >> i) & 1 & y)
        for j, c in enumerate(cols):
            if c:
                v |= 1 << (4 * i + j)
    return v


def Pi(p, q, x, y):
    return (p * x, q * y, (p ^ q) * (x ^ y))


def enc(t):
    return t[0] | t[1] << 3 | t[2] << 6


PRE = {}
for p in range(8):
    for q in range(8):
        if p == 0 and q == 0:
            continue
        for x, y in ((1, 0), (0, 1), (1, 1)):
            PRE.setdefault(enc(Pi(p, q, x, y)), []).append(prod(p, q, x, y))


def tau(t):
    return prod(t, 0, 0, 1) ^ prod(0, t, 1, 0)


def red(v, B):
    for b in B:
        v = min(v, v ^ b)
    return v


def span(vs):
    B = []
    for v in vs:
        v = red(v, B)
        if v:
            B.append(v)
            B.sort(reverse=True)
    return B


def spn(vals):
    S = {0}
    for v in vals:
        S |= {s ^ v for s in S}
    return S


TARGETS = [tau(t) for t in ((1, 2) if DROP else (1, 2, 4))]


def yval(c0, P, x, y):
    left = {0: (0, P), 1: (P, 0), 2: (P, P)}[c0]
    return enc(Pi(left[0], left[1], x, y))


ALLREF = sorted({enc(Pi(p, q, x, y)) for p in range(1, 8) for q in range(1, 8)
                 if p != q for x in (0, 1) for y in (0, 1)})


def test(K, refopts, slots):
    svec = [ps << (3 * c) for c, ps in slots]
    Bc = [spn([ps for c, ps in slots if c == cc]) for cc in range(3)]
    sl = spn(svec)
    for n1 in refopts[0]:
        for n2 in refopts[1]:
            nu = {1: n1, 2: n2, 3: n1 ^ n2}
            if any(d in K[cc] and ((nu[d] >> (3 * cc)) & 7) not in Bc[cc]
                   for d in (1, 2, 3) for cc in range(3)):
                continue
            T = set(sl)
            for d in (1, 2, 3):
                T |= {nu[d] ^ s for s in sl}
            B = span([v for t in T for v in PRE.get(t, [])])
            if all(red(t, B) == 0 for t in TARGETS):
                return True
    return False


def clique(nodes, adj):
    best = 0

    def rec(R, P):
        nonlocal best
        if not P:
            best = max(best, len(R))
            return
        if len(R) + len(P) <= best:
            return
        for v in list(P):
            rec(R + [v], [w for w in P if w in adj[v] and w > v])
    rec([], sorted(nodes))
    return best


def main():
    pos = [(c, p) for c in range(3) for p in range(1, 8)]
    for u in (0, 1, 2):
        seen = set()
        for K, ds, theta, ys in gen.types(u):
            key = tuple(tuple(sorted(k)) for k in K)
            if key in seen:
                continue
            seen.add(key)
            nulls = {a: [c for c in range(3) if a in K[c]][0] for a in ys}
            places = [(1, 1), (1, 2)] if u == 0 else [(1,)] if u == 1 else [()]
            for pl in places:
                refopts = []
                for a in (1, 2):
                    if a in ys:
                        P = pl[ys.index(a)]
                        refopts.append(sorted({yval(nulls[a], P, x, y) for x in (0, 1) for y in (0, 1)}))
                    else:
                        refopts.append(ALLREF)
                sing = [s for s in pos if test(K, refopts, [s])]
                adj = {s: set() for s in pos}
                ne = 0
                for a, b in itertools.combinations(pos, 2):
                    if test(K, refopts, [a, b]):
                        adj[a].add(b)
                        adj[b].add(a)
                        ne += 1
                spts = sorted({p for c, p in sing})
                print(u, theta, ''.join(map(str, ds)), '/'.join(''.join(map(str, sorted(k))) for k in K),
                      'Y' + ''.join(map(str, pl)), 'singles', len(sing), 'points', ''.join(map(str, spts)) or '-',
                      'pairs', ne, 'omega', clique(pos, adj), flush=True)


main()
