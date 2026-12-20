"""A10 with binary alpha-skeleton over an arbitrary field K of characteristic 2.

Model (derived in fable-farben-jenseits-f2.md, section 6):
 * Fano points and lines are the nonzero vectors of F_2^3 (bitmasks 1..7); line n = {p : n.p = 0}.
 * 11 Omega sites, each on a Fano line, each with a colour bijection colours <-> points of its line.
 * The relation space Lambda of the concatenated paths is 2-dimensional over K.  Every site
   carries a linear functional on Lambda.  Only its matroid matters: label 0 (zero functional)
   or a class label 1, 2, ... (a point of P^1(K)).  Over F_2 there are three classes.
Conditions (all necessary under the inputs of the report):
 (O) at most three sites per line, every line used, 11 sites in total;
 (G) every line has rank >= 1 and lines of rank 1 have pairwise different classes
     (a nonzero relation omits at most one line);
 (T) 4 <= t_P <= 6 at every point (d_P = t_P - 2, t_P <= 2 d_P, d_P <= 4);
 (L) at every point the colour ranks are (2,0,0) or (1,1,0) with two different classes;
 (X) at every node (point, colour) the tensors [line] (x) endpoint are linearly independent.
Two phases: (1) occupancies and labels line by line, pruned by the existence of a local
colouring at every point whose three lines are labelled; (2) the colour bijections.
Options:
   --max-classes k   at most k classes (k = 3 together with --no-zero is the F_2 case)
   --no-zero         forbid the zero functional
   --no-tensor       drop condition (X)                      (control)
   --weak-colour     colour-rank sum <= 3 instead of (L)     (control, must find assignments)
   --no-g            drop the class condition of (G)         (control)
   --raw-labels      no symmetry breaking for the class labels and the order of the sites of
                     a line; the found patterns are brought to canonical form and counted as
                     a set (control of the symmetry breaking; use with --max-classes)
   --examples k      print k examples per class number
"""
import sys
from itertools import product

PTS = list(range(1, 8))
def dot(a, b):
    return bin(a & b).count("1") % 2
LINES = {n: [p for p in PTS if dot(n, p) == 0] for n in PTS}
THROUGH = {p: [n for n in PTS if dot(n, p) == 0] for p in PTS}

ARGS = sys.argv[1:]
def flag(name):
    return name in ARGS
def val(name, default):
    return int(ARGS[ARGS.index(name) + 1]) if name in ARGS else default
MAXC = val("--max-classes", 11)
NOZERO = flag("--no-zero")
NOTENSOR = flag("--no-tensor")
WEAK = flag("--weak-colour")
NOG = flag("--no-g")
RAW = flag("--raw-labels")
NEX = val("--examples", 2)

# --- subspaces of the 2-dimensional Lambda: annihilator of a set of labels -----------------
def ann(labels):
    s = frozenset(l for l in labels if l)
    if not s:
        return ("all",)
    if len(s) == 1:
        return ("line", next(iter(s)))
    return ("zero",)
DIM = {"all": 2, "line": 1, "zero": 0}
def sum_dim(subs):
    if any(a[0] == "all" for a in subs):
        return 2
    return min(2, len(set(a[1] for a in subs if a[0] == "line")))
def cap_dim(subs):
    if any(a[0] == "zero" for a in subs):
        return 0
    cl = set(a[1] for a in subs if a[0] == "line")
    return 2 if not cl else (1 if len(cl) == 1 else 0)

def node_ok(node):
    """node: list of (line slot 0..2, label).  Condition (X):
    dim A1 + dim A2 + dim A3 - dim(A1+A2+A3) == 2 dim(A1 cap A2 cap A3),
    A_i = annihilator in Lambda of the functionals of the sites of slot i in the node."""
    subs = [ann([l for s, l in node if s == i]) for i in range(3)]
    return sum(DIM[a[0]] for a in subs) - sum_dim(subs) == 2 * cap_dim(subs)

def point_ok(entries):
    """entries: list of (line slot, label, colour) of all sites through the point."""
    ranks = []
    for c in range(3):
        node = [(s, l) for s, l, col in entries if col == c]
        cl = frozenset(l for s, l in node if l)
        ranks.append((min(2, len(cl)), cl))
        if node and not NOTENSOR and not node_ok(node):
            return False
    rs = sorted(r for r, _ in ranks)
    if WEAK:
        return 2 <= sum(rs) <= 3 and len(frozenset().union(*[cl for _, cl in ranks])) >= 2
    if rs == [0, 0, 2]:
        return True
    if rs == [0, 1, 1]:
        a, b = [cl for r, cl in ranks if r == 1]
        return a != b
    return False

