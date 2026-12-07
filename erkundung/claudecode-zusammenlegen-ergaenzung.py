"""Restriction with regrouping (part A) and the projector test of the completion (part B).

Outside the stages, unchecked, no status.

Call from the repository root:
    python3 -I -B erkundung/claudecode-zusammenlegen-ergaenzung.py          # parts A and B
    python3 -I -B erkundung/claudecode-zusammenlegen-ergaenzung.py A        # part A only
    python3 -I -B erkundung/claudecode-zusammenlegen-ergaenzung.py B        # part B only
    python3 -I -B erkundung/claudecode-zusammenlegen-ergaenzung.py U        # groups of section 5

Starting point: erkundung/claudecode-traeger-deltaA0.py (helpers rr, primitive).
Arithmetic: part A exact over Z / Q (integers and fractions.Fraction),
part B exact over F_5.  No floating point number is used.

Part A.  A format-preserving restriction of codimension k is a pair (Phi, D)
of k-dimensional subspaces, Phi in E^* (= S^perp) and D in E, with
non-degenerate pairing (E = S + D direct).  The restricted factors are
v' = v mod Phi (rows of v as functionals on S) and w' = w mod D.  A product
dies if v' = 0 or w' = 0.  The surviving products are grouped in one of the
three slots by a common projective factor line; a group G costs the matrix
rank h_G of its remaining two-slot part.  The gain is
g = r - sum_G h_G  (erkundung/chatgpt-ergaenzung-kompression.md, section A).

Part B.  The projector test of section B of the same report, at the F_5
kernel "m=4 F_5 alle-rkB2" of erkundung/abflachung-bloecke/allgemein/
suche_delta1.py, and as positive control at HK5 reduced mod 5.
"""
import itertools
import json
import sys
import time
from fractions import Fraction as Fr
from math import gcd, isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARGS = sys.argv[1:]

# ---------------------------------------------------------------------------
# exact linear algebra over Z / Q (from claudecode-traeger-deltaA0.py)
# ---------------------------------------------------------------------------


def lcm(a, b):
    return a // gcd(a, b) * b


