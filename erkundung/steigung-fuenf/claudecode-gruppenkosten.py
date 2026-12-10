"""Groups of rank-one terms by their A factor and their least incidence sum.

Outside the stages, unchecked, no status.

Call from the repository root:
    python3 -I -B erkundung/steigung-fuenf/claudecode-gruppenkosten.py          # summary
    python3 -I -B erkundung/steigung-fuenf/claudecode-gruppenkosten.py --voll   # plus every group
    python3 -I -B erkundung/steigung-fuenf/claudecode-gruppenkosten.py --kontrolle   # plus a search check

Task: erkundung/steigung-fuenf/auftrag-claudecode-gruppenkosten.md.

Data: every scheme of erkundung/steigung-fuenf/claudecode-hk-inzidenzen.py (that is,
every scheme of erkundung/claudecode-traeger-deltaA0.py plus the three "-b2"
variants), loaded through that module, plus the counterexample of
erkundung/steigung-fuenf/chatgpt-inzidenzlemma.md section 1.4 (two hk3 copies,
one mixed pair) and a three-copy version of it.

Conventions as in claudecode-hk-inzidenzen.py: A_t (3x2), B_t (2xm), C_t (mx3),
Omega = terms with rk A = 2, M_{s,u} = B_u C_s A_u for a rank-one term s and u in Omega.

Group G: rank-one terms whose A factors agree up to a scalar.  Write A_s = a_s A_G and
absorb a_s into B_s.  The group contributes A_G (x) sum_{s in G} B_s (x) C_s.  If the
B_s and the C_s of G are linearly independent, every way to write this 2-tensor with
|G| terms is a basis change: C'_j = sum_s L[s][j] C_s, B'_j = sum_s Linv[j][s] B_s.
Cost of c = sum_s lam_s C_s: number of u in Omega with sum_s lam_s M_{s,u} != 0.
K_u = kernel of lam -> sum_s lam_s M_{s,u}.

Least cost of a basis of a subspace Z (lambda coordinates): with the relevant kernel
indices R (those u with Z not inside K_u), n = |R|, L_S = Z cap (cap_{u in S} K_u) and
V_k = sum_{|S| >= n-k} L_S, every basis has at most dim V_k vectors of cost <= k, and
the greedy basis reaches dim V_k for every k.  Hence
    least cost = sum_{k=0}^{n-1} (dim Z - dim V_k),
exact over Q, and the same over every extension field of Q (dimensions of sums and
intersections of subspaces defined over Q do not change).

Rank-one constraint (B'_j of rank one): the rank-one points of W_B = span{B_s} are
computed (all B_s rank one with independent rows b_s: the classes of equal column u_s;
|G| = 2 with a rank-two B_s: common zeros of the 2x2 minors as binary quadratic forms).
If W_B is the direct sum of linear subspaces W_c made of rank-one matrices and contains
no other rank-one matrix, the rank-one bases are the unions of bases of the W_c, and the
dual C' bases are the unions of bases of Z_c = Ann(sum_{c' != c} W_c').  Least cost with
rank-one B' is then the sum over c of the least cost of Z_c.

Every least basis is built explicitly; the whole scheme with every group replaced is
checked against the Brent equations and its incidence sum is recomputed through
claudecode-hk-inzidenzen.py.

Only the standard library is used.  All arithmetic is exact (fractions.Fraction).
"""
import contextlib
import importlib.util
import io
import sys
import time
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
FULL = "--voll" in sys.argv[1:]

_spec = importlib.util.spec_from_file_location("hkinz", HERE / "claudecode-hk-inzidenzen.py")
H = importlib.util.module_from_spec(_spec)
_argv = sys.argv
sys.argv = [_argv[0]]
_spec.loader.exec_module(H)
sys.argv = _argv
T = H.T

rref, rank, null, span_basis, cap, mm, tp, flat, prim = (
    H.rref, H.rank, H.null, H.span_basis, H.cap, H.mm, H.tp, H.flat, H.prim)


def dim(rows, n):
    return rank(rows, n) if rows else 0


