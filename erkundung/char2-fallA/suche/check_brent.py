"""Checker (b): Brent equations for <3,2,9> from the 44 products that (N6) yields.

Independent of gf.py / system.py: own field multiplication (shift-and-reduce), own cross
product, own Gaussian elimination, plain Python integers.

Products (N6), with a = (1, a1, a2), F^9 = F^3 (x) F^3, index 3*i + j:
  t in Y:     alpha_t = (a | b0 a),  beta_t rows  p = a (x) g,  q = a (x) h
  w in Omega: alpha_w = (a | b),     beta_w rows  p = b (x) h,  q = a (x) h,  h = (a x b)^[2]
alpha is the 3x2 coefficient matrix u of the A-side, beta the 2x9 matrix v of the B-side.
The 3x9 output coefficients w_t are solved for; then all Brent equations are verified:
  sum_t u_t[i][j] v_t[j'][l] w_t[i'][l'] = [i=i'][j=j'][l=l'].

Usage:
  python3 check_brent.py data.json                 # (A*) data
  python3 check_brent.py --scheme scheme.json K    # scheme with given u,v,w (entries mod 2, in GF(2^K))
"""
import json
import sys

POLY = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101,
        6: 0b1000011, 7: 0b10001001, 8: 0b100011101}


class Field:
    def __init__(self, k):
        self.k, self.poly, self.q = k, POLY[k], 1 << k

    def mul(self, x, y):
        r = 0
        while y:
            if y & 1:
                r ^= x
            y >>= 1
            x <<= 1
            if x & self.q:
                x ^= self.poly
        return r

    def inv(self, x):
        assert x
        # x^(q-2)
        r, e, b = 1, self.q - 2, x
        while e:
            if e & 1:
                r = self.mul(r, b)
            b = self.mul(b, b)
            e >>= 1
        return r


def products_from_data(Fd, data):
    m = Fd.mul
    prods = []

    def outer(x, y):
        return [m(xi, yj) for xi in x for yj in y]

    for o in data["omega"]:
        a = [1, o["a"][0], o["a"][1]]
        b = list(o["b"])
        n = [m(a[1], b[2]) ^ m(a[2], b[1]), m(a[2], b[0]) ^ m(a[0], b[2]), m(a[0], b[1]) ^ m(a[1], b[0])]
        h = [m(x, x) for x in n]
        u = [[a[i], b[i]] for i in range(3)]
        v = [outer(b, h), outer(a, h)]
        prods.append((u, v))
    for t in data["Y"]:
        a = [1, t["a"][0], t["a"][1]]
        b0 = t["b0"]
        u = [[a[i], m(b0, a[i])] for i in range(3)]
        v = [outer(a, t["g"]), outer(a, t["h"])]
        prods.append((u, v))
    return prods


def solve(Fd, A, rhs):
    """Solve A x = rhs (A: list of rows). Return x or None."""
    rows = [r[:] + [b] for r, b in zip(A, rhs)]
    n = len(A[0])
    piv = []
    r = 0
    for c in range(n):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        iv = Fd.inv(rows[r][c])
        rows[r] = [Fd.mul(iv, x) for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [x ^ Fd.mul(f, y) for x, y in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    for i in range(r, len(rows)):
        if rows[i][n]:
            return None
    x = [0] * n
    for i, c in enumerate(piv):
        x[c] = rows[i][n]
    return x


def brent_ok(Fd, prods, ws, n=3, k=2, mm=9):
    bad = 0
    for i in range(n):
        for j in range(k):
            for jj in range(k):
                for l in range(mm):
                    for ii in range(n):
                        for ll in range(mm):
                            s = 0
                            for (u, v), w in zip(prods, ws):
                                s ^= Fd.mul(Fd.mul(u[i][j], v[jj][l]), w[ii][ll])
                            target = 1 if (i == ii and j == jj and l == ll) else 0
                            if s != target:
                                bad += 1
    return bad


def solve_outputs(Fd, prods, n=3, k=2, mm=9):
    T = len(prods)
    A = []
    idx = []
    for i in range(n):
        for j in range(k):
            for jj in range(k):
                for l in range(mm):
                    A.append([Fd.mul(u[i][j], v[jj][l]) for (u, v) in prods])
                    idx.append((i, j, jj, l))
    ws = [[[0] * mm for _ in range(n)] for _ in range(T)]
    for ii in range(n):
        for ll in range(mm):
            rhs = [1 if (i == ii and j == jj and l == ll) else 0 for (i, j, jj, l) in idx]
            x = solve(Fd, A, rhs)
            if x is None:
                return None
            for t in range(T):
                ws[t][ii][ll] = x[t]
    return ws


def rank(Fd, rows):
    rows = [r[:] for r in rows]
    if not rows:
        return 0
    n = len(rows[0]); r = 0
    for c in range(n):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        iv = Fd.inv(rows[r][c])
        rows[r] = [Fd.mul(iv, x) for x in rows[r]]
        for i in range(r + 1, len(rows)):
            if rows[i][c]:
                f = rows[i][c]
                rows[i] = [x ^ Fd.mul(f, y) for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def intersection_dim(Fd, prods, n=3, k=2, mm=9):
    """rank of the product tensors u_t (x) v_t and dim of their span meet the target space D."""
    vecs = [[Fd.mul(u[i][j], v[jj][l]) for i in range(n) for j in range(k) for jj in range(k) for l in range(mm)]
            for (u, v) in prods]
    targets = [[1 if (i == ii and j == jj and l == ll) else 0
                for i in range(n) for j in range(k) for jj in range(k) for l in range(mm)]
               for ii in range(n) for ll in range(mm)]
    rw = rank(Fd, vecs)
    return rw, rw + len(targets) - rank(Fd, vecs + targets)


def check_data(data, verbose=True):
    Fd = Field(data["k"])
    prods = products_from_data(Fd, data)
    rw, dimD = intersection_dim(Fd, prods)
    ws = solve_outputs(Fd, prods)
    res = dict(n_products=len(prods), rank_products=rw, dim_W_meet_D=dimD, implied_rank_wbar=rw - dimD,
               outputs_solvable=ws is not None)
    res["brent_violations"] = None if ws is None else brent_ok(Fd, prods, ws)
    res["valid_scheme"] = ws is not None and res["brent_violations"] == 0
    if verbose:
        print(json.dumps(res))
    return res, ws


def check_scheme(scheme, k, solve_w=False, verbose=True):
    Fd = Field(k)
    n, kk, mm = scheme["n"], scheme["k"], scheme["m"]
    red = lambda x: int(x) % 2
    prods = [([[red(x) for x in r] for r in p["u"]], [[red(x) for x in r] for r in p["v"]]) for p in scheme["products"]]
    if solve_w:
        ws = solve_outputs(Fd, prods, n, kk, mm)
        if ws is None:
            res = dict(n_products=len(prods), outputs_solvable=False, valid_scheme=False)
            if verbose:
                print(json.dumps(res))
            return res
    else:
        ws = [[[red(x) for x in r] for r in p["w"]] for p in scheme["products"]]
    bad = brent_ok(Fd, prods, ws, n, kk, mm)
    res = dict(n_products=len(prods), solve_w=solve_w, brent_violations=bad, valid_scheme=bad == 0)
    if verbose:
        print(json.dumps(res))
    return res


if __name__ == "__main__":
    if sys.argv[1] == "--scheme":
        sc = json.load(open(sys.argv[2]))
        check_scheme(sc, int(sys.argv[3]), solve_w=False)
        check_scheme(sc, int(sys.argv[3]), solve_w=True)
    else:
        check_data(json.load(open(sys.argv[1])))