def _norm(a):
    g = 0
    for x in a:
        g = gcd(g, x)
    if g == 0:
        return a
    a = [x // g for x in a]
    if next(x for x in a if x) < 0:
        a = [-x for x in a]
    return a


def primitive(vec):
    """Primitive integer vector on the same line, leading entry > 0; None for 0."""
    den = 1
    for x in vec:
        if isinstance(x, Fr):
            den = lcm(den, x.denominator)
    w = [int(x * den) for x in vec]
    g = 0
    for x in w:
        g = gcd(g, x)
    if g == 0:
        return None
    w = [x // g for x in w]
    if next(x for x in w if x) < 0:
        w = [-x for x in w]
    return tuple(w)


def prim_scale(vec):
    """(primitive vector, integer lambda) with vec = lambda * primitive; vec integer."""
    g = 0
    for x in vec:
        g = gcd(g, x)
    if g == 0:
        return None, 0
    lead = next(x for x in vec if x)
    if lead < 0:
        g = -g
    return tuple(x // g for x in vec), g


def rr(rows):
    """Canonical reduced echelon basis (primitive integer rows) of span(rows)."""
    basis = []
    for a in rows:
        a = _norm(list(a))
        for j, b in basis:
            if a[j]:
                a = _norm([x * b[j] - a[j] * y for x, y in zip(a, b)])
        j = next((i for i, x in enumerate(a) if x), None)
        if j is None:
            continue
        basis = [(jj, _norm([x * a[j] - b[j] * y for x, y in zip(b, a)]) if b[j] else b)
                 for jj, b in basis]
        basis.append((j, a))
        basis.sort(key=lambda pb: pb[0])
    return tuple(tuple(b) for _, b in basis)


def rank_int(rows):
    """Rank over Q of an integer matrix (fraction-free elimination)."""
    rows = [list(r) for r in rows if any(r)]
    r = 0
    if not rows:
        return 0
    ncol = len(rows[0])
    for c in range(ncol):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        pr = rows[r]
        a = pr[c]
        for i in range(r + 1, len(rows)):
            b = rows[i][c]
            if b:
                rows[i] = [a * x - b * y for x, y in zip(rows[i], pr)]
        r += 1
        if r == len(rows):
            break
    return r


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def nullspace_q(rows, ncol):
    """Basis of {x : rows x = 0} over Q (list of Fraction vectors)."""
    M = [[Fr(x) for x in r] for r in rows]
    piv = []
    r = 0
    for c in range(ncol):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = 1 / M[r][c]
        M[r] = [x * inv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(ncol) if c not in piv]
    out = []
    for f in free:
        x = [Fr(0)] * ncol
        x[f] = Fr(1)
        for i, c in enumerate(piv):
            x[c] = -M[i][f]
        out.append(x)
    return out


def intersect(A, B):
    """Basis (primitive integer rows) of span(A) cap span(B)."""
    if not A or not B:
        return ()
    m = len(A[0])
    cols = list(A) + list(B)
    # coefficients c with sum c_i cols_i = 0
    mat = [[cols[i][j] for i in range(len(cols))] for j in range(m)]
    ker = nullspace_q(mat, len(cols))
    vecs = []
    for c in ker:
        v = [sum(c[i] * A[i][j] for i in range(len(A))) for j in range(m)]
        p = primitive(v)
        if p:
            vecs.append(p)
    return rr(vecs)


def reducer(basis):
    """Return a function mapping an integer row to its class mod span(basis).

    basis: canonical rr basis.  The class is represented by the coordinates
    off the pivot columns after fraction-free elimination; the same scalar
    (product of the pivots) multiplies every input, so proportionality and
    ranks of families of reduced rows are those of the quotient.
    """
    piv = [next(i for i, x in enumerate(b) if x) for b in basis]
    keep = [j for j in range(len(basis[0])) if j not in piv] if basis else None

    def red(row):
        a = list(row)
        for j, b in zip(piv, basis):
            if a[j]:
                a = [x * b[j] - a[j] * y for x, y in zip(a, b)]
            else:
                a = [x * b[j] for x in a]
        return [a[j] for j in keep]
    return red


# ---------------------------------------------------------------------------
# schemes
# ---------------------------------------------------------------------------


class Scheme:
    def __init__(self, name, m, prods, ring="Z"):
        self.name, self.m, self.prods, self.ring = name, m, prods, ring
        self.r = len(prods)


def load_json(rel):
    d = json.loads((ROOT / rel).read_text())
    prods = [tuple([[int(x) for x in row] for row in p[k]] for k in ("u", "v", "w"))
             for p in d["products"]]
    return Scheme(Path(rel).stem, len(prods[0][1][0]), prods, d.get("ring", "Z"))


def brent(prods, m):
    """Number of violated Brent equations for <3,2,m> (exact)."""
    bad = 0
    tot = 0
    for i, j, b, l, h, g in itertools.product(range(3), range(2), range(2), range(m), range(3), range(m)):
        s = sum(u[i][j] * v[b][l] * w[h][g] for u, v, w in prods)
        tot += 1
        if s != (1 if (i == h and j == b and l == g) else 0):
            bad += 1
    return tot, bad


def mrank(M):
    return rank_int(M)


# ---------------------------------------------------------------------------
# part A: candidates for k = 1
# ---------------------------------------------------------------------------


def rat_roots(polys):
    """Common rational roots of a list of polynomials (c0, c1, c2); 'all' if all vanish."""
    nz = [p for p in polys if any(p)]
    if not nz:
        return "all"
    deg = lambda p: 2 if p[2] else (1 if p[1] else 0)
    p = min(nz, key=deg)
    d = deg(p)
    cand = []
    if d == 0:
        return []
    if d == 1:
        cand = [Fr(-p[0], p[1])]
    else:
        c0, c1, c2 = p
        disc = c1 * c1 - 4 * c2 * c0
        if disc >= 0:
            s = isqrt(disc)
            if s * s == disc:
                cand = list({Fr(-c1 + s, 2 * c2), Fr(-c1 - s, 2 * c2)})
    return [x for x in cand if all(q[0] + q[1] * x + q[2] * x * x == 0 for q in nz)]


def pencil_events(P, Q):
    """Rank <= 1 members P - lam Q (lam finite): ('pt', line) or ('line', p, q)."""
    rows, m = len(P), len(P[0])
    polys = []
    for a, b in itertools.combinations(range(rows), 2):
        for j, l in itertools.combinations(range(m), 2):
            c0 = P[a][j] * P[b][l] - P[a][l] * P[b][j]
            c1 = -(P[a][j] * Q[b][l] + Q[a][j] * P[b][l] - P[a][l] * Q[b][j] - Q[a][l] * P[b][j])
            c2 = Q[a][j] * Q[b][l] - Q[a][l] * Q[b][j]
            polys.append((c0, c1, c2))
    roots = rat_roots(polys)
    out = []
    if roots == "all":
        rp, rq = rr(P), rr(Q)
        if len(rp) == 1 and len(rq) == 1 and rp != rq:
            out.append(("line", rp[0], rq[0]))
        return out
    for lam in roots:
        N = [[lam.denominator * x - lam.numerator * y for x, y in zip(pr, qr)] for pr, qr in zip(P, Q)]
        sp = rr(N)
        if len(sp) == 1:
            out.append(("pt", sp[0]))
    return out


def candidates_k1(mats, m, generic_seed):
    """Candidate lines (points of P(E) or P(E^*)) generated by the factor matrices.

    returns dict: point -> set of origin labels
    """
    pts = {}

    def add(p, lab):
        p = tuple(p)
        pts.setdefault(p, set()).add(lab)
    spaces = []
    for t, M in enumerate(mats):
        sp = rr(M)
        if len(sp) == 1:
            add(sp[0], "Traeger")
        elif len(sp) < m:
            spaces.append(sp)
    lines = {}
    for s, t in itertools.combinations(range(len(mats)), 2):
        for ev in pencil_events(mats[s], mats[t]):
            if ev[0] == "pt":
                add(ev[1], "Buendel")
            else:
                L = rr([ev[1], ev[2]])
                lines.setdefault(L, (ev[1], ev[2]))
    support = [p for p, c in pts.items() if "Traeger" in c]
    for a, b in itertools.combinations(support, 2):
        lines.setdefault(rr([a, b]), (a, b))
    lines_l = list(lines)
    # intersections line x line and line x space
    for A, B in itertools.combinations(lines_l, 2):
        if rank_int(list(A) + list(B)) == 3:
            I = intersect(A, B)
            if len(I) == 1:
                add(I[0], "Schnitt")
    for A in lines_l:
        for S in spaces:
            if rank_int(list(A) + list(S)) == len(S) + 1:
                I = intersect(A, S)
                if len(I) == 1:
                    add(I[0], "Schnitt")
    # one generic point per line, one global generic point
    for A in lines_l:
        p, q = lines[A]
        for mu in (3, 5, 7, 11, 13):
            g = primitive([x + mu * y for x, y in zip(p, q)])
            if g not in pts:
                add(g, "Linie")
                break
    add(primitive(generic_seed[:m]), "generisch")
    return pts, len(lines_l), len(spaces)


# ---------------------------------------------------------------------------
# part A: evaluation of one restriction
# ---------------------------------------------------------------------------


class Side:
    """Reduced factor rows of all products for one subspace (Phi or D)."""

    def __init__(self, mats, basis):
        red = reducer(basis)
        self.basis = basis
        self.red = []
        self.key = []
        self.lam = []
        self.dead = set()
        for t, M in enumerate(mats):
            rows = [red(row) for row in M]
            flat = [x for row in rows for x in row]
            self.red.append(flat)
            k, lam = prim_scale(flat)
            self.key.append(k)
            self.lam.append(lam)
            if k is None:
                self.dead.add(t)


def group_matrix(slot, G, U, ukeyl, sv, sw):
    if slot == 0:   # common u: sum lam_i v'_i (x) w'_i
        return [[sum(ukeyl[i] * sv.red[i][a] * sw.red[i][b] for i in G) for b in range(len(sw.red[G[0]]))]
                for a in range(len(sv.red[G[0]]))]
    if slot == 1:   # common v': sum lam_i u_i (x) w'_i
        return [[sum(sv.lam[i] * U[i][a] * sw.red[i][b] for i in G) for b in range(len(sw.red[G[0]]))]
                for a in range(6)]
    return [[sum(sw.lam[i] * U[i][a] * sv.red[i][b] for i in G) for b in range(len(sv.red[G[0]]))]
            for a in range(6)]


def evaluate(S, uinfo, sv, sw):
    """Exact best gain for the restriction (sv, sw).  Returns (g, kills, groups).

    A class whose full matrix has rank |class| is dropped: then its factor
    families on both sides are independent and every subset has full rank
    too.  The remaining classes split into components linked by shared
    products; each component is solved by exhaustive assignment.
    """
    U, ukey, ulam = uinfo
    r = S.r
    dead = sv.dead | sw.dead
    alive = [t for t in range(r) if t not in dead]
    kills = len(dead)
    classes = []
    for slot, keyf in ((0, ukey), (1, sv.key), (2, sw.key)):
        d = {}
        for t in alive:
            d.setdefault(keyf[t], []).append(t)
        for k, mem in d.items():
            if len(mem) > 1:
                classes.append((slot, tuple(mem)))
    if not classes:
        return kills, sorted(dead), []
    cache = {}

    def cost(ci, G):
        if len(G) < 2:
            return len(G)
        key = (ci, G)
        if key not in cache:
            cache[key] = mrank(group_matrix(classes[ci][0], list(G), U, ulam, sv, sw))
        return cache[key]
    useful = [ci for ci, (slot, mem) in enumerate(classes) if cost(ci, mem) < len(mem)]
    if not useful:
        return kills, sorted(dead), []
    memb = {}
    for ci in useful:
        for t in classes[ci][1]:
            memb.setdefault(t, []).append(ci)
    # components of the class/product incidence
    parent = {ci: ci for ci in useful}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for t, cs in memb.items():
        for c in cs[1:]:
            parent[find(c)] = find(cs[0])
    comps = {}
    for ci in useful:
        comps.setdefault(find(ci), []).append(ci)
    total = 0
    det = []
    for comp in comps.values():
        terms = sorted({t for ci in comp for t in classes[ci][1]})
        multi = [t for t in terms if len(memb[t]) > 1]
        single = {t: memb[t][0] for t in terms if len(memb[t]) == 1}
        best = None
        for choice in itertools.product(*[memb[t] for t in multi]):
            assign = dict(single)
            assign.update(zip(multi, choice))
            groups = {}
            for t, ci in assign.items():
                groups.setdefault(ci, []).append(t)
            gain = 0
            dd = []
            for ci, G in groups.items():
                G = tuple(sorted(G))
                h = cost(ci, G)
                if h < len(G):
                    gain += len(G) - h
                    dd.append((classes[ci][0], G, h))
            if best is None or gain > best[0]:
                best = (gain, dd)
        total += best[0]
        det += best[1]
    return kills + total, sorted(dead), sorted(det)


def uinfo_of(S):
    U, ukey, ulam = [], [], []
    for u, v, w in S.prods:
        flat = [x for row in u for x in row]
        U.append(flat)
        k, lam = prim_scale(flat)
        ukey.append(k)
        ulam.append(lam)
    return U, ukey, ulam


SLOT = "ABC"


def fmt_vec(v):
    return "<" + ",".join(str(x) for x in v) + ">"


def fmt_space(B):
    return "<" + ";".join(",".join(str(x) for x in b) for b in B) + ">"


def search_k1(S, show=3):
    m = S.m
    V = [p[1] for p in S.prods]
    W = [p[2] for p in S.prods]
    t0 = time.time()
    cphi, nlv, nsv = candidates_k1(V, m, [1, 3, 8, 21, 55, 144, 377, 987, 2584, 6765])
    cd, nlw, nsw = candidates_k1(W, m, [2, 7, 19, 53, 149, 421, 1193, 3373, 9533, 26947])
    print(f"  Kandidaten Phi: {len(cphi)} (Ereignislinien {nlv}, Raeume {nsv}); "
          f"Kandidaten D: {len(cd)} (Ereignislinien {nlw}, Raeume {nsw})")
    orig = lambda c: "/".join(sorted(c))
    sides_v = {p: Side(V, (p,)) for p in cphi}
    sides_w = {p: Side(W, (p,)) for p in cd}
    uinfo = uinfo_of(S)
    best = -1
    hist = {}
    top = []
    merged = None
    npairs = 0
    for p, sv in sides_v.items():
        for q, sw in sides_w.items():
            if dot(p, q) == 0:
                continue
            npairs += 1
            g, kills, groups = evaluate(S, uinfo, sv, sw)
            hist[g] = hist.get(g, 0) + 1
            if g > best:
                best = g
                top = []
                merged = None
            if g == best and len(top) < show:
                top.append((p, q, kills, groups))
            if g == best and groups and merged is None:
                merged = (p, q, kills, groups)
    print(f"  Restriktionen ausgewertet: {npairs}, Zeit {time.time() - t0:.0f} s")
    print("  Verteilung des Gewinns g: " + "  ".join(f"g={k}:{v}" for k, v in sorted(hist.items())))
    print(f"  bester Gewinn g = {best}  (5k = 5, Differenz {best - 5:+d})")
    for p, q, kills, groups in top:
        gtxt = " ".join(f"{SLOT[s]}{[t + 1 for t in G]}->{h}" for s, G, h in groups) or "-"
        print(f"    Phi={fmt_vec(p)} [{orig(cphi[p])}]  D={fmt_vec(q)} [{orig(cd[q])}]  "
              f"geloescht={[t + 1 for t in kills]}  Gruppen: {gtxt}")
    if merged is not None:
        p, q, kills, groups = merged
        prods, ring = restricted_scheme(S, [p], [q], set(kills), groups)
        tot, bad = brent(prods, m - 1)
        gtxt = " ".join(f"{SLOT[s]}{[t + 1 for t in G]}->{h}" for s, G, h in groups)
        print(f"  Kontrolle mit Zusammenlegen: Phi={fmt_vec(p)} D={fmt_vec(q)} Gruppen {gtxt}: "
              f"gebautes Verfahren <3,2,{m - 1}> mit {len(prods)} Produkten ueber {ring}, "
              f"Brent {tot} Gleichungen, verletzt {bad}")
    else:
        print("  Kontrolle mit Zusammenlegen: kein bester Fall benutzt Zusammenlegen")
    return best, top, hist


# ---------------------------------------------------------------------------
# part A: k = 2, planes spanned by two k = 1 candidates, with a valid upper bound
# ---------------------------------------------------------------------------


def side_bound(side, ucl):
    """Upper bound for the part of the gain that one side can carry.

    kills of this side + sum(|class| - 1) over the classes of this side's own
    slot + sum over the u-classes of (alive members - rank of their reduced
    factors on this side).  For an A-group G the gain |G| - rank(X L Y^T)
    is at most (|G| - rk X) + (|G| - rk Y) (Sylvester), and |T| - rk is
    monotone under removing members, so the sum of the two side bounds bounds
    the total gain.
    """
    d = {}
    for t, k in enumerate(side.key):
        if t in side.dead:
            continue
        d.setdefault(k, []).append(t)
    b = len(side.dead) + sum(len(c) - 1 for c in d.values())
    for c in ucl:
        al = [t for t in c if t not in side.dead]
        if len(al) >= 2:
            b += len(al) - rank_int([side.red[t] for t in al])
    return b


def search_k2(S, target, special_only=False, show=3):
    """Planes spanned by two k = 1 candidates (plus support planes); exact
    evaluation of every admissible pair whose upper bound reaches target.
    special_only: only planes spanned by two special points (support, pencil,
    intersection) or by one special point and the global generic point."""
    m = S.m
    V = [p[1] for p in S.prods]
    W = [p[2] for p in S.prods]
    t0 = time.time()
    g1v, g2v = [1, 3, 8, 21, 55, 144, 377, 987, 2584, 6765][:m], [5, 2, 13, 7, 29, 17, 61, 41, 127, 97][:m]
    g1w, g2w = [2, 7, 19, 53, 149, 421, 1193, 3373, 9533, 26947][:m], [3, 1, 4, 1, 5, 9, 2, 6, 5, 3][:m]
    cphi, _, _ = candidates_k1(V, m, g1v)
    cd, _, _ = candidates_k1(W, m, g1w)

    def planes(pts, mats, extra):
        if special_only:
            pts = [q for q, c in pts.items() if c & {"Traeger", "Buendel", "Schnitt", "generisch"}]
        out = set()
        for a, b in itertools.combinations(list(pts), 2):
            out.add(rr([a, b]))
        for M in mats:
            sp = rr(M)
            if len(sp) == 2:
                out.add(sp)
        out.add(rr(extra))
        return sorted(out)
    PV = planes(cphi, V, [g1v, g2v])
    PW = planes(cd, W, [g1w, g2w])
    uinfo = uinfo_of(S)
    U, ukey, ulam = uinfo
    ucl = {}
    for t, k in enumerate(ukey):
        ucl.setdefault(k, []).append(t)
    ucl = [c for c in ucl.values() if len(c) > 1]
    sides_v = [Side(V, p) for p in PV]
    sides_w = [Side(W, q) for q in PW]
    bv = [side_bound(sv, ucl) for sv in sides_v]
    bw = [side_bound(sw, ucl) for sw in sides_w]
    print(f"  Ebenen Phi: {len(PV)}, Ebenen D: {len(PW)}, Paare gesamt {len(PV) * len(PW)}, "
          f"Aufbau {time.time() - t0:.0f} s")
    order_w = sorted(range(len(PW)), key=lambda j: -bw[j])
    nev = 0
    npass = 0
    best = -1
    top = []
    merged = None
    hist = {}
    for i in range(len(PV)):
        for j in order_w:
            if bv[i] + bw[j] < target:
                break
            npass += 1
            if rank_int([[dot(a, b) for b in PW[j]] for a in PV[i]]) < 2:
                continue
            nev += 1
            g, kills, groups = evaluate(S, uinfo, sides_v[i], sides_w[j])
            hist[g] = hist.get(g, 0) + 1
            if g > best:
                best, top, merged = g, [], None
            if g == best and len(top) < show:
                top.append((PV[i], PW[j], kills, groups))
            if g == best and groups and merged is None:
                merged = (PV[i], PW[j], kills, groups)
    print(f"  Paare mit Schranke >= {target}: {npass}, davon zulaessig und exakt ausgewertet: {nev}, "
          f"Zeit {time.time() - t0:.0f} s")
    print("  Verteilung des Gewinns g unter den ausgewerteten Paaren: " +
          ("  ".join(f"g={k}:{v}" for k, v in sorted(hist.items())) or "-"))
    print(f"  bester Gewinn unter den ausgewerteten Paaren: {best if best >= 0 else '-'}; "
          f"Paare mit g >= {target}: {sum(v for k, v in hist.items() if k >= target)}")
    for p, q, kills, groups in top:
        gtxt = " ".join(f"{SLOT[s]}{[t + 1 for t in G]}->{h}" for s, G, h in groups) or "-"
        print(f"    Phi={fmt_space(p)}  D={fmt_space(q)}  geloescht={[t + 1 for t in kills]}  Gruppen: {gtxt}")
    if merged is not None:
        p, q, kills, groups = merged
        prods, ring = restricted_scheme(S, list(p), list(q), set(kills), groups)
        tot, bad = brent(prods, m - 2)
        gtxt = " ".join(f"{SLOT[s]}{[t + 1 for t in G]}->{h}" for s, G, h in groups)
        print(f"  Kontrolle mit Zusammenlegen: Phi={fmt_space(p)} D={fmt_space(q)} Gruppen {gtxt}: "
              f"gebautes Verfahren <3,2,{m - 2}> mit {len(prods)} Produkten ueber {ring}, "
              f"Brent {tot} Gleichungen, verletzt {bad}")
    return best, top, hist


# ---------------------------------------------------------------------------
# part A: explicit restricted scheme (witness) with exact Brent check
# ---------------------------------------------------------------------------


def q_inverse(M):
    n = len(M)
    A = [[Fr(x) for x in row] + [Fr(int(i == j)) for j in range(n)] for i, row in enumerate(M)]
    for c in range(n):
        p = next(i for i in range(c, n) if A[i][c])
        A[c], A[p] = A[p], A[c]
        inv = 1 / A[c][c]
        A[c] = [x * inv for x in A[c]]
        for i in range(n):
            if i != c and A[i][c]:
                f = A[i][c]
                A[i] = [x - f * y for x, y in zip(A[i], A[c])]
    return [row[n:] for row in A]


def lattice_basis(vecs):
    """Z-basis (echelon) of the lattice generated by integer vectors."""
    rows = [list(v) for v in vecs if any(v)]
    out = []
    if not rows:
        return out
    n = len(rows[0])
    for c in range(n):
        while True:
            nz = [r for r in rows if r[c]]
            if len(nz) <= 1:
                break
            piv = min(nz, key=lambda r: abs(r[c]))
            new = []
            for r in rows:
                if r is not piv and r[c]:
                    q = r[c] // piv[c]
                    r = [x - q * y for x, y in zip(r, piv)]
                if any(r):
                    new.append(r)
            rows = new
        nz = [r for r in rows if r[c]]
        if nz:
            out.append(nz[0])
            rows = [r for r in rows if r is not nz[0]]
    return out


def int_factor(M):
    """M (integer n x n') = sum_j x_j y_j^T with exactly rank(M) integer terms."""
    cols = [[M[i][l] for i in range(len(M))] for l in range(len(M[0]))]
    B = lattice_basis(cols)
    piv = [next(i for i, x in enumerate(b) if x) for b in B]
    ys = [[0] * len(cols) for _ in B]
    for l, col in enumerate(cols):
        rest = list(col)
        for j, (pj, b) in enumerate(zip(piv, B)):
            q, rem = divmod(rest[pj], b[pj])
            assert rem == 0
            ys[j][l] = q
            rest = [x - q * y for x, y in zip(rest, b)]
        assert not any(rest)
    return [(b, y) for b, y in zip(B, ys)]


def q_factor(M):
    """Rank factorization over Q: M = sum_j x_j y_j^T."""
    rows = [[Fr(x) for x in r] for r in M]
    n, n2 = len(rows), len(rows[0])
    R = [r[:] for r in rows]
    piv = []
    rk = 0
    for c in range(n2):
        p = next((i for i in range(rk, n) if R[i][c]), None)
        if p is None:
            continue
        R[rk], R[p] = R[p], R[rk]
        inv = 1 / R[rk][c]
        R[rk] = [x * inv for x in R[rk]]
        for i in range(n):
            if i != rk and R[i][c]:
                f = R[i][c]
                R[i] = [x - f * y for x, y in zip(R[i], R[rk])]
        piv.append(c)
        rk += 1
    return [([rows[i][c] for i in range(n)], R[j]) for j, c in enumerate(piv)]


def restricted_scheme(S, Phi, D, kills, groups):
    """Build the restricted and regrouped scheme; returns (products, ring)."""
    m, k = S.m, len(Phi)
    X = [[int(x) for x in v] for v in rr([primitive(v) for v in nullspace_q(Phi, m)])]
    Z = X + [list(d) for d in D]
    Zi = q_inverse(Z)
    Y = [row[:m - k] for row in Zi]
    integral = all(x.denominator == 1 for row in Y for x in row)
    conv = (lambda x: int(x)) if integral else (lambda x: x)
    n = m - k
    vp = [[[conv(sum(v[b][l] * X[j][l] for l in range(m))) for j in range(n)] for b in range(2)]
          for u, v, w in S.prods]
    wp = [[[conv(sum(w[h][l] * Y[l][j] for l in range(m))) for j in range(n)] for h in range(3)]
          for u, v, w in S.prods]
    grouped = {t for _, G, _ in groups for t in G}
    out = []
    for t, (u, v, w) in enumerate(S.prods):
        if t in kills or t in grouped:
            continue
        out.append((u, vp[t], wp[t]))
    flat = lambda A: [x for row in A for x in row]
    for slot, G, h in groups:
        if slot == 0:
            base = primitive(flat(S.prods[G[0]][0]))
            lam = [Fr(next(x for x in flat(S.prods[i][0]) if x), next(x for x in base if x)) for i in G]
            M = [[sum(lam[j] * flat(vp[i])[a] * flat(wp[i])[b] for j, i in enumerate(G))
                  for b in range(3 * n)] for a in range(2 * n)]
        elif slot == 1:
            base = flat(vp[G[0]])
            idx = next(a for a, x in enumerate(base) if x)
            lam = [Fr(flat(vp[i])[idx]) / base[idx] for i in G]
            M = [[sum(lam[j] * flat(S.prods[i][0])[a] * flat(wp[i])[b] for j, i in enumerate(G))
                  for b in range(3 * n)] for a in range(6)]
        else:
            base = flat(wp[G[0]])
            idx = next(a for a, x in enumerate(base) if x)
            lam = [Fr(flat(wp[i])[idx]) / base[idx] for i in G]
            M = [[sum(lam[j] * flat(S.prods[i][0])[a] * flat(vp[i])[b] for j, i in enumerate(G))
                  for b in range(2 * n)] for a in range(6)]
        if integral and all(Fr(x).denominator == 1 for row in M for x in row):
            fac = int_factor([[int(x) for x in row] for row in M])
        else:
            integral = False
            fac = q_factor(M)
        assert len(fac) == h
        for x, y in fac:
            if slot == 0:
                out.append(([list(base[0:2]), list(base[2:4]), list(base[4:6])],
                            [list(x[b * n:(b + 1) * n]) for b in range(2)],
                            [list(y[c * n:(c + 1) * n]) for c in range(3)]))
            elif slot == 1:
                out.append(([list(x[0:2]), list(x[2:4]), list(x[4:6])], vp[G[0]],
                            [list(y[c * n:(c + 1) * n]) for c in range(3)]))
            else:
                out.append(([list(x[0:2]), list(x[2:4]), list(x[4:6])],
                            [list(y[b * n:(b + 1) * n]) for b in range(2)], wp[G[0]]))
    return out, ("Z" if integral else "Q")


def witness_json(prods, m, note):
    js = lambda A: [[(str(x) if isinstance(x, Fr) and x.denominator != 1 else int(x)) for x in row] for row in A]
    return json.dumps({"format": "3x2x%d" % m, "ring": "Z", "rank": len(prods), "note": note,
                       "products": [{"u": js(u), "v": js(v), "w": js(w)} for u, v, w in prods]})


def direct_sum(name, S1, S2):
    m1, m2 = S1.m, S2.m
    prods = []
    for u, v, w in S1.prods:
        prods.append((u, [row + [0] * m2 for row in v], [row + [0] * m2 for row in w]))
    for u, v, w in S2.prods:
        prods.append((u, [[0] * m1 + row for row in v], [[0] * m1 + row for row in w]))
    return Scheme(name, m1 + m2, prods)


def hk3_block():
    S6 = load_json("verfahren/3x2x6-r30-hk71.json")
    prods = [(u, [row[:3] for row in v], [row[:3] for row in w]) for u, v, w in S6.prods[:15]]
    return Scheme("hk3", 3, prods)


def part_a():
    print("=== Teil A: Abbau mit Zusammenlegen")
    schemes = [load_json(f"verfahren/3x2x{m}-r{5 * m}-hk71.json") for m in (5, 6, 7, 8)]
    schemes.append(load_json("versuche/s4-spurB-r4/daten/3x2x5-r25-s422e.json"))
    schemes.append(direct_sum("hk5+hk3", schemes[0], hk3_block()))
    summary = []
    for S in schemes:
        tot, bad = brent(S.prods, S.m)
        print(f"\n--- {S.name}: m={S.m} r={S.r}  Brent {tot} Gleichungen, verletzt {bad}")
        print(" k=1, alle Paare (Phi, D) aus den Kandidatenlisten:")
        b1, _, _ = search_k1(S)
        special = S.m >= 7
        print(" k=2, Ebenen aus zwei " + ("besonderen Punkten (Traeger, Buendel, Schnitt) oder einem besonderen "
              "und dem generischen Punkt" if special else "k=1-Kandidaten") +
              ", exakte Auswertung aller zulaessigen Paare mit Schranke >= 10:")
        b2, _, _ = search_k2(S, 10, special_only=special)
        summary.append((S.name, S.m, b1, b2, special))
    print("\n=== Teil A Uebersicht: bester Gewinn g je Verfahren")
    for name, m, b1, b2, special in summary:
        t2 = f"g={b2} ({b2 - 10:+d})" if b2 >= 10 else "kein Paar mit g >= 10" + (f", bestes ausgewertetes g={b2}" if b2 >= 0 else "")
        print(f"  {name}: m={m}  k=1: g={b1} ({b1 - 5:+d})  k=2 ({'reduziert' if special else 'voll'}): {t2}")


# ---------------------------------------------------------------------------
# part B: projector test over F_5
# ---------------------------------------------------------------------------

PB = 5


def nullspace_p(rows, ncol, p=PB):
    """Basis of {x : rows x = 0} over F_p."""
    M = [[x % p for x in r] for r in rows]
    piv = []
    r = 0
    for c in range(ncol):
        q = next((i for i in range(r, len(M)) if M[i][c]), None)
        if q is None:
            continue
        M[r], M[q] = M[q], M[r]
        inv = pow(M[r][c], -1, p)
        M[r] = [x * inv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    out = []
    for f in (c for c in range(ncol) if c not in piv):
        x = [0] * ncol
        x[f] = 1
        for i, c in enumerate(piv):
            x[c] = (-M[i][f]) % p
        out.append(x)
    return out


class Echelon:
    """Incremental row echelon form over F_p (membership, rank, certificate)."""

    def __init__(self, n, p=PB):
        self.n, self.p, self.rows = n, p, {}

    def reduce(self, v):
        v = [x % self.p for x in v]
        for c, row in self.rows.items():
            if v[c]:
                f = v[c]
                v = [(x - f * y) % self.p for x, y in zip(v, row)]
        return v

    def add(self, v):
        v = self.reduce(v)
        c = next((i for i, x in enumerate(v) if x), None)
        if c is None:
            return False
        inv = pow(v[c], -1, self.p)
        v = [x * inv % self.p for x in v]
        for cc in list(self.rows):
            row = self.rows[cc]
            if row[c]:
                f = row[c]
                self.rows[cc] = [(x - f * y) % self.p for x, y in zip(row, v)]
        self.rows[c] = v
        return True

    def rank(self):
        return len(self.rows)


def rank_p(vecs, n, p=PB, stop=None):
    """Rank over F_p; with stop, the count stops once it reaches stop."""
    e = Echelon(n, p)
    lim = n if stop is None else stop
    for v in vecs:
        e.add(v)
        if e.rank() >= lim:
            break
    return e.rank()


def proj_points(dim, p=PB):
    pts = []
    for v in itertools.product(range(p), repeat=dim):
        if any(v) and next(x for x in v if x) == 1:
            pts.append(list(v))
    return pts


def all_points_of_span(basis, p=PB):
    """All projective points (normalized) of the span of basis over F_p."""
    out = set()
    for coef in itertools.product(range(p), repeat=len(basis)):
        if not any(coef):
            continue
        v = [sum(c * b[i] for c, b in zip(coef, basis)) % p for i in range(len(basis[0]))]
        lead = next((x for x in v if x), None)
        if lead is None:
            continue
        inv = pow(lead, -1, p)
        out.add(tuple(x * inv % p for x in v))
    return out


class Core:
    """Rank-two kernel (A_t, B_t, C_t, U_t, V_t), B_u C_t A_u + U_t V_u = delta I_2."""

    def __init__(self, name, m, delta, As, Bs, Cs, Us, Vs, p=PB):
        self.name, self.m, self.delta, self.p = name, m, delta, p
        self.As, self.Bs, self.Cs, self.Us, self.Vs = As, Bs, Cs, Us, Vs
        self.ell = len(As)
        self.N = 6 * m + delta

    def idx(self, i, b, k):
        return (i * 2 + b) * self.m + k

    def L0(self):
        cols = []
        for A, B, V in zip(self.As, self.Bs, self.Vs):
            for z in range(2):
                c = [0] * self.N
                for i, b, k in itertools.product(range(3), range(2), range(self.m)):
                    c[self.idx(i, b, k)] = A[i][z] * B[b][k] % self.p
                for a in range(self.delta):
                    c[6 * self.m + a] = V[a][z] % self.p
                cols.append(c)
        return cols          # list of columns

    def R0(self):
        rows = []
        for C, U in zip(self.Cs, self.Us):
            for z in range(2):
                r = [0] * self.N
                for i, k in itertools.product(range(3), range(self.m)):
                    r[self.idx(i, z, k)] = C[k][i] % self.p
                for a in range(self.delta):
                    r[6 * self.m + a] = U[z][a] % self.p
                rows.append(r)
        return rows

    def col_param(self, x):
        """Matrix (N x (2m+delta)) mapping (B, q) to the column (x (x) B, q)."""
        n = 2 * self.m + self.delta
        M = [[0] * n for _ in range(self.N)]
        for i, b, k in itertools.product(range(3), range(2), range(self.m)):
            M[self.idx(i, b, k)][b * self.m + k] = x[i] % self.p
        for a in range(self.delta):
            M[6 * self.m + a][2 * self.m + a] = 1
        return M

    def row_param(self, y):
        """Matrix (N x (3m+delta)) mapping (C, pvec) to the row (y (x) C, pvec)."""
        n = 3 * self.m + self.delta
        M = [[0] * n for _ in range(self.N)]
        for i, b, k in itertools.product(range(3), range(2), range(self.m)):
            M[self.idx(i, b, k)][k * 3 + i] = y[b] % self.p
        for a in range(self.delta):
            M[6 * self.m + a][3 * self.m + a] = 1
        return M


def matvec(M, v, p=PB):
    return [sum(a * b for a, b in zip(row, v)) % p for row in M]


def projector_test(core, known=None):
    p, N, m = core.p, core.N, core.m
    L0c = core.L0()
    R0 = core.R0()
    n2 = 2 * core.ell
    RL = [[sum(R0[a][i] * L0c[b][i] for i in range(N)) % p for b in range(n2)] for a in range(n2)]
    ok = all(RL[a][b] == (1 if a == b else 0) for a in range(n2) for b in range(n2))
    print(f"  Kern {core.name}: m={m}, Delta_A={core.delta}, ell={core.ell}, N={N}; "
          f"R0 L0 = I_{n2}: {ok}")
    Ebasis = nullspace_p(R0, N, p)
    Fbasis = nullspace_p([[c[i] for c in L0c] for i in range(N)][0:0] or
                         [list(c) for c in L0c], N, p)  # rows d with d . col = 0
    print(f"  dim E = dim ker R0 = {len(Ebasis)}, dim F = dim ker L0^T = {len(Fbasis)}, "
          f"Soll {N - n2}")
    # projector P = I - L0 R0
    P = [[((1 if i == j else 0) - sum(L0c[a][i] * R0[a][j] for a in range(n2))) % p
          for j in range(N)] for i in range(N)]
    PP = [[sum(P[i][l] * P[l][j] for l in range(N)) % p for j in range(N)] for i in range(N)]
    rkP = rank_p(P, N, p)
    print(f"  P = I - L0 R0: P^2 = P: {PP == P}, Rang P = {rkP}, R0 P = 0: "
          f"{all(sum(R0[a][l] * P[l][j] for l in range(N)) % p == 0 for a in range(n2) for j in range(N))}, "
          f"P L0 = 0: {all(sum(P[i][l] * L0c[a][l] for l in range(N)) % p == 0 for a in range(n2) for i in range(N))}")
    # E_x and F_y
    Ex = {}
    for x in proj_points(3, p):
        M = core.col_param(x)
        cons = [[sum(R0[a][i] * M[i][j] for i in range(N)) % p for j in range(len(M[0]))] for a in range(n2)]
        ker = nullspace_p(cons, len(M[0]), p)
        Ex[tuple(x)] = [matvec(M, z, p) for z in ker]
    Fy = {}
    for y in proj_points(2, p):
        M = core.row_param(y)
        cons = [[sum(L0c[a][i] * M[i][j] for i in range(N)) % p for j in range(len(M[0]))] for a in range(n2)]
        ker = nullspace_p(cons, len(M[0]), p)
        Fy[tuple(y)] = [matvec(M, z, p) for z in ker]
    dx = {x: len(b) for x, b in Ex.items()}
    dy = {y: len(b) for y, b in Fy.items()}
    print(f"  E_x fuer alle {len(Ex)} Punkte x in P^2(F_{p}): dim E_x = " +
          " ".join(f"{''.join(map(str, x))}:{d}" for x, d in sorted(dx.items())))
    print(f"  Summe dim E_x = {sum(dx.values())}, Punkte mit E_x != 0: {sum(1 for d in dx.values() if d)}")
    print(f"  F_y fuer alle {len(Fy)} Punkte y in P^1(F_{p}): dim F_y = " +
          " ".join(f"{''.join(map(str, y))}:{d}" for y, d in sorted(dy.items())))
    A = rank_p([v for b in Ex.values() for v in b], N, p)
    B = rank_p([v for b in Fy.values() for v in b], N, p)
    print(f"  dim Summe E_x = {A} (von {len(Ebasis)}), dim Summe F_y = {B} (von {len(Fbasis)})")
    # H spanned by vec(e f), built directly
    t0 = time.time()
    H = Echelon(N * N, p)
    gens = 0
    for eb in Ex.values():
        for e in eb:
            for fb in Fy.values():
                for f in fb:
                    gens += 1
                    H.add([a * b % p for a in e for b in f])
    vecP = [P[i][j] for i in range(N) for j in range(N)]
    resid = H.reduce(vecP)
    inH = not any(resid)
    print(f"  H = Spann der vec(e f): {gens} Erzeuger, dim H = {H.rank()} "
          f"(Produkt der Summendimensionen {A * B}), Zeit {time.time() - t0:.0f} s")
    print(f"  vec(P) in H: {inH}")
    cert = None
    if not inH:
        # functional: a vector orthogonal to H with nonzero value on vec(P)
        rows = list(H.rows.values())
        ker = nullspace_p(rows, N * N, p)
        cert = next(l for l in ker if sum(a * b for a, b in zip(l, vecP)) % p)
        print(f"  Ausschlusszertifikat: Funktional mit {sum(1 for x in cert if x)} Eintraegen != 0")
    return dict(Ex=Ex, Fy=Fy, P=P, L0=L0c, R0=R0, inH=inH, E=Ebasis, F=Fbasis, A=A, B=B, cert=cert)


def pairing_table(rows, cols, n, p=PB):
    """Table d . c mod p for all rows d and columns c (packed integer products)."""
    B = 10                                  # 30 * 16 < 2^10: no carry between slots
    mask = (1 << B) - 1
    pc = [sum(x << (B * i) for i, x in enumerate(c)) for c in cols]
    out = []
    for d in rows:
        pd = sum(x << (B * (n - 1 - i)) for i, x in enumerate(d))
        sh = B * (n - 1)
        out.append([((x * pd) >> sh & mask) % p for x in pc])
    return out


def biorth_filter(core, res, known=None):
    """Further necessary condition for a completion by d = dim E rank-one terms.

    Columns: projective points c of the union of the E_x with nonzero physical
    part; rows: points d of the union of the F_y with nonzero physical part.
    In a biorthogonal basis (c_i, d_i) every d_i annihilates the d - 1 other
    columns, which are independent: d_i must annihilate a set of columns of
    rank d - 1, and must not annihilate all columns.  Dually for c_i.  Both
    filters are iterated; the c_i and d_i of any completion survive every
    round.  If the surviving columns or rows span less than d, no completion
    by d rank-one terms exists over F_p.
    """
    p, N, m = core.p, core.N, core.m
    phys = 6 * m
    cols = set()
    for x, b in res["Ex"].items():
        for c in (all_points_of_span(b, p) if b else ()):
            if any(c[:phys]):
                cols.add(c)
    rows = set()
    for y, b in res["Fy"].items():
        for d in (all_points_of_span(b, p) if b else ()):
            if any(d[:phys]):
                rows.add(d)
    cols, rows = sorted(cols), sorted(rows)
    dimE = len(res["E"])
    print(f"  Bedingung fuer Laenge {dimE}: Spalten (Punkte der E_x, physischer Anteil != 0): {len(cols)}, "
          f"Zeilen (Punkte der F_y, physischer Anteil != 0): {len(rows)}")
    it = 0
    while True:
        it += 1
        t0 = time.time()
        prod = pairing_table(rows, cols, N, p)
        rk_r = []
        for i in range(len(rows)):
            if not any(prod[i]):
                rk_r.append(-1)
                continue
            rk_r.append(rank_p([cols[j] for j in range(len(cols)) if not prod[i][j]], N, p, dimE - 1))
        rk_c = []
        for j in range(len(cols)):
            if not any(prod[i][j] for i in range(len(rows))):
                rk_c.append(-1)
                continue
            rk_c.append(rank_p([rows[i] for i in range(len(rows)) if not prod[i][j]], N, p, dimE - 1))
        keep_r = [i for i in range(len(rows)) if rk_r[i] >= dimE - 1]
        keep_c = [j for j in range(len(cols)) if rk_c[j] >= dimE - 1]
        hist_r = {}
        for v in rk_r:
            hist_r[v] = hist_r.get(v, 0) + 1
        hist_c = {}
        for v in rk_c:
            hist_c[v] = hist_c.get(v, 0) + 1
        print(f"  Filterrunde {it}: Rang der annullierten Spalten je Zeile (abgeschnitten bei {dimE - 1}; "
              f"-1 = Zeile annulliert alle Spalten): " +
              " ".join(f"{k}:{v}" for k, v in sorted(hist_r.items())))
        print(f"  Filterrunde {it}: Rang der annullierenden Zeilen je Spalte: " +
              " ".join(f"{k}:{v}" for k, v in sorted(hist_c.items())))
        nr, nc = [rows[i] for i in keep_r], [cols[j] for j in keep_c]
        sc, sr = rank_p(nc, N, p), rank_p(nr, N, p)
        print(f"  Filterrunde {it}: Zeilen {len(rows)} -> {len(nr)}, Spalten {len(cols)} -> {len(nc)}; "
              f"Spann Spalten {sc}, Spann Zeilen {sr} (Soll {dimE}), Zeit {time.time() - t0:.0f} s")
        done = len(nr) == len(rows) and len(nc) == len(cols)
        rows, cols = nr, nc
        if done or sc < dimE or sr < dimE:
            break
    if sc < dimE or sr < dimE:
        print(f"  Ergebnis: keine Ergaenzung durch {dimE} Rang-eins-Summanden ueber F_{p} "
              f"(ueberlebende Spalten spannen {sc} < {dimE} oder Zeilen {sr} < {dimE}).")
        for c in cols:
            print(f"    ueberlebende Spalte {''.join(map(str, c))}")
        for d in rows:
            print(f"    ueberlebende Zeile  {''.join(map(str, d))}")
    else:
        print(f"  Ergebnis: Filter stabil, Spann {sc}/{sr}; die Bedingung schliesst nichts aus.")
    if known:
        kc, kr = known
        sc_, sr_ = set(cols), set(rows)
        print(f"  bekannte Ergaenzung: Spalten ueberleben {sum(1 for c in kc if c in sc_)}/{len(kc)}, "
              f"Zeilen ueberleben {sum(1 for d in kr if d in sr_)}/{len(kr)}")
        G = [[sum(a * b for a, b in zip(d, c)) % p for c in kc] for d in kr]
        diag = all(G[i][i] for i in range(len(kc)))
        off = all(G[i][j] == 0 for i in range(len(kc)) for j in range(len(kc)) if i != j)
        print(f"  bekannte Ergaenzung biorthogonal (d_i c_j = 0 fuer i != j, d_i c_i != 0): {diag and off}")
    return cols, rows


def normalize_p(v, p=PB):
    lead = next(x for x in v if x % p)
    inv = pow(lead, -1, p)
    return tuple(x * inv % p for x in v)


def hk5_core():
    S = load_json("verfahren/3x2x5-r25-hk71.json")
    As, Bs, Cs, Us, Vs = [], [], [], [], []
    known_c, known_r = [], []
    core_tmp = Core("tmp", 5, 0, [], [], [], [], [], PB)
    for u, v, w in S.prods:
        if rank_int(u) == 2:
            As.append([[x % PB for x in r] for r in u])
            Bs.append([[x % PB for x in r] for r in v])
            Cs.append([[w[i][k] % PB for i in range(3)] for k in range(5)])
            Us.append([[], []])
            Vs.append([])
    core = Core("HK5 mod 5", 5, 0, As, Bs, Cs, Us, Vs, PB)
    for u, v, w in S.prods:
        if rank_int(u) == 1:
            j = next(j for j in range(2) if any(u[i][j] for i in range(3)))
            x = [u[i][j] for i in range(3)]
            l = next(i for i in range(3) if x[i])
            y = [Fr(u[l][jj], x[l]) for jj in range(2)]
            assert all(Fr(u[i][jj]) == x[i] * y[jj] for i in range(3) for jj in range(2))
            y = [int(t.numerator * pow(t.denominator, -1, PB)) % PB for t in y]
            c = [0] * core.N
            r = [0] * core.N
            for i, b, k in itertools.product(range(3), range(2), range(5)):
                c[core.idx(i, b, k)] = x[i] * v[b][k] % PB
                r[core.idx(i, b, k)] = y[b] * w[i][k] % PB
            known_c.append(normalize_p(c))
            known_r.append(normalize_p(r))
    return core, (known_c, known_r)


def f5_core():
    sys.path.insert(0, str(ROOT / "erkundung" / "abflachung-bloecke" / "allgemein"))
    import suche_delta1 as sd
    core, _ = sd.sample_best(
        "m4_F5_alle_rkB2 (rk1B=0)", 4, 5,
        lambda s: sd.build_m4_all_rk2_family(5, seed=s * 29 + 101, t_param=2, s_param=2),
        n_seeds=20,
    )
    As, Bs, Cs, Us, Vs = core
    return Core("m=4 F_5 alle-rkB2", 4, 1, As, Bs, Cs, Us, Vs, PB)


def print_core(core):
    for t in range(core.ell):
        print(f"    t={t + 1}: A={core.As[t]} B={core.Bs[t]} C={core.Cs[t]} U={core.Us[t]} V={core.Vs[t]}")


def part_b():
    print("\n=== Teil B: Projektortest der gemeinsamen Ergaenzung ueber F_5")
    print(" Kern aus suche_delta1.py (sample_best, Seeds s*29+101, t=s=2), Ausgabe des Quellskripts:")
    core = f5_core()
    print_core(core)
    res = projector_test(core)
    biorth_filter(core, res)
    print("\n Positivkontrolle: HK5 modulo 5 (Delta_A = 0, Kern = die fuenf Omega-Summanden)")
    hk, known = hk5_core()
    resh = projector_test(hk)
    biorth_filter(hk, resh, known)


# ---------------------------------------------------------------------------
# mode U: the regrouped B-groups of the printed best cases (section 5 of the report)
# ---------------------------------------------------------------------------

GROUPS_U = [
    ("verfahren/3x2x5-r25-hk71.json", [[3, 11, 12], [9, 23, 25], [1, 24, 25]]),
    ("verfahren/3x2x6-r30-hk71.json", [[3, 7, 8], [5, 13, 15]]),
    ("verfahren/3x2x7-r35-hk71.json", [[4, 16, 17], [14, 34, 35], [10, 27, 28]]),
    ("verfahren/3x2x8-r40-hk71.json", [[4, 17, 18], [16, 38, 40], [12, 32, 34]]),
    ("versuche/s4-spurB-r4/daten/3x2x5-r25-s422e.json", [[14, 18, 22]]),
]


def part_u():
    print("=== Modus U: u-Raenge und Eingabetraeger der B-Gruppen aus den besten Faellen")
    for rel, groups in GROUPS_U:
        S = load_json(rel)
        for G in groups:
            us = [[x for row in S.prods[t - 1][0] for x in row] for t in G]
            rk = [rank_int(S.prods[t - 1][0]) for t in G]
            Vs = [rr(S.prods[t - 1][1]) for t in G]
            om = [i for i, r in enumerate(rk) if r == 2]
            inside = None
            if len(om) == 1:
                P = Vs[om[0]]
                inside = all(rank_int(list(P) + list(Vs[i])) == len(P) for i in range(3) if i != om[0])
            print(f"  {S.name} {G}: rk u_t = {rk}, rk{{u}} = {rank_int(us)}, "
                  f"V_t = {[fmt_space(v) for v in Vs]}, Y-Linien in V des Omega-Summanden: {inside}")


if __name__ == "__main__":
    if not ARGS or "A" in ARGS:
        part_a()
    if not ARGS or "B" in ARGS:
        part_b()
    if "U" in ARGS:
        part_u()