def inverse(M):
    n = len(M)
    aug = [list(map(Fr, M[i])) + [Fr(int(i == j)) for j in range(n)] for i in range(n)]
    R, piv = rref(aug, 2 * n)
    assert piv[:n] == list(range(n)), "singular"
    return [row[n:] for row in R]


# ---------------------------------------------------------------------------
# least cost of a basis of a subspace Z of K^g
# ---------------------------------------------------------------------------


def least_cost(Z, ker, g):
    """Z: row basis of a subspace of K^g.  ker: dict u -> row basis of K_u (in K^g).

    Returns (least cost, greedy basis, costs of its vectors, dims of V_k, relevant u)."""
    d = len(Z)
    if d == 0:
        return 0, [], [], [], [], True
    rel = [u for u in sorted(ker) if dim(cap(g, Z, ker[u]), g) < d]
    n = len(rel)
    L = {(): span_basis(Z, g)}
    # all subsets S of rel with L_S != 0, by depth-first extension
    stack = [()]
    while stack:
        S = stack.pop()
        start = rel.index(S[-1]) + 1 if S else 0
        for i in range(start, n):
            S2 = S + (rel[i],)
            B = cap(g, L[S], ker[rel[i]])
            if B:
                L[S2] = span_basis(B, g)
                stack.append(S2)
    dims = []
    for k in range(n + 1):
        rows = [v for S, B in L.items() if len(S) >= n - k for v in B]
        dims.append(dim(rows, g))
    assert dims[-1] == d
    least = sum(d - dims[k] for k in range(n))
    basis = []
    for k in range(n + 1):
        for S in sorted((S for S in L if len(S) == n - k), key=lambda S: [rel.index(u) for u in S]):
            for v in L[S]:
                if dim(basis + [v], g) > len(basis):
                    basis.append(v)
    assert len(basis) == d
    costs = [cost(v, ker, g) for v in basis]
    assert sum(costs) == least, (costs, least)
    # unique up to scalars and order: at every level k, the L_S with |S| = n-k outside
    # V_{k-1} are lines, and exactly dim V_k - dim V_{k-1} of them
    unique = True
    prev = []
    for k in range(n + 1):
        dprev = dims[k - 1] if k else 0
        lines = set()
        for S, B in L.items():
            if len(S) != n - k or dim(prev + B, g) == dprev:
                continue
            if len(B) >= 2:
                unique = False
            lines.add(prim(B[0]))
        if len(lines) != dims[k] - dprev:
            unique = False
        prev = prev + [v for S, B in L.items() if len(S) == n - k for v in B]
    return least, basis, costs, dims, rel, unique


def cost(v, ker, g):
    return sum(1 for u in ker if dim(ker[u] + [v], g) > dim(ker[u], g))


# ---------------------------------------------------------------------------
# rank-one points of W_B
# ---------------------------------------------------------------------------


def tensor(pairs):
    acc = Counter()
    for Bm, Cm in pairs:
        for p, x in enumerate(flat(Bm)):
            if x:
                for q, y in enumerate(flat(Cm)):
                    if y:
                        acc[p, q] += x * y
    return {k: v for k, v in acc.items() if v}


