"""Positive control: the local model of a real binary scheme must pass both tests.

For a scheme (A_t, B_t, C_t) we compute all polynomial transporters
G(s) = G0 + s G1 of degree <= 1 (exactly, over F_2), take their binary hull T,
the evaluation F : X -> F_2^{3 dim T}, W = F(X), a section i : W -> X and the
restricted outputs.  Then:
  * input fixpoint: W_out = W,
  * output price with the true restricted Omega span L|: price = 0,
  * [A] x T| is contained in L|.
Conventions: left pair (p, q) = columns of A_t, right pair (u, v) = (B_t[1], B_t[0])
(the J-twist of Astra/OV), output covector C_t.
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gf2 import nullspace, basis, echelon, reduce_vec, rank
from modell import Model, cross, det3, tau

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))


def load(path):
    with open(os.path.join(ROOT, path)) as fh:
        js = json.load(fh)
    m = js["m"]
    prods = []
    for q in js["products"]:
        A = [[int(x) & 1 for x in row] for row in q["u"]]
        B = [[int(x) & 1 for x in row] for row in q["v"]]
        C = [[int(x) & 1 for x in row] for row in q["w"]]
        p = sum(A[i][0] << i for i in range(3))
        qq = sum(A[i][1] << i for i in range(3))
        v = sum(B[0][j] << j for j in range(m))
        u = sum(B[1][j] << j for j in range(m))
        Cm = [sum(C[i][j] << j for j in range(m)) for i in range(3)]  # rows
        prods.append((p, qq, u, v, Cm))
    return m, prods


def brent(m, prods):
    """Check tau(y) = sum <C_t, y> (p,q)(x)(u,v) on all basis outputs y = e_i (x) e_j."""
    for i in range(3):
        for j in range(m):
            acc = {}
            for p, q, u, v, Cm in prods:
                if Cm[i] >> j & 1:
                    acc[(p, q, u, v)] = acc.get((p, q, u, v), 0) ^ 1
            # expand into a set of elementary tensor bits
            bits = set()
            for (p, q, u, v), c in acc.items():
                if not c:
                    continue
                for a in range(6):
                    if (p | (q << 3)) >> a & 1:
                        for b in range(2 * m):
                            if (u | (v << m)) >> b & 1:
                                bits ^= {(a, b)}
            want = {(i, m + j), (3 + i, j)}
            if bits != want:
                return False
    return True


def matvec(Grows, x):
    """G given by its 3 rows (m-bit ints); returns G x as 3-bit int."""
    return sum((bin(Grows[i] & x).count("1") & 1) << i for i in range(3))


def deg1_transporters(m, prods):
    """All (G0, G1) with (p + s q) x (G0 + s G1)(u + s v) = 0 for all products."""
    n = 6 * m  # unknowns: G0 rows (3m), G1 rows (3m); index (k*3 + i)*m + j
    rows = []
    for p, q, u, v, Cm in prods:
        # coefficient of s^e of (p + s q) x (G0 u + s(G0 v + G1 u) + s^2 G1 v)
        terms = {0: [(p, 0, u)], 1: [(p, 0, v), (p, 1, u), (q, 0, u)],
                 2: [(p, 1, v), (q, 0, v), (q, 1, u)], 3: [(q, 1, v)]}
        for e, lst in terms.items():
            for comp in range(3):
                row = 0
                for left, k, x in lst:
                    # comp-th coordinate of left x (G_k x) is linear in G_k
                    for i in range(3):
                        # cross(left, e_i)[comp]
                        if cross(left, 1 << i) >> comp & 1:
                            for j in range(m):
                                if x >> j & 1:
                                    row ^= 1 << ((k * 3 + i) * m + j)
                if row:
                    rows.append(row)
    sols = nullspace(rows, n)
    out = []
    for z in sols:
        G0 = [(z >> ((0 * 3 + i) * m)) & ((1 << m) - 1) for i in range(3)]
        G1 = [(z >> ((1 * 3 + i) * m)) & ((1 << m) - 1) for i in range(3)]
        out.append((G0, G1))
    return out


def flat(G, m):
    return G[0] | (G[1] << m) | (G[2] << (2 * m))


def control_model(path):
    m, prods = load(path)
    ok = brent(m, prods)
    sols = deg1_transporters(m, prods)
    # hull basis
    mats = []
    for G0, G1 in sols:
        mats.extend([flat(G0, m), flat(G1, m)])
    piv = {}
    hull = []
    for M in mats:
        if reduce_vec(M, piv):
            hull.append(M)
            piv = echelon(hull)
    h = len(hull)
    unf = lambda M: [M & ((1 << m) - 1), (M >> m) & ((1 << m) - 1), M >> (2 * m)]
    hullm = [unf(M) for M in hull]
    # coordinates of a matrix in the hull basis (solve by brute elimination)
    def coords(M):
        # find c with sum c_k hull[k] = M
        ext = [(hull[k] << h) | (1 << k) for k in range(h)]
        pv = echelon(ext)
        r = reduce_vec(M << h, pv)
        assert r >> h == 0
        return r & ((1 << h) - 1)
    trans = []
    for G0, G1 in sols:
        c0 = coords(flat(G0, m))
        c1 = coords(flat(G1, m))
        T = []
        for k in range(h):
            poly = (c0 >> k & 1) | ((c1 >> k & 1) << 1)
            if poly:
                T.append((poly, k))
        trans.append(T)
    d = 3 * h
    F = lambda x: sum(matvec(hullm[k], x) << (3 * k) for k in range(h))
    # W = F(X) and a section
    imgs = [(F(1 << j), 1 << j) for j in range(m)]
    # elimination with preimage tracking
    rowsW = []  # (w, x)
    for w, x in imgs:
        for (w2, x2) in rowsW:
            if w >> (w2.bit_length() - 1) & 1:
                w ^= w2
                x ^= x2
        if w:
            rowsW.append((w, x))
            rowsW.sort(key=lambda t: -t[0].bit_length())
    Wb = [w for w, x in rowsW]
    sec = {w: x for w, x in rowsW}
    blocks = [[(1 << (kk - 3 * k)) if 3 * k <= kk < 3 * k + 3 else 0 for kk in range(d)] for k in range(h)]
    M = Model(d, blocks, trans)
    return {"m": m, "prods": prods, "brent": ok, "sols": sols, "hull": hull,
            "hullm": hullm, "model": M, "W": Wb, "sec": sec}


def control(path):
    info = control_model(path)
    m, prods, ok, sols = info["m"], info["prods"], info["brent"], info["sols"]
    hull, hullm, M, Wb, sec = info["hull"], info["hullm"], info["model"], info["W"], info["sec"]
    h = len(hull)
    Wf, seq = M.input_fixpoint(Wb)
    # true restricted Omega outputs
    def restr(Cm):
        return lambda a, w: bin(a & matvec(Cm, sec[w])).count("1") & 1
    omega = [Cm for p, q, u, v, Cm in prods if p and q and p != q]
    price_true = M.price(Wb, extra_outputs=[restr(Cm) for Cm in omega])
    # [A] x T| inside L| : compare spans of covector rows on A (x) W
    k = len(Wb)
    def covec(f):
        r = 0
        for a in range(3):
            for i in range(k):
                if f(1 << a, Wb[i]):
                    r |= 1 << (a * k + i)
        return r
    Lrows = echelon([covec(restr(Cm)) for Cm in omega])
    crossrows = []
    for kk in range(h):
        for b in range(3):
            crossrows.append(covec(lambda a, w, kk=kk, b=b: det3(a, 1 << b, matvec(hullm[kk], sec[w]))))
    inL = all(reduce_vec(r, Lrows) == 0 for r in crossrows)
    return {"m": m, "r": len(prods), "brent": ok, "deg<=1 transporters": len(sols),
            "hull": h, "dim W": len(Wb), "input": seq, "price(true L)": price_true,
            "[A]xT in L": inL}


if __name__ == "__main__":
    for path in ["erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json",
                 "erkundung/moonshots/claude/opus-vh-ersparnis-eins/zeuge-verdreht.json"]:
        print(os.path.basename(path), control(path))
