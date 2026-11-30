#!/usr/bin/env python3
"""Generator for verfahren/3x2x8-r40-hk71.json (task S12-03).

Band construction after Hopcroft and Kerr (1971) for <3,2,m> with m = 8,
written from scratch in the same way as the existing *-hk71 files:

1. Extend the 3x2 matrix A to A' = M*A with m rows, where every cyclic
   window of three consecutive rows of M has determinant +1 or -1.
2. Pair row r of A' (x_r = (a_r, b_r)) with column r of B (y_r = (c_r, d_r)).
3. Each row r computes x_r . y_r with 2 products (diagonal methods 1, 2, 3).
4. Each cyclic neighbour pair (r, r+1) gets 3 more products, so that the
   7 products of the pair span x_r . y_{r+1} and x_{r+1} . y_r.  These 3
   products are found by exhaustive search over linear forms with
   coefficients -1, 0, 1 in local coordinates.
5. Column l of C = A*y_l follows from x_{l-1}.y_l, x_l.y_l, x_{l+1}.y_l by
   inverting the window of M.  Instead of writing this out, w is obtained
   by exact Gaussian elimination over Q (fractions.Fraction) from the
   bilinear forms of all products.

Total: 2m + 3m = 5m = 40 products for m = 8, which is the Hopcroft-Kerr
number ceil((3*3*m + m)/2) = 40.

Only the Python standard library is used.  Usage:

    python3 lean/prosa/s12_03_erzeuger.py verfahren/3x2x8-r40-hk71.json
"""

import itertools
import json
import sys
from fractions import Fraction

N, K, MM = 3, 2, 8
P = 1_000_000_007  # modulus for the fast search only; final w is exact over Q


def det3(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def find_extension(m):
    """Rows of M: start with e0, e1, e2; every cyclic 3-window has det +-1."""
    vecs = [v for v in itertools.product((-1, 0, 1), repeat=3) if any(v)]
    vecs.sort(key=lambda v: (sum(map(abs, v)), [-x for x in v]))
    start = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]

    def ok_window(a, b, c):
        return abs(det3(a, b, c)) == 1

    def dfs(rows):
        if len(rows) == m:
            if (ok_window(rows[-2], rows[-1], rows[0])
                    and ok_window(rows[-1], rows[0], rows[1])):
                return rows
            return None
        for v in vecs:
            if ok_window(rows[-2], rows[-1], v):
                res = dfs(rows + [v])
                if res:
                    return res
        return None

    return dfs(start)


# ---- local bilinear forms in coordinates (a_r, b_r, a_s, b_s) x (c_r, d_r, c_s, d_s)

def outer(al, be):
    return tuple(al[i] * be[j] for i in range(4) for j in range(4))


def diag_local(method, first):
    """Two products of a diagonal method for the row at local slot 0 or 1.

    Returns list of (alpha, beta, sign) in local coordinates."""
    o = 0 if first else 2

    def e(i):
        v = [0, 0, 0, 0]
        v[i] = 1
        return v

    a, b, c, d = e(o), e(o + 1), e(o), e(o + 1)
    add = lambda x, y: [p + q for p, q in zip(x, y)]
    sub = lambda x, y: [p - q for p, q in zip(x, y)]
    if method == 1:   # b(c+d) + (a-b)c
        return [(b, add(c, d), 1), (sub(a, b), c, 1)]
    if method == 2:   # a(c+d) - (a-b)d
        return [(a, add(c, d), 1), (sub(a, b), d, -1)]
    if method == 3:   # ac + bd
        return [(a, c, 1), (b, d, 1)]
    raise ValueError(method)