def rank_one_classes(Bs, m):
    """Bs: list of g matrices 2 x m.  Returns (kind, classes) with classes a list of row
    bases (in mu coordinates, K^g) of linear subspaces W_c made of rank-one matrices whose
    direct sum is K^g and outside of which W_B has no rank-one matrix; or classes = None."""
    g = len(Bs)
    rks = [rank(B, m) for B in Bs]
    if all(r == 1 for r in rks):
        us, bs = [], []
        for B in Bs:
            row = next(j for j in range(2) if any(B[j]))
            bv = list(B[row])
            piv = next(l for l in range(m) if bv[l])
            us.append(prim([B[j][piv] / bv[piv] for j in range(2)]))
            bs.append(bv)
        if rank(bs, m) == g:
            cls = {}
            for s, u in enumerate(us):
                cls.setdefault(u, []).append(s)
            return "Spalten", [[[Fr(int(i == s)) for i in range(g)] for s in mem] for mem in cls.values()]
    if g == 2:
        # minors of mu1 B1 + mu2 B2 as binary quadratic forms (coefficients of mu1^2, mu1 mu2, mu2^2)
        B1, B2 = Bs
        forms = []
        for a, b in combinations(range(m), 2):
            p11 = B1[0][a] * B1[1][b] - B1[0][b] * B1[1][a]
            p22 = B2[0][a] * B2[1][b] - B2[0][b] * B2[1][a]
            p12 = (B1[0][a] * B2[1][b] + B2[0][a] * B1[1][b] - B1[0][b] * B2[1][a] - B2[0][b] * B1[1][a])
            if p11 or p12 or p22:
                forms.append((p11, p12, p22))
        if not forms:
            return "ganz", [[[Fr(1), Fr(0)], [Fr(0), Fr(1)]]]
        al, be, ga = forms[0]
        cand = []
        if al == 0:
            cand.append((Fr(1), Fr(0)))  # form = mu2 (be mu1 + ga mu2)
            if be:
                cand.append((-ga / be, Fr(1)))
        else:
            disc = be * be - 4 * al * ga
            if disc >= 0:
                num, den = disc.numerator, disc.denominator
                if isqrt(num) ** 2 == num and isqrt(den) ** 2 == den:
                    sq = Fr(isqrt(num), isqrt(den))
                    cand += [((-be + sq) / (2 * al), Fr(1)), ((-be - sq) / (2 * al), Fr(1))]
        pts = []
        for p in cand:
            if all(f[0] * p[0] ** 2 + f[1] * p[0] * p[1] + f[2] * p[1] ** 2 == 0 for f in forms):
                if prim(list(p)) not in [prim(list(q)) for q in pts]:
                    pts.append(p)
        if len(pts) == 2:
            return "zwei Punkte", [[list(p)] for p in pts]
        return f"{len(pts)} rationale Punkte", None
    return "nicht behandelt", None


# ---------------------------------------------------------------------------
# groups of one scheme
# ---------------------------------------------------------------------------


def scale(A, Aref):
    i, j = next((i, j) for i in range(3) for j in range(2) if Aref[i][j])
    a = A[i][j] / Aref[i][j]
    assert all(A[p][q] == a * Aref[p][q] for p in range(3) for q in range(2))
    return a


class Group:
    def __init__(self, D, mem):
        self.D = D
        self.mem = mem
        g = self.g = len(mem)
        m = D.m
        self.Aref = D.A[mem[0]]
        self.B = []
        for s in mem:
            a = scale(D.A[s], self.Aref)
            self.B.append([[a * z for z in r] for r in D.B[s]])
        self.C = [D.C[s] for s in mem]
        self.indepB = rank([flat(B) for B in self.B], 2 * m) == g
        self.indepC = rank([flat(C) for C in self.C], 3 * m) == g
        # K_u in lambda coordinates
        self.ker = {}
        for u in D.Om:
            rows = [[flat(D.M[s, u])[j] for s in mem] for j in range(4)]
            self.ker[u] = null(rows, g)
        I = [[Fr(int(i == j)) for j in range(g)] for i in range(g)]
        self.existing = [cost(I[i], self.ker, g) for i in range(g)]
        (self.free_min, self.free_basis, self.free_costs, self.free_dims, self.rel,
         self.free_unique) = least_cost(I, self.ker, g)
        self.kind, self.classes = rank_one_classes(self.B, m)
        if self.classes is None:
            self.r1_min = self.r1_basis = self.r1_costs = self.r1_unique = None
        else:
            self.r1_min, self.r1_basis, self.r1_costs, self.r1_unique = 0, [], [], True
            for c, Wc in enumerate(self.classes):
                others = [v for c2, W in enumerate(self.classes) if c2 != c for v in W]
                Zc = null(others, g) if others else I
                assert len(Zc) == len(Wc)
                lc, b, cs, _, _, un = least_cost(Zc, self.ker, g)
                self.r1_unique = self.r1_unique and un
                self.r1_min += lc
                self.r1_basis += b
                self.r1_costs += cs

    def new_terms(self, basis):
        """Terms A_G (x) B'_j (x) C'_j for the C' basis given by lambda vectors (rows)."""
        g, m = self.g, self.D.m
        Lm = tp(basis)  # g x g, column j = lambda_j
        P = inverse(Lm)
        out = []
        for j in range(g):
            Bj = [[sum(P[j][s] * self.B[s][a][l] for s in range(g)) for l in range(m)] for a in range(2)]
            Cj = [[sum(Lm[s][j] * self.C[s][l][a] for s in range(g)) for a in range(3)] for l in range(m)]
            out.append((self.Aref, Bj, Cj))
        # tensor identity of the group: sum_j B'_j (x) C'_j = sum_s B_s (x) C_s
        assert tensor([(Bj, Cj) for _, Bj, Cj in out]) == tensor(list(zip(self.B, self.C)))
        return out

    def p1_signature(self):
        """|G| = 2: (number of u with K_u = 0, multiplicities of the points K_u, of the two existing points)."""
        if self.g != 2:
            return None
        zero = 0
        pts = Counter()
        for u in self.rel:
            K = self.ker[u]
            if not K:
                zero += 1
            else:
                pts[prim(K[0])] += 1
        ex = tuple(pts.get(prim([Fr(int(i == j)) for j in range(2)]), 0) for i in range(2))
        return zero, tuple(sorted(pts.values(), reverse=True)), ex


