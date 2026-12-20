"""Frame capacity test of codex-astra-a11-a12-f2.md section 5/6, reimplemented, for all
budgets S = 14..S_MAX (Python 3.10+, stdlib).

Data per Fano point P: three subspaces B_{P,c} of F2^2 (c = colour), joint span F2^2,
cost(P) = sum of dims.  S = sum of costs.  For every line and each of its 6 frames the
frame space is the intersection of the three assigned B.  A nonzero functional phi
(3 of them) is forced to omit a line if all frame spaces of that line lie in ker phi.
Necessary: no phi is forced to omit two lines.  Capacity M = sum of frame dimensions.
Needed for an A_m datum (b = 2): M >= N >= S - 3.

Symmetry: cost functions are reduced under GL3(F2); at the first point we keep only the
lexicographically smallest representative under colour permutations x GL2(F2), as Astra.
Option --full skips the colour/GL2 reduction (slower, used as cross-check).
"""
import sys
from collections import Counter
from itertools import permutations, product

PTS = tuple(range(1, 8))
LINES = sorted({tuple(sorted((x, y, x ^ y))) for x in PTS for y in PTS if x != y})
assert len(LINES) == 7
# subspaces of F2^2 as masks over nonzero vectors {1,2,3} -> bits 1,2,4 ; 7 = whole space
SUBS = (0, 1, 2, 4, 7)
DIM = {0: 0, 1: 1, 2: 1, 4: 1, 7: 2}
PERMS = list(permutations(range(3)))


def meet(x, y):
    return x & y


def join(x, y):
    z = x | y
    return 7 if bin(z).count("1") > 1 else z


TYPES = {}
for t in product(SUBS, repeat=3):
    if join(join(t[0], t[1]), t[2]) == 7:
        TYPES.setdefault(sum(DIM[x] for x in t), []).append(t)


def line_data(a, b, c):
    """a,b,c: types at the three points of a line. Returns (forced omissions mask, capacity)."""
    span, cap = 0, 0
    for s in PERMS:
        f = a[s[0]] & b[s[1]] & c[s[2]]
        span = join(span, f)
        cap += DIM[f]
    # functionals: phi_v = the one whose kernel is the nonzero vector v (mask bit of v)
    if span == 0:
        omit = 7          # all three functionals vanish
    elif span == 7:
        omit = 0
    else:
        omit = span       # only the functional with kernel = span
    return omit, cap


# GL3(F2) acting on points
def gl3():
    mats = []
    for cols in product(PTS, repeat=3):
        e1, e2, e3 = cols
        imgs = {}
        ok = True
        for v in PTS:
            w = (e1 if v & 1 else 0) ^ (e2 if v & 2 else 0) ^ (e3 if v & 4 else 0)
            if w == 0:
                ok = False
                break
            imgs[v] = w
        if ok and len(set(imgs.values())) == 7:
            mats.append(imgs)
    assert len(mats) == 168
    return mats


G = gl3()


def budgets(S):
    reps = set()
    for c in product(range(2, 7), repeat=7):
        if sum(c) != S:
            continue
        cost = dict(zip(PTS, c))
        key = min(tuple(cost[g[p]] for p in PTS) for g in G)
        reps.add(key)
    return sorted(reps, reverse=True)


def rename(x, s):
    if x in (0, 7):
        return x
    return 1 << s[x.bit_length() - 1]


def canonical(t):
    return min(tuple(rename(t[i], s) for i in pi) for pi in PERMS for s in PERMS)


def search(cost, full=False):
    order = PTS
    closing = {p: [l for l in LINES if max(l) == p] for p in PTS}
    assign = {}
    caps = Counter()
    nodes = [0] * 8

    def rec(i, omitted, cap):
        nodes[i] += 1
        if i == 7:
            caps[cap] += 1
            return
        p = order[i]
        for t in TYPES.get(cost[i], []):
            if i == 0 and not full and canonical(t) != t:
                continue
            assign[p] = t
            om, cp = omitted, cap
            ok = True
            for l in closing[p]:
                o, c = line_data(*(assign[q] for q in l))
                if om & o:
                    ok = False
                    break
                om |= o
                cp += c
            if ok:
                rec(i + 1, om, cp)
        assign.pop(p, None)

    rec(0, 0, 0)
    return nodes, dict(caps)


if __name__ == "__main__":
    full = "--full" in sys.argv
    smax = int(next((a for a in sys.argv[1:] if a.isdigit()), "17"))
    print("types per cost", {k: len(v) for k, v in sorted(TYPES.items())}, "full" if full else "reduced")
    worst = {}
    for S in range(14, smax + 1):
        for cost in budgets(S):
            nodes, caps = search(cost, full)
            mx = max(caps) if caps else None
            worst[S] = max(worst.get(S, -1), mx if mx is not None else -1)
            print(f"S={S} cost={cost} nodes={nodes} survivors={sum(caps.values())} "
                  f"capacity={caps} needed>={S-3}", flush=True)
        print(f"== S={S}: maximal capacity {worst[S] if worst[S] >= 0 else 'none'}, needed {S-3}", flush=True)
    assert all(v < S - 3 for S, v in worst.items())
    print("all budgets fail the capacity test")
