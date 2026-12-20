"""Independent recount of the finite Fano test for A_11 over F_2
(codex-astra-a11-a12-f2.md, sections 3-6). Own encoding, no symmetry
reduction. Python 3, standard library only."""
from itertools import product, permutations, combinations

# Fano plane: points are nonzero vectors of F_2^3, lines are triples {p,q,p^q}.
POINTS = list(range(1, 8))
LINES = sorted({tuple(sorted((p, q, p ^ q))) for p in POINTS for q in POINTS if p < q})
assert len(LINES) == 7

# Subspaces of F_2^2 as sets of their nonzero vectors (1=(1,0), 2=(0,1), 3=(1,1)).
SUBS = [frozenset(), frozenset({1}), frozenset({2}), frozenset({3}), frozenset({1, 2, 3})]
def dim(s): return {0: 0, 1: 1, 3: 2}[len(s)]
def span(vs):
    vs = set(vs)
    return frozenset({1, 2, 3}) if len(vs) > 1 else frozenset(vs)
FUNCS = (1, 2, 3)                      # nonzero functionals on F_2^2
def ev(f, v): return bin(f & v).count("1") % 2

def local_types(budget):
    """Triples (B_c) for the three colours at one point: dims sum to budget,
    together they span F_2^2 (no nonzero relation omits all lines through P)."""
    return [t for t in product(SUBS, repeat=3)
            if sum(map(dim, t)) == budget and len(span(set().union(*t))) == 3]

def line_data(B, line):
    """Omitted functionals and capacity of one line (sum over its 6 frames)."""
    return _line_data(B[line[0]], B[line[1]], B[line[2]])

from functools import lru_cache
@lru_cache(maxsize=None)
def _line_data(t0, t1, t2):
    """t_i = colour triple of subspaces at the i-th point of the line."""
    T = (t0, t1, t2)
    frames = []
    for col in permutations(range(3)):          # col[i] = colour of line[i]
        s = T[0][col[0]] & T[1][col[1]] & T[2][col[2]]
        frames.append(s)
    sp = span(set().union(*frames))
    omitted = frozenset(f for f in FUNCS if all(ev(f, v) == 0 for v in sp))
    return omitted, sum(map(dim, frames))

def search(budgets):
    """budgets: dict point -> local budget. Returns (number of full assignments
    passing the omission test, set of capacities M)."""
    order = POINTS
    closing = {p: [L for L in LINES if max(L) == p] for p in order}
    types = {b: local_types(b) for b in set(budgets.values())}
    hits, caps = 0, set()
    B = {}
    def rec(i, omitted, cap):
        nonlocal hits
        if i == len(order):
            hits += 1; caps.add(cap); return
        p = order[i]
        for t in types[budgets[p]]:
            B[p] = t
            om, c, ok = set(omitted), cap, True
            for L in closing[p]:
                o, k = line_data(B, L)
                if om & o:                      # one relation omits two lines
                    ok = False; break
                om |= o; c += k
            if ok:
                rec(i + 1, om, c)
        B.pop(p, None)
    rec(0, set(), 0)
    return hits, caps

if __name__ == "__main__":
    print("local types:", {b: len(local_types(b)) for b in (2, 3, 4)})
    # S = 14: all points budget 2.
    h, caps = search({p: 2 for p in POINTS})
    print("S=14 budget 2^7: assignments", h, "capacities", sorted(caps), "needed >=", 11)
    # S = 15: one point with budget 3, every position (no GL_3 reduction).
    tot, allcaps = 0, set()
    for q in POINTS:
        h, caps = search({p: (3 if p == q else 2) for p in POINTS})
        tot += h; allcaps |= caps
    print("S=15 one point 3: assignments", tot, "capacities", sorted(allcaps), "needed >=", 12)