def groups_of(D):
    g = {}
    for s in D.Y:
        g.setdefault(prim(flat(D.A[s])), []).append(s)
    return [Group(D, mem) for mem in g.values()]


def rebuild(S, D, groups, which):
    """Scheme with every group replaced by its least basis (which = 'free' or 'r1')."""
    repl = {}
    for G in groups:
        basis = G.free_basis if which == "free" else G.r1_basis
        if basis is None:
            return None
        for s, (A, B, C) in zip(G.mem, G.new_terms(basis)):
            repl[s] = (A, B, tp(C))
    prods = []
    for q, P in enumerate(S.P):
        prods.append(repl.get(q, P))
    return T.Scheme(S.name + "-" + which, S.m, prods, f"{S.name}, Gruppen ersetzt ({which})")


# ---------------------------------------------------------------------------
# ChatGPT's counterexample (chatgpt-inzidenzlemma.md section 1.4)
# ---------------------------------------------------------------------------


def mixed_copies(k):
    """k copies of hk3; a term with |I_M| = 2 of copy 1 is mixed with its copies:
    (A,B_1,C_1),...,(A,B_k,C_k) -> (A,B_1,C_1+...+C_k), (A,B_j-B_1,C_j) for j >= 2."""
    hk3 = [S for S in base_schemes() if S.name == "hk3"][0]
    Dh = H.Data(hk3)
    _, _, IM = Dh.incidences()
    s = next(s for s in Dh.Y if len(IM[s]) == 2)
    tot = T.direct_sum([hk3] * k, "hk3" + "+hk3" * (k - 1))
    r0 = hk3.r
    idx = [s + j * r0 for j in range(k)]
    P = list(tot.P)
    A = P[idx[0]][0]
    for j in idx:
        assert P[j][0] == A
    B = [[list(r) for r in P[j][1]] for j in idx]
    W = [[list(r) for r in P[j][2]] for j in idx]  # w = C^T
    Wsum = [[sum(W[j][a][l] for j in range(k)) for l in range(tot.m)] for a in range(3)]
    P[idx[0]] = (A, B[0], Wsum)
    for j in range(1, k):
        P[idx[j]] = (A, [[x - y for x, y in zip(r1, r0_)] for r1, r0_ in zip(B[j], B[0])], W[j])
    name = "chatgpt-" + str(k) + "x-hk3"
    S = T.Scheme(name, tot.m, P, f"{k} Kopien hk3, Produkt {s + 1} gemischt")
    S.marked = idx[0]
    S.base = tot
    return S


_BASE = None


def base_schemes():
    global _BASE
    if _BASE is None:
        with contextlib.redirect_stdout(io.StringIO()):
            _BASE = H.schemes()
    return _BASE


# ---------------------------------------------------------------------------
# step 5: groups with equal B or equal C
# ---------------------------------------------------------------------------