CACHE = {}
def local_colourings(star):
    """star: tuple of three tuples of labels (one per line through the point).
    Returns all colour tuples (in star order) passing point_ok.  Cached up to relabelling."""
    ren = {0: 0}
    canon = tuple(tuple(ren.setdefault(l, len(ren)) for l in part) for part in star)
    if canon in CACHE:
        return CACHE[canon]
    flat = [(s, l) for s, part in enumerate(canon) for l in part]
    t = len(flat)
    out = []
    if 4 <= t <= 6:
        for cols in product(range(3), repeat=t):
            if point_ok([(flat[i][0], flat[i][1], cols[i]) for i in range(t)]):
                out.append(cols)
    CACHE[canon] = out
    return out

# --- phase 2: colour bijections ----------------------------------------------------------
def colour(labels):
    """labels: dict line -> tuple of labels.  Returns one full colouring or None, and the count
    is not needed: existence decides.  DFS over points, most constrained first."""
    stars = {P: tuple(labels[n] for n in THROUGH[P]) for P in PTS}
    options = {P: local_colourings(stars[P]) for P in PTS}
    order = sorted(PTS, key=lambda P: len(options[P]))
    used = {(n, j): {} for n in labels for j in range(len(labels[n]))}
    def rec(k):
        if k == 7:
            return True
        P = order[k]
        sites = [(n, j) for n in THROUGH[P] for j in range(len(labels[n]))]
        for cols in options[P]:
            if any(cols[i] in used[s].values() for i, s in enumerate(sites)):
                continue
            for i, s in enumerate(sites):
                used[s][P] = cols[i]
            if rec(k + 1):
                return True
            for s in sites:
                del used[s][P]
        return False
    if rec(0):
        return {s: dict(c) for s, c in used.items()}
    return None

# --- phase 1: occupancies and labels -----------------------------------------------------
LORDER = [1, 2, 3, 4, 5, 6, 7]
found = 0
canon_set = set()
label_patterns = 0
stats = {}
examples = {}

def line_rank(lab):
    return min(2, len(set(l for l in lab if l)))

def labellings(m, nmax):
    lo = 1 if NOZERO else 0
    def rec(j, cur, nm):
        if j == m:
            yield tuple(cur), nm
            return
        start = lo if RAW else max(lo, cur[-1] if cur else lo)
        for l in range(start, (MAXC if RAW else min(nm + 1, MAXC)) + 1):
            cur.append(l)
            yield from rec(j + 1, cur, max(nm, l))
            cur.pop()
    yield from rec(0, [], nmax)

def phase1(k, labels, nmax, total, single):
    global found, label_patterns
    if k == 7:
        if total != 11:
            return
        label_patterns += 1
        col = colour(labels)
        if col is None:
            return
        found += 1
        if RAW:
            ren = {0: 0}
            canon_set.add(tuple(tuple(sorted(ren.setdefault(l, len(ren)) if l else 0
                                             for l in sorted(labels[n], key=lambda x: (x == 0, 0))))
                                for n in LORDER))
        key = (nmax, sum(1 for n in labels for l in labels[n] if l == 0),
               tuple(sorted(len(labels[n]) for n in labels)))
        stats[key] = stats.get(key, 0) + 1
        if len(examples.setdefault(nmax, [])) < NEX:
            examples[nmax].append((dict(labels), col))
        return
    n = LORDER[k]
    rest = 7 - k - 1
    for m in (1, 2, 3):
        if total + m + rest > 11:
            break
        if total + m + 3 * rest < 11:
            continue
        for lab, nm in labellings(m, nmax):
            r = line_rank(lab)
            if r == 0:
                continue
            c = None
            if r == 1:
                c = next(l for l in lab if l)
                if c in single and not NOG:
                    continue
            labels[n] = lab
            ok = True
            for P in LINES[n]:
                th = THROUGH[P]
                if all(x in labels for x in th):
                    if not local_colourings(tuple(labels[x] for x in th)):
                        ok = False
                        break
                else:
                    have = sum(len(labels[x]) for x in th if x in labels)
                    if have + sum(1 for x in th if x not in labels) > 6:
                        ok = False
                        break
            if ok:
                phase1(k + 1, labels, nm, total + m, single | {c} if c else single)
            del labels[n]

if __name__ == "__main__":
    print("options:", " ".join(ARGS) if ARGS else "(none)")
    phase1(0, {}, 0, 0, frozenset())
    print("label patterns passing all local tests:", label_patterns)
    print("label patterns with a colouring:", found)
    if RAW:
        print("distinct patterns up to relabelling and order within lines:", len(canon_set))
    for key in sorted(stats):
        print("  classes", key[0], "zero sites", key[1], "occupancy", key[2], "count", stats[key])
    for nc in sorted(examples):
        for labels, col in examples[nc]:
            print("example with", nc, "classes")
            for n in sorted(labels):
                print("   line", n, "points", LINES[n], "sites:",
                      [(labels[n][j], [col[(n, j)][P] for P in LINES[n]])
                       for j in range(len(labels[n]))])
