"""Independent re-check of the last step of codex-astra-a10-f2-aufzaehlung.md (sections 4-6).

Model (stated in the report, opus-gegenlesung-f2-kette.md):
 * Fano points and lines are nonzero vectors of F_2^3 (bitmasks 1..7); line n = {p : n.p = 0}.
 * Omega sites: 11. A 2-dim binary relation space Lambda is given by one column in F_2^2
   per site (the values of a basis of Lambda on that site).
 * Every site carries a colour bijection: its three colours <-> the three points of its line.
Conditions tested (all derived in the report, none taken from Astra's code):
 (G) every nonzero lambda in Lambda vanishes on all sites of at most one line;
 (R) number of sites on line n equals the rank r_n of Lambda on line n (r_n <= 2);
 (L) at every point P: the restriction Lambda|_P has rank 2, and it splits by colours:
     sum over colours c of rank(columns of sites whose colour at P is c) == 2;
 (B) optional point budget: t_P <= 2 d_P with d_P = t_P - 2, i.e. t_P >= 4.
The search runs over all 35 rank vectors that (G) and (R) allow, once without and once with (B).
Pruning uses only monotone parts of the conditions: the colour-rank sum at a point and the
number of omitted lines per lambda can only grow when sites are added. The GL_2(F_2) symmetry
of the basis of Lambda is fixed by giving the two sites of the first double line columns 1, 2.
"""
from itertools import product, permutations, combinations

PTS = range(1, 8)
def dot(a, b):
    return bin(a & b).count("1") % 2
LINES = {n: [p for p in PTS if dot(n, p) == 0] for n in PTS}
NZ = [1, 2, 3]  # nonzero vectors of F_2^2 as bitmasks
PERMS = list(permutations(range(3)))
COLOUR_LIMIT = 2  # the derived condition is: colour-rank sum == 2

def rank2(cols):
    s = set(c for c in cols if c)
    if not s:
        return 0
    if len(s) == 1:
        return 1
    return 2

def shapes():
    """Rank vectors (r_n) with sum <= 11 and at most 3 omissions in total (condition G)."""
    out = []
    for r in product(range(3), repeat=7):
        if sum(r) <= 11 and sum(2 ** (2 - x) - 1 for x in r) <= 3:
            out.append(r)
    return out

def site_options(k):
    """Columns for k sites on one line with rank k (k = 1 or 2), and colour bijections.
    Sites on a line are unordered; we still enumerate ordered and accept the duplication."""
    opts = []
    if k == 1:
        for c in NZ:
            for pi in PERMS:
                opts.append(((c, pi),))
    else:
        for c1, c2 in product(NZ, NZ):
            if c1 == c2:
                continue
            for p1, p2 in product(PERMS, PERMS):
                if (c1, p1) > (c2, p2):
                    continue
                opts.append(((c1, p1), (c2, p2)))
    return opts

def omission_ok(assign):
    # (G): each nonzero lambda = linear functional on F_2^2 columns; lambda(col) = parity(l & col)
    for lam in NZ:
        omitted = 0
        for n, sites in assign.items():
            if all(dot(lam, c) == 0 for c, _ in sites):
                omitted += 1
        if omitted > 1:
            return False
    return True

def point_partial_ok(P, assign):
    bycol = {0: [], 1: [], 2: []}
    for n, sites in assign.items():
        if P in LINES[n]:
            idx = LINES[n].index(P)
            for c, pi in sites:
                bycol[pi[idx]].append(c)
    return sum(rank2(v) for v in bycol.values()) <= COLOUR_LIMIT

def omission_partial_ok(assign):
    for lam in NZ:
        if sum(all(dot(lam, c) == 0 for c, _ in sites) for sites in assign.values()) > 1:
            return False
    return True

def point_ok(P, assign, budget):
    cols = []
    bycol = {0: [], 1: [], 2: []}
    for n, sites in assign.items():
        if P in LINES[n]:
            idx = LINES[n].index(P)
            for c, pi in sites:
                cols.append(c)
                bycol[pi[idx]].append(c)
    if rank2(cols) != 2:
        return False
    if not 2 <= sum(rank2(v) for v in bycol.values()) <= COLOUR_LIMIT:
        return False
    if budget and len(cols) < 4:
        return False
    return True

class Found(Exception):
    pass

def search(shape, budget, first=False):
    order = sorted(PTS, key=lambda n: -shape[n - 1])
    found = [0]
    def visit(i, assign):
        if i == 7:
            if omission_ok(assign):
                found[0] += 1
                if first:
                    raise Found
            return
        n = order[i]
        opts = site_options(shape[n - 1])
        if i == 0:
            opts = [o for o in opts if [c for c, _ in o] == [1, 2]]
        for o in opts:
            assign[n] = o
            done = set(order[:i + 1])
            ok = omission_partial_ok(assign)
            for P in LINES[n]:
                if not ok:
                    break
                if all(m in done for m in PTS if P in LINES[m]):
                    ok = point_ok(P, assign, budget)
                else:
                    ok = point_partial_ok(P, assign)
            if ok:
                visit(i + 1, assign)
            del assign[n]
    visit(0, {})
    return found[0]

def control(limit):
    """Sanity control: weaken the colour test to 'colour-rank sum <= limit' and look, for one
    triangle shape, for one surviving assignment (search stops at the first). With limit = 3 an assignment must exist,
    otherwise the zero above could come from a bug in the search."""
    global COLOUR_LIMIT
    COLOUR_LIMIT = limit
    shape = tuple(1 if n in (1, 2, 4) else 2 for n in PTS)
    try:
        search(shape, False, first=True)
        hit = False
    except Found:
        hit = True
    COLOUR_LIMIT = 2
    return hit

def main():
    sh = shapes()
    print("rank vectors allowed by (G) with sum <= 11:", len(sh))
    full = [r for r in sh if sum(r) == 11]
    print("with sum == 11 (needed since r_n = sites on n and 11 sites):", len(full),
          "all of type 3x1+4x2:", all(sorted(r) == [1, 1, 1, 2, 2, 2, 2] for r in full))
    conc = tri = 0
    for r in full:
        singles = [n for n in PTS if r[n - 1] == 1]
        if singles[0] ^ singles[1] == singles[2]:
            conc += 1
        else:
            tri += 1
    print("concurrent single lines:", conc, "triangle:", tri)
    # Without the point budget: colour test alone, all 35 shapes.
    tot = {}
    for budget in (False, True):
        s = 0
        for r in full:
            s += search(r, budget)
        tot[budget] = s
        print("budget" if budget else "no budget", "surviving labelled assignments:", s)
    print("control, triangle 1,2,4, colour-rank sum <= 3 instead of == 2, assignment found:", control(3))
    return tot

if __name__ == "__main__":
    main()