def step5(D, IM):
    out = Counter()
    lower = 0
    for side in ("B", "C"):
        grp = {}
        for s in D.Y:
            F = D.B[s] if side == "B" else D.C[s]
            grp.setdefault(prim(flat(F)), []).append(s)
        for mem in grp.values():
            if len(mem) < 2:
                continue
            xs = {prim(D.x[s]) for s in mem}
            ys = {prim(D.y[s]) for s in mem}
            comb = len(xs) == 1 or len(ys) == 1
            out[f"{side}-Gruppe|G|={len(mem)}{' kombinierbar' if comb else ''}"] += 1
            if side == "B" and comb:
                # basis change of the C factors (A dual, stays rank one): least cost of span C
                g = len(mem)
                ker = {u: null([[flat(D.M[s, u])[j] for s in mem] for j in range(4)], g) for u in D.Om}
                I = [[Fr(int(i == j)) for j in range(g)] for i in range(g)]
                lc = least_cost(I, ker, g)[0]
                ex = sum(len(IM[s]) for s in mem)
                lower += ex - lc
    return out, lower


# ---------------------------------------------------------------------------
# output
# ---------------------------------------------------------------------------


def cls(D, S):
    if getattr(S, "base", None) is not None:
        return "ChatGPT-Beispiel"
    if D.dA > 0:
        return "D+"
    if any(D.rkB[s] == 2 for s in D.Y):
        return "b2"
    return "D0opt" if S.r == 5 * S.m else "D0sub"


def partners(D):
    lines = {}
    for s in D.Y:
        lines.setdefault(tuple(map(tuple, D.rowB[s])), []).append(s)
    p = {}
    for mem in lines.values():
        if len(mem) == 2:
            p[mem[0]], p[mem[1]] = mem[1], mem[0]
    return p


