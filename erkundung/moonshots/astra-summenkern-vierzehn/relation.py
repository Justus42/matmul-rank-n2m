"""One inactive relation at kappa=m-3. Test every two-slot projection."""
from collections import Counter, defaultdict
from itertools import combinations, product

from active import A, insert, label, representatives, sums
from check import slot
from local import lower, missing, possible


def pairs_for_mask(K, R, S, pool):
    hits = defaultdict(set)
    for a, b, d, e in product(range(2), repeat=4):
        h = [sums(r*i, s*j) for r, s, i, j in zip(R, S, (a,b,a^b), (d,e,d^e))]
        cross = sums(R[1]*(a^b), S[1]*(d^e))
        for pair in combinations(product(range(3), A), 2):
            pure = [{0} for _ in K]
            span = {}
            for c, p in pair:
                pure[c] |= {p ^ x for x in pure[c]}
                insert(span, p)
            if any(h[c][l] not in pure[c] for c in range(3)
                   for l in (1, 2, 3) if not label(K[c], l)):
                continue
            ok = []
            for P, l in pool:
                found = False
                for x, y in product(range(2), repeat=2):
                    if all((P[c]*v ^ h[c][l]) in pure[c] for c, v in enumerate((x,y,x^y))):
                        insert(span, P[1]*(x^y) ^ cross[l])
                        found = True
                if found:
                    ok.append((P, l))
            # Deliberately allow the span of the whole pool before choosing six.
            if len(span) == 3:
                for keys in combinations(ok, 6):
                    pos, labs = zip((R, 1), (S, 2), *keys)
                    if max(Counter(pos).values()) <= 2:
                        hits[pos, labs].add(pair)
    return hits


def run(u):
    counts = Counter()
    single = 0
    for K, R, S, pool in representatives(u):
        single = max([single] + [n for c, p in product(range(3), A)
                                 for n in slot(K, R, S, pool, c, p)])
        for (pos, labs), pairs in pairs_for_mask(K, R, S, pool).items():
            colors = list(zip(K, zip(*pos)))
            bad = [c for c, (k, pts) in enumerate(colors) if missing(k, pts, labs)]
            vertices = sorted(set().union(*pairs))
            for s in (2, 3, 4):
                for T in combinations(vertices, s):
                    if not all(pair in pairs for pair in combinations(T, 2)):
                        continue
                    counts[s, 0] += 1
                    if len(bad) > 1 or (bad and any(i != bad[0] for i, p in T)):
                        continue
                    for m in (12, 13, 14):
                        if m-6+s < 10:
                            continue
                        upper = [m-6+sum(i == c for i, p in T) for c in range(3)]
                        lo = [lower(m, k, pts, labs, int(c in bad))
                              for c, (k, pts) in enumerate(colors)]
                        if sum(lo) > 2*m-3 or any(a > b for a, b in zip(lo, upper)):
                            continue
                        counts[s, m] += 1
                        assert len(bad) == 1
                        k, pts = colors[bad[0]]
                        assert not possible(k, pts, labs, tuple(p for i, p in T))
    assert single < 6
    print("relation", u, "single", single, sorted(counts.items()))
    # Mutant: discard the common pivot constraint. Spurious candidates remain.
    assert counts[2, 14] > 0
    print("mutant without pivot test", counts[2, 14] + counts[3, 14])


if __name__ == '__main__':
    run(0)
    run(1)
