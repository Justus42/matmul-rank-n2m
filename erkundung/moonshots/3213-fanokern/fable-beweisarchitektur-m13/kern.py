"""Basis-free invariants of a binary bilinear algorithm for <3,2,m>.

Notation as in the report.  A term is (cols, rows[, out]): two columns of the
left 3x2 matrix (3-bit integers), two rows of the right 2xm matrix (m-bit
integers) and optionally the output matrix as a 3m-bit integer.
Colours c = 0,1,2 are v = e1, e2, e1+e2; l_c = A v_c, rho_c = B^T J v_c.
z(t) = (l_c (x) rho_c)_c in E^3, E = F2^3 (x) F2^m, V = span z(t).
"""
import json
import random
from pathlib import Path

from gf2 import rank, tensor, echelon

ROOT = Path(__file__).resolve().parents[4]

# ---------------------------------------------------------------- GF(256)
EXP, LOG = [0] * 510, [0] * 256
_x = 1
for _i in range(255):
    EXP[_i] = _x
    LOG[_x] = _i
    _x <<= 1
    if _x & 0x100:
        _x ^= 0x11D
for _i in range(255, 510):
    EXP[_i] = EXP[_i - 255]
OMEGA = EXP[85]                      # primitive cube root of unity, GF(4)


def mul(a, b):
    return EXP[LOG[a] + LOG[b]] if a and b else 0


def inv(a):
    return EXP[255 - LOG[a]]


def rank256(rows):
    """Rank of a list of rows (lists of GF(256) elements)."""
    rows = [list(r) for r in rows]
    rk, ncol = 0, len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col]), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        pr = rows[rk]
        f = inv(pr[col])
        if f != 1:
            pr = rows[rk] = [mul(f, x) for x in pr]
        for i in range(len(rows)):
            if i != rk and rows[i][col]:
                g = rows[i][col]
                lg = LOG[g]
                ri = rows[i]
                rows[i] = [ri[k] ^ (EXP[lg + LOG[pr[k]]] if pr[k] else 0)
                           for k in range(ncol)]
        rk += 1
        if rk == len(rows):
            break
    return rk


def nullspace256(rows, ncol):
    """Basis of {x : M x = 0} for the matrix with the given rows."""
    rows = [list(r) for r in rows]
    piv_cols, rk = [], 0
    for col in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col]), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        f = inv(rows[rk][col])
        pr = rows[rk] = [mul(f, x) for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][col]:
                lg = LOG[rows[i][col]]
                ri = rows[i]
                rows[i] = [ri[k] ^ (EXP[lg + LOG[pr[k]]] if pr[k] else 0)
                           for k in range(ncol)]
        piv_cols.append(col)
        rk += 1
        if rk == len(rows):
            break
    free = [c for c in range(ncol) if c not in piv_cols]
    basis = []
    for fc in free:
        x = [0] * ncol
        x[fc] = 1
        for i, pc in enumerate(piv_cols):
            x[pc] = rows[i][fc]
        basis.append(x)
    return basis


# ---------------------------------------------------------------- loading
def bits(row):
    return sum((int(x) & 1) << i for i, x in enumerate(row))


def load_json(name):
    data = json.loads((ROOT / name).read_text())
    m = data.get("m") or data["format"][2]
    terms = []
    for prod in data.get("products") or data["summanden"]:
        cols = [bits(col) for col in zip(*prod["u"])]
        rows = [bits(row) for row in prod["v"]]
        out = 0
        for i, row in enumerate(prod["w"]):
            out |= bits(row) << (i * m)
        terms.append((cols, rows, out))
    return m, terms


def load_txt(name):
    """Format 'm 2 r' then lines 'A(6) B(2m) C(3m)' in row-major bit strings."""
    lines = (ROOT / name).read_text().split("\n")
    m = int(lines[0].split()[0])
    terms = []
    for line in lines[1:]:
        if not line.strip():
            continue
        a, b, c = line.split()
        A = [[int(a[2 * i + j]) for j in range(2)] for i in range(3)]
        cols = [sum(A[i][j] << i for i in range(3)) for j in range(2)]
        rows = [sum(int(b[i * m + k]) << k for k in range(m)) for i in range(2)]
        out = sum(int(c[i * m + k]) << (i * m + k) for i in range(3) for k in range(m))
        terms.append((cols, rows, out))
    return m, terms


def brent_ok(m, terms):
    """Full check of the 36 m^2 Brent equations (needs outputs)."""
    for i in range(3):
        for j in range(2):
            for k in range(2):
                for l in range(m):
                    acc = 0
                    for cols, rows, out in terms:
                        if cols[j] >> i & 1 and rows[k] >> l & 1:
                            acc ^= out
                    want = (1 << (i * m + l)) if j == k else 0
                    if acc != want:
                        return False
    return True


def colour_values(cols, rows):
    return ([cols[0], cols[1], cols[0] ^ cols[1]],
            [rows[1], rows[0], rows[0] ^ rows[1]])


def path(cols, rows, m):
    left, right = colour_values(cols, rows)
    return [tensor(left[c], right[c], m) for c in range(3)]


def product(cols, rows, m):
    w = 3 * m
    p = 0
    for i in range(2):
        for j in range(2):
            p |= tensor(cols[i], rows[j], m) << ((2 * i + j) * w)
    return p


