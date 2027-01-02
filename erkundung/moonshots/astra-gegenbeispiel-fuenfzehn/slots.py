"""Exact two-slot rank on the selected keys only."""
from itertools import combinations, product
from active import A, label, insert, sums


def pair_ok(K, pos, labs, pair):
    R, S = pos[:2]
    pure = [{0} for _ in K]
    for c, p in pair:
        pure[c] |= {x ^ p for x in pure[c]}
    for a, b, d, e in product(range(2), repeat=4):
        h = [sums(r*i, s*j) for r, s, i, j in zip(R, S, (a,b,a^b), (d,e,d^e))]
        if any(h[c][l] not in pure[c] for c in range(3)
               for l in (1, 2, 3) if not label(K[c], l)):
            continue
        cross = sums(R[1]*(a^b), S[1]*(d^e))
        span = {}
        for _, p in pair:
            insert(span, p)
        for P, l in zip(pos[2:], labs[2:]):
            found = False
            for x, y in product(range(2), repeat=2):
                if all((P[c]*v ^ h[c][l]) in pure[c] for c, v in enumerate((x,y,x^y))):
                    insert(span, P[1]*(x^y) ^ cross[l])
                    found = True
            if not found:
                break
        else:
            if len(span) == 3:
                return True
    return False


def cliques(K, pos, labs):
    pairs = {t for t in combinations(product(range(3), A), 2) if pair_ok(K, pos, labs, t)}
    for size in (2, 3, 4):
        for slots in combinations(sorted(set().union(*pairs)), size):
            if all(p in pairs for p in combinations(slots, 2)):
                yield slots