def rank_mod(vectors):
    rows = [[x % P for x in v] for v in vectors]
    r = 0
    ncol = len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][col]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][col], P - 2, P)
        rows[r] = [x * inv % P for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][col]:
                f = rows[i][col]
                rows[i] = [(x - f * y) % P for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


class Reducer:
    """Reduce vectors modulo a fixed span (mod P), in echelon form."""

    def __init__(self, basis):
        self.piv = []  # list of (col, row)
        for v in basis:
            w = self.reduce(v)
            col = next((i for i, x in enumerate(w) if x), None)
            if col is None:
                continue
            inv = pow(w[col], P - 2, P)
            w = [x * inv % P for x in w]
            self.piv.append((col, w))

    def reduce(self, v):
        w = [x % P for x in v]
        for col, row in self.piv:
            if w[col]:
                f = w[col]
                w = [(x - f * y) % P for x, y in zip(w, row)]
        return w


def normalize_proj(w):
    col = next((i for i, x in enumerate(w) if x), None)
    if col is None:
        return tuple(w)
    inv = pow(w[col], P - 2, P)
    return tuple(x * inv % P for x in w)


def pair_products(m1, m2):
    """Three local products completing the pair (slot 0 with method m1,
    slot 1 with method m2).  Returns list of (alpha, beta) or None."""
    diag = [outer(al, be) for al, be, _ in diag_local(m1, True) + diag_local(m2, False)]
    # targets: x_r . y_s = a_r c_s + b_r d_s ; x_s . y_r = a_s c_r + b_s d_r
    t1 = [0] * 16
    t1[0 * 4 + 2] = 1
    t1[1 * 4 + 3] = 1
    t2 = [0] * 16
    t2[2 * 4 + 0] = 1
    t2[3 * 4 + 1] = 1
    T = Reducer(diag + [t1, t2])
    D = Reducer(diag)
    forms = [v for v in itertools.product((-1, 0, 1), repeat=4) if any(v)]
    forms = [v for v in forms if next(x for x in v if x) == 1]
    cands = []
    for al in forms:
        for be in forms:
            cands.append((sum(map(abs, al)) + sum(map(abs, be)), al, be))
    cands.sort()
    groups = {}
    for wgt, al, be in cands:
        key = normalize_proj(T.reduce(outer(al, be)))
        groups.setdefault(key, []).append((wgt, al, be))
    t1r, t2r = D.reduce(t1), D.reduce(t2)
    best = None
    for key, grp in groups.items():
        red = [D.reduce(outer(al, be)) for _, al, be in grp]
        for i, j, k in itertools.combinations(range(len(grp)), 3):
            wgt = grp[i][0] + grp[j][0] + grp[k][0]
            if best is not None and wgt >= best[0]:
                continue
            base = [red[i], red[j], red[k]]
            r0 = rank_mod(base)
            if r0 < 2:
                continue
            if rank_mod(base + [t1r, t2r]) == r0:
                best = (wgt, [(grp[x][1], grp[x][2]) for x in (i, j, k)])
    return None if best is None else best[1]


# ---- global assembly

def solve_exact(cols, target):
    """Solve sum_t x_t * cols[t] = target exactly over Q; free variables 0."""
    nrow = len(target)
    ncol = len(cols)
    A = [[Fraction(cols[t][i]) for t in range(ncol)] + [Fraction(target[i])]
         for i in range(nrow)]
    pivots = []
    r = 0
    for c in range(ncol):
        piv = next((i for i in range(r, nrow) if A[i][c] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        f = A[r][c]
        A[r] = [x / f for x in A[r]]
        for i in range(nrow):
            if i != r and A[i][c] != 0:
                g = A[i][c]
                A[i] = [x - g * y for x, y in zip(A[i], A[r])]
        pivots.append(c)
        r += 1
    for i in range(r, nrow):
        if A[i][ncol] != 0:
            return None
    x = [Fraction(0)] * ncol
    for i, c in enumerate(pivots):
        x[c] = A[i][ncol]
    return x


def main(out_path):
    m = MM
    M = find_extension(m)
    assert M is not None
    for l in range(m):
        assert abs(det3(M[(l - 1) % m], M[l], M[(l + 1) % m])) == 1
    methods = [1, 2] * (m // 2)

    def a_form(r, comp):  # comp 0 -> a_r, 1 -> b_r ; as 3x2 matrix over A
        u = [[0, 0] for _ in range(N)]
        for i in range(N):
            u[i][comp] = M[r][i]
        return u

    def b_form(l, comp):  # comp 0 -> c_l = B[0][l], 1 -> d_l = B[1][l]
        v = [[0] * m for _ in range(K)]
        v[comp][l] = 1
        return v

    def lift(al, be, r, s):
        """local (alpha, beta) for slots (r, s) -> global (u, v)."""
        u = [[0, 0] for _ in range(N)]
        slots = [(r, 0), (r, 1), (s, 0), (s, 1)]
        for coef, (row, comp) in zip(al, slots):
            if coef:
                f = a_form(row, comp)
                for i in range(N):
                    for j in range(K):
                        u[i][j] += coef * f[i][j]
        v = [[0] * m for _ in range(K)]
        for coef, (col, comp) in zip(be, slots):
            if coef:
                g = b_form(col, comp)
                for j in range(K):
                    for l in range(m):
                        v[j][l] += coef * g[j][l]
        return u, v

    products = []
    for r in range(m):
        for al, be, _ in diag_local(methods[r], True):
            products.append(lift(al, be, r, (r + 1) % m))
    pair_types = []
    cache = {}
    for r in range(m):
        s = (r + 1) % m
        key = (methods[r], methods[s])
        if key not in cache:
            cache[key] = pair_products(*key)
            assert cache[key] is not None, key
        pair_types.append(key)
        for al, be in cache[key]:
            products.append(lift(al, be, r, s))
    assert len(products) == 5 * m

    def bil(u, v):
        return [u[i][j] * v[jj][l]
                for i in range(N) for j in range(K)
                for jj in range(K) for l in range(m)]

    cols = [bil(u, v) for u, v in products]
    W = [[[0] * m for _ in range(N)] for _ in products]
    for i in range(N):
        for l in range(m):
            target = [1 if (ii == i and jj == j and ll == l) else 0
                      for ii in range(N) for j in range(K)
                      for jj in range(K) for ll in range(m)]
            x = solve_exact(cols, target)
            assert x is not None, (i, l)
            for t, val in enumerate(x):
                assert val.denominator == 1, (i, l, t, val)
                W[t][i][l] = int(val)

    coeffs = {"u": set(), "v": set(), "w": set()}
    for (u, v), w in zip(products, W):
        coeffs["u"].update(x for row in u for x in row)
        coeffs["v"].update(x for row in v for x in row)
        coeffs["w"].update(x for row in w for x in row)

    print("M =", M)
    print("methods =", methods)
    print("pair types =", pair_types)
    for key, val in cache.items():
        print("pair", key, val)
    for name in "uvw":
        print("coefficients in", name, "=", sorted(coeffs[name]))

    doc = {
        "format_version": 1,
        "id": "3x2x8-r40-hk71",
        "n": N, "k": K, "m": m, "rank": len(products), "ring": "Z",
        "origin": {
            "source": "J. E. Hopcroft, L. R. Kerr, On minimizing the number of multiplications necessary for matrix multiplication, SIAM J. Appl. Math. 20(1) (1971), 30-36, Satz 1 (Bauplan); Diagonalverfahren 1 bis 3 wie in verfahren/3x2x5-r25-hk71.json. Original HK71 nicht gelesen",
            "method": "Bandverfahren nach Hopcroft-Kerr mit Ergänzungsmatrix für 8 Zeilen; Diagonalverfahren 1 und 2 aus 3x2x5-r25-hk71 übernommen; die drei Paarprodukte je Nachbarpaar durch eigene erschöpfende Suche über Linearformen mit Koeffizienten -1, 0, 1 in lokalen Koordinaten neu bestimmt; w durch exakte Gauß-Elimination über Q bestimmt. Erzeuger lean/prosa/s12_03_erzeuger.py, Bericht lean/prosa/s12_03_verfahren.md",
            "created": "2026-11-30",
            "created_by": "Verfahrenssucher, S12-03",
        },
        "notes": (
            "Konstruktion nach Hopcroft-Kerr (Bandverfahren mit Halbbreite 1, 8 Spalten): Die 3x2-Matrix A wird zu A-quer = M*A mit 8 Zeilen ergänzt, M = "
            + "[" + "; ".join(fmt_row(row) for row in M) + "]"
            + " (zeilenweise, jedes zyklische 3er-Fenster hat Determinante +1 oder -1). Zeile r von A-quer wird mit Spalte r von B gepaart. "
            "Zeilen 0 bis 7 erhalten die Diagonalverfahren 1, 2, 1, 2, 1, 2, 1, 2 (je 2 Produkte, zusammen 16), die zyklischen Nachbarpaare (0,1), (1,2), ..., (6,7), (7,0) je 3 Produkte (zusammen 24). "
            "Produkte 1 bis 16: Diagonalen, Produkte 17 bis 40: Paare in dieser Reihenfolge. Spalte l von C ergibt sich durch Rücklösen des Fensters aus den Zeilen l-1, l, l+1; w wurde exakt über Q gelöst und ist ganzzahlig. "
            "40 = (3*3*8 + 8)/2 ist die Hopcroft-Kerr-Zahl für 3x2x8. Koeffizienten in u: "
            + ", ".join(map(str, sorted(coeffs["u"]))) + "; in v: "
            + ", ".join(map(str, sorted(coeffs["v"]))) + "; in w: "
            + ", ".join(map(str, sorted(coeffs["w"]))) + "."
        ),
        "products": [
            {"u": [[str(x) for x in row] for row in u],
             "v": [[str(x) for x in row] for row in v],
             "w": [[str(x) for x in row] for row in w]}
            for (u, v), w in zip(products, W)
        ],
    }
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(dump(doc))


def fmt_row(row):
    names = ["e0", "e1", "e2"]
    parts = []
    for c, nm in zip(row, names):
        if c == 1:
            parts.append(("+" if parts else "") + nm)
        elif c == -1:
            parts.append("-" + nm)
    return "".join(parts)


def dump(doc):
    """JSON in the layout of the existing files: one product per line."""
    head = {k: v for k, v in doc.items() if k != "products"}
    lines = ["{"]
    for k, v in head.items():
        lines.append("  " + json.dumps(k) + ": " + json.dumps(v, ensure_ascii=False) + ",")
    lines.append('  "products": [')
    prods = [
        "    " + json.dumps(p, ensure_ascii=False) for p in doc["products"]
    ]
    lines.append(",\n".join(prods))
    lines.append("  ]")
    lines.append("}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "verfahren/3x2x8-r40-hk71.json")