# ---------------------------------------------------------------- invariants
def binary_invariants(m, terms):
    """Dimensions that only need GF(2)."""
    w = 3 * m
    zs = [path(t[0], t[1], m) for t in terms]
    full = [z[0] | z[1] << w | z[2] << (2 * w) for z in zs]
    prods = [product(t[0], t[1], m) for t in terms]
    r = len(terms)
    res = {"m": m, "r": r, "rk_prod": rank(prods), "dimV": rank(full)}
    res["D"] = [rank([z[c] for z in zs]) for c in range(3)]
    res["dimV0"] = rank([z[c] for z in zs for c in range(3)])
    om = [i for i, t in enumerate(terms) if t[0][0] and t[0][1] and t[0][0] != t[0][1]]
    ys = [i for i in range(r) if i not in om]
    res["Omega"] = len(om)
    res["rkY"] = rank([full[i] for i in ys])
    res["u"] = res["dimV"] - res["rkY"]
    res["l0"] = 2 * res["rkY"] - len(ys)
    # pure parts: (P (x) w in one channel) in V
    Vb = echelon(full)
    res["theta"] = sum(res["D"]) - res["dimV"]
    return res, zs, full, om, ys


def pure_part(m, full):
    """dim of V cap channel c for the three channels (pure parts B_c)."""
    w = 3 * m
    dims = []
    dimV = rank(full)
    for c in range(3):
        others = [((z >> (w * ((c + 1) % 3))) & ((1 << w) - 1))
                  | (((z >> (w * ((c + 2) % 3))) & ((1 << w) - 1)) << w) for z in full]
        dims.append(dimV - rank(others))
    return dims


def generic_ranks(m, terms, rng, point=None, outer=True):
    """Frame dimensions at a point v = (u0, u1) of P^1 over GF(256).

    Returns (dim S, dim C, n, s): S = evaluation of V at v, C = span of
    l_v(t) (x) z(t), n = dim H, s = dim W, with a random outer basis.
    """
    w = 3 * m
    r = len(terms)
    if point is None:
        u0, u1 = 1, rng.randrange(4, 256)
    else:
        u0, u1 = point
    G = None
    while outer:
        G = [[rng.randrange(256) for _ in range(3)] for _ in range(3)]
        if rank256(G) == 3:
            break
    lam = [mul(u0, u0 ^ u1), mul(u1, u0 ^ u1), mul(u0, u1)]
    zs = [path(t[0], t[1], m) for t in terms]
    full = [z[0] | z[1] << w | z[2] << (2 * w) for z in zs]
    # coordinates of z(t) in an echelon basis of V
    basis = echelon(full)
    heads = sorted(basis, reverse=True)
    def coords(v):
        out = []
        for h in heads:
            if v >> (h - 1) & 1:
                v ^= basis[h]
                out.append(1)
            else:
                out.append(0)
        assert v == 0
        return out
    zc = [coords(v) for v in full]
    ev = []
    for z in zs:
        row = []
        for k in range(w):
            x = 0
            for c in range(3):
                if z[c] >> k & 1:
                    x ^= lam[c]
            row.append(x)
        ev.append(row)
    dimS = rank256(ev)
    # left values at v with outer basis G
    lv, rho = [], []
    for cols, rows, *_ in terms:
        l = [(mul(u0, cols[0] >> i & 1) ^ mul(u1, cols[1] >> i & 1)) for i in range(3)]
        if G:
            l = [mul(G[i][0], l[0]) ^ mul(G[i][1], l[1]) ^ mul(G[i][2], l[2]) for i in range(3)]
        lv.append(l)
        # rho_v = u0 rho_1 + u1 rho_2 with rho_1 = row 2, rho_2 = row 1
        rho.append([(mul(u0, rows[1] >> k & 1) ^ mul(u1, rows[0] >> k & 1)) for k in range(m)])
    crow = [[mul(l[i], zc[t][j]) for i in range(3) for j in range(len(heads))]
            for t, l in enumerate(lv)]
    dimC = rank256(crow)
    # H: y, y1, y2 in F^m with L_i (Q y) = L_0 (Q y_i), i = 1, 2
    eqs = []
    for t in range(r):
        for i in (1, 2):
            row = [mul(lv[t][i], q) for q in rho[t]]
            blk1 = [mul(lv[t][0], q) for q in rho[t]]
            zero = [0] * m
            eqs.append(row + (blk1 + zero if i == 1 else zero + blk1))
    sol = nullspace256(eqs, 3 * m)
    n = len(sol)
    # W: y in H with y_1(y), y_2(y) in H
    s = 0
    if n:
        ys_ = [x[:m] for x in sol]
        # y_i in span(ys_)  <=> rank condition; solve for coefficients
        # unknown coefficients a (n), b (n), c (n): sum a_k y1_k = sum b_k y_k, sum a_k y2_k = sum c_k y_k
        eq2 = []
        for k in range(m):
            eq2.append([x[m + k] for x in sol] + [x[k] for x in sol] + [0] * n)
            eq2.append([x[2 * m + k] for x in sol] + [0] * n + [x[k] for x in sol])
        s = len(nullspace256(eq2, 3 * n))
    return dimS, dimC, n, s


def profile(m, terms, seed=1):
    """Frame profile (v, g, d, e, h*, n, s) from DIM1/DIM2 at a random point."""
    rng = random.Random(seed)
    r = len(terms)
    best = None
    for _ in range(2):
        dimS, dimC, n, s = generic_ranks(m, terms, rng)
        cand = (dimS, dimC, -n, -s)
        if best is None or cand > best:
            best = cand
    dimS, dimC, n, s = best[0], best[1], -best[2], -best[3]
    g = (r - 3 * m) - dimS
    d = dimC - 3 * m - g
    rhoJ = 3 * m - dimS
    hs = rhoJ - 3 * n + s
    x = 5 * r - 24 * m
    v = n - s
    e2 = x - v - g - 2 * d - hs
    e = e2 // 2 if e2 % 2 == 0 else e2 / 2
    return {"v": v, "g": g, "d": d, "e": e, "h*": hs, "n": n, "s": s,
            "dimS": dimS, "dimC": dimC}