def run(S, collect):
    tot, bad = T.brent(S)
    D = H.Data(S)
    k = cls(D, S)
    _, _, IM = D.incidences()
    groups = groups_of(D)
    sizes = Counter(G.g for G in groups)
    ex = sum(len(IM[s]) for s in D.Y)
    ex_g = sum(sum(G.existing) for G in groups)
    assert ex == ex_g
    fmin = sum(G.free_min for G in groups)
    r1ok = all(G.r1_min is not None for G in groups)
    rmin = sum(G.r1_min for G in groups) if r1ok else None
    l = len(D.Om)
    ny = len(D.Y)
    print(f"=== {S.name}  Klasse {k}  m={S.m} r={S.r} l={l} |Y|={ny}  Delta_A={D.dA} Delta_B={D.dB}  "
          f"Brent verletzt {bad} von {tot}")
    print("  Schritt 1: Gruppengroessen " + " ".join(f"{a}:{b}" for a, b in sorted(sizes.items())) +
          "   B und C je Gruppe unabhaengig: " +
          f"{sum(G.indepB and G.indepC for G in groups)} von {len(groups)}")
    kinds = Counter((G.g, G.kind, len(G.classes) if G.classes else 0) for G in groups if G.g > 1)
    print("    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): " +
          "  ".join(f"{a}|{b}|{c}:{v}" for (a, b, c), v in sorted(kinds.items())))
    if k in ("D0opt", "b2", "ChatGPT-Beispiel"):
        p = partners(D)
        gid = {s: i for i, G in enumerate(groups) for s in G.mem}
        rel = Counter()
        for G in groups:
            if any(s not in p for s in G.mem):
                rel["ohne Partner"] += 1
                continue
            pg = {gid[p[s]] for s in G.mem}
            same_group = gid[p[G.mem[0]]] == gid[G.mem[0]]
            whole = len(pg) == 1 and len(groups[pg.pop()].mem) == G.g
            ncl = len(G.classes) if G.classes else 0
            rel[f"|G|={G.g}, {ncl} Spaltenklasse{'n' if ncl != 1 else ''}: Partner "
                f"{'bilden genau eine Gruppe' if whole else 'verteilt'}{', Partner in G' if same_group else ''}"] += 1
        print("    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: " +
              "  ".join(f"{a}:{b}" for a, b in sorted(rel.items())))
    sig = Counter(G.p1_signature() for G in groups if G.g == 2)
    if sig:
        print("  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, "
              "Vielfachheiten der beiden vorhandenen Punkte): " +
              "  ".join(f"{a};{b};{c}:{v}" for (a, b, c), v in sorted(sig.items())))
    cmp_ = Counter()
    for G in groups:
        e = sum(G.existing)
        cmp_[(G.g, e, G.free_min, G.r1_min)] += 1
    big = [G for G in groups if G.g > 1]
    disj = sum(1 for G in big if all(not (IM[a] & IM[b]) for a, b in combinations(G.mem, 2)))
    zero = sum(1 for G in big if any(not IM[s] for s in G.mem))
    print(f"    I_M der Glieder paarweise disjunkt: {disj} von {len(big)} Gruppen mit |G| >= 2; "
          f"Gruppen mit einem Glied |I_M| = 0: {zero}")
    print(f"    Gruppen mit |G| >= 2: {len(big)}; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung "
          f"{sum(G.free_unique for G in big)}, mit Rang-eins-B' {sum(bool(G.r1_unique) for G in big)}; "
          f"vorhandene Basis ist eine kleinste: {sum(sum(G.existing) == G.r1_min for G in big)}")
    print("    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): " +
          "  ".join(f"{a},{b},{c},{d}:{v}" for (a, b, c, d), v in sorted(cmp_.items(), key=str)))
    if FULL or getattr(S, "marked", None) is not None or k == "b2":
        for G in groups:
            if G.g == 1 and not FULL and not (getattr(S, "marked", None) in G.mem):
                continue
            print(f"      G={[s + 1 for s in G.mem]} vorhanden {G.existing} kleinste {G.free_min} "
                  f"(Kosten {G.free_costs}) mit Rang-eins-B' {G.r1_min} (Kosten {G.r1_costs}) "
                  f"eindeutig {G.free_unique}/{G.r1_unique} W_B: {G.kind}; relevante u {[u + 1 for u in G.rel]}; dim V_k {G.free_dims}")
    # rebuild and check
    checks = {}
    lower_after = None
    for which in ("free", "r1"):
        S2 = rebuild(S, D, groups, which)
        if S2 is None:
            checks[which] = None
            continue
        t2, b2 = T.brent(S2)
        D2 = H.Data(S2)
        _, _, IM2 = D2.incidences()
        checks[which] = (b2, D2.dA, D2.dB, sum(len(IM2[s]) for s in D2.Y),
                         sum(1 for s in D2.Y if D2.rkB[s] == 2))
        if which == "r1":
            lower_after = step5(D2, IM2)[1]
    for which, lab in (("free", "kleinste Basis ohne Nebenbedingung"), ("r1", "kleinste Basis mit Rang-eins-B'")):
        c = checks[which]
        if c is None:
            print(f"    {lab}: nicht gebaut")
        else:
            print(f"    {lab}, neu gebaut: Brent verletzt {c[0]}, Delta_A={c[1]}, Delta_B={c[2]}, "
                  f"Inzidenzsumme neu gezaehlt {c[3]}, Rang-zwei-B' {c[4]}")
    print(f"  Schritt 3: Inzidenzsumme vorhanden {ex}, kleinste {fmin}, kleinste mit Rang-eins-B' {rmin}; "
          f"6l = {6 * l}; |Y| = {ny}; Mittelwert kleinste/|Y| = {Fr(rmin if rmin is not None else fmin, ny) if ny else '-'}"
          f" (3/2 = {Fr(3, 2)})")
    s5, lower = step5(D, IM)
    print("  Schritt 5: " + ("  ".join(f"{a}:{b}" for a, b in sorted(s5.items())) or "keine Gruppen mit gleichem B oder C") +
          f"; Senkung durch kombinierbare B-Gruppen: {lower}, nach Ersetzen der A-Gruppen durch ihre "
          f"kleinste Basis mit Rang-eins-B': {lower_after}")
    print()
    collect.append(dict(name=S.name, k=k, m=S.m, l=l, r=S.r, ny=ny, sizes=sizes, ex=ex, fmin=fmin, rmin=rmin,
                        nbig=len(big), disj=disj, zero=zero, ufree=sum(G.free_unique for G in big), ur1=sum(bool(G.r1_unique) for G in big),
                        checks=checks, bad=bad, s5=s5, lower=lower))


def main():
    t0 = time.time()
    collect = []
    order = base_schemes() + [mixed_copies(2), mixed_copies(3)]
    for S in order:
        if getattr(S, "base", None) is not None:
            Db = H.Data(S.base)
            _, _, IMb = Db.incidences()
            D = H.Data(S)
            _, _, IM = D.incidences()
            print(f"# {S.name}: Ausgangssumme {S.base.name}: Inzidenzsumme {sum(len(IMb[s]) for s in Db.Y)}; "
                  f"markierter Term {S.marked + 1}: |I_M| = {len(IM[S.marked])}, "
                  f"|I_B| = {len(D.incidences()[1][S.marked])}")
        run(S, collect)
    print("=== Uebersicht: Name | Klasse | m | l | r | |Y| | Gruppengroessen | vorhanden | kleinste | "
          "kleinste mit Rang-eins-B' | 6l | Mittelwert | Brent (frei/Rang eins) verletzt | "
          "Gruppen >= 2 (eindeutig frei/Rang eins)")
    for c in collect:
        rm = c["rmin"] if c["rmin"] is not None else c["fmin"]
        mean = Fr(rm, c["ny"]) if c["ny"] else "-"
        ch = "/".join("-" if c["checks"][w] is None else str(c["checks"][w][0]) for w in ("free", "r1"))
        print(f"  {c['name']} | {c['k']} | {c['m']} | {c['l']} | {c['r']} | {c['ny']} | "
              + " ".join(f"{a}:{b}" for a, b in sorted(c["sizes"].items()))
              + f" | {c['ex']} | {c['fmin']} | {c['rmin']} | {6 * c['l']} | {mean} | {ch} | "
              f"{c['nbig']} ({c['ufree']}/{c['ur1']})")
    print("=== Summen je Klasse: Verfahren | Gruppen >= 2 | I_M disjunkt | eindeutig (frei/Rang eins) | "
          "vorhanden = kleinste | kleinste = 6l")
    agg = {}
    for c in collect:
        a = agg.setdefault(c["k"], Counter())
        a["Verfahren"] += 1
        for key in ("nbig", "disj", "ufree", "ur1"):
            a[key] += c[key]
        a["vorhanden=kleinste"] += c["ex"] == c["rmin"]
        a["kleinste=6l"] += c["rmin"] == 6 * c["l"]
    for key, a in agg.items():
        print(f"  {key} | {a['Verfahren']} | {a['nbig']} | {a['disj']} | {a['ufree']}/{a['ur1']} | "
              f"{a['vorhanden=kleinste']} | {a['kleinste=6l']}")
    if "--kontrolle" in sys.argv[1:]:
        kontrolle()
    print(f"Laufzeit: {time.time() - t0:.1f} s")


def kontrolle():
    """Independent check of the least cost: search over bases of small integer vectors
    (entries in [-2, 2] for |G| = 2, [-1, 1] for |G| = 3).  The search can only give an
    upper bound; it must never go below the exact value."""
    from itertools import product
    same = higher = lower = 0
    for S in base_schemes() + [mixed_copies(2)]:
        D = H.Data(S)
        for G in groups_of(D):
            g = G.g
            if g not in (2, 3):
                continue
            box = range(-2, 3) if g == 2 else range(-1, 2)
            cand = [[Fr(x) for x in v] for v in product(box, repeat=g) if any(v)]
            cst = {tuple(v): cost(v, G.ker, g) for v in cand}
            best = min(sum(cst[tuple(v)] for v in combo) for combo in combinations(cand, g)
                       if rank([list(v) for v in combo], g) == g)
            if best == G.free_min:
                same += 1
            elif best > G.free_min:
                higher += 1
                print(f"  Kontrolle {S.name} G={[s + 1 for s in G.mem]}: Suche {best}, exakt {G.free_min}")
            else:
                lower += 1
                print(f"  Kontrolle {S.name} G={[s + 1 for s in G.mem]}: Suche {best} UNTER exakt {G.free_min}")
    print(f"=== Kontrolle durch Suche: gleich {same}, Suche hoeher {higher}, Suche niedriger {lower}")


if __name__ == "__main__":
    main()
