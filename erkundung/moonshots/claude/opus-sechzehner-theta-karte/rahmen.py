"""Part B of the report: the frame quantities u, d_Omega, q against theta and sigma_3.

For an independent set of binary rank-one products whose span R contains all tau_N we compute
  from the path vectors z(t):  dim V, dim D_c, theta, sigma_1..3, g (generic evaluation),
  K' = { (phi(z(t)))_t : phi a functional on V }   (the relation space of the outputs),
  u   = dim (K' cap F^Omega)  = dim V - rank(z(t), t in Y),
  C   = span of the r-vectors (l_v(t)_i phi(z(t)))_t at a generic inner direction v over GF(2^16),
  d   = dim C - 3m - g,  rho_J = 3m - dim S = 3m - (dim V - g),
  q   = |Omega| - dim (C cap F^Omega),   d_Omega = dim (C cap F^Omega) - u - rho_J,
  l0  = g + d_Omega + q - u.
and check
  (R1) theta + sigma_3 = g + u + d_Omega + q          (S1 together with |Omega| = rho_J + u + d_Omega + q),
  (R2) 0 <= d_Omega <= d,  0 <= q <= g + d,  l0 >= 0  (quoted bounds (14), (15) of chatgpt-restprofile-9-11.md),
  (R3) theta + sigma_3 <= 2 (g + d_Omega + q) <= 4 (g + d)   (consequence of R1 and R2),
  (R4) theta >= 1 and g = 0  =>  d >= 1 in every basis      (Fable (H5)).
Material: the four Hopcroft-Kerr schemes (m = 5..8) and padded spans (scheme plus one to four further
random rank-one products, or three or six further products of left rank one), each in the given basis
and in three random bases of the same span.  Fixed seeds.
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf2 import (HK, COLOURS, rank, echelon, tensor, load, left_value, right_value,
                 product_vector, gmul, grank)


def coords_in(vecs):
    """Coordinates of each vector in a basis of their span (rows of the r x dim V matrix of K')."""
    piv = {}
    comb = {}
    basis = []
    for v in vecs:
        w, c = v, 0
        while w:
            h = w.bit_length() - 1
            if h in piv:
                w ^= piv[h]
                c ^= comb[h]
            else:
                piv[h] = w
                comb[h] = c ^ (1 << len(basis))
                basis.append(v)
                break
    # express every vector in the chosen basis
    out = []
    for v in vecs:
        w, c = v, 0
        while w:
            h = w.bit_length() - 1
            w ^= piv[h]
            c ^= comb[h]
        out.append([(c >> i) & 1 for i in range(len(basis))])
    return out


def invariants(m, prods, rng):
    r = len(prods)
    L = [[left_value(A, c) for c in COLOURS] for (A, B) in prods]
    R = [[right_value(B, c, m) for c in COLOURS] for (A, B) in prods]
    omega = [t for t in range(r) if all(L[t])]
    ys = [t for t in range(r) if not all(L[t])]
    Yc = [[t for t in range(r) if L[t][c] == 0] for c in range(3)]
    D = [[tensor(L[t][c], R[t][c], m) for t in range(r)] for c in range(3)]
    z = [D[0][t] | (D[1][t] << (3 * m)) | (D[2][t] << (6 * m)) for t in range(r)]
    dV = rank(z)
    dD = [rank(x) for x in D]
    dV0 = rank(D[0] + D[1] + D[2])
    s1 = len(omega) - (3 * m - dV0)
    s2 = sum(dD) - dV0
    s3 = sum(dV - dD[c] - len(Yc[c]) for c in range(3))
    theta = sum(dD) - dV
    rkY = rank([z[t] for t in ys])
    u = dV - rkY
    K = coords_in(z)                         # r x dV, column space = K'
    best_S = best_C = best_CY = 0
    for _ in range(3):
        u0, u1 = rng.randrange(2, 65536), rng.randrange(2, 65536)
        if u0 == u1:
            continue
        s = u0 ^ u1
        lam = [gmul(u0, s), gmul(u1, s), gmul(u0, u1)]
        ev = []
        for t in range(r):
            row = [0] * (3 * m)
            for c in range(3):
                T = D[c][t]
                for b in range(3 * m):
                    if (T >> b) & 1:
                        row[b] ^= lam[c]
            ev.append(row)
        best_S = max(best_S, grank(ev))
        crow = []
        for t, (A, B) in enumerate(prods):
            lv = [gmul(u0, A[i][0]) ^ gmul(u1, A[i][1]) for i in range(3)]
            crow.append([gmul(lv[i], K[t][j]) for i in range(3) for j in range(dV)])
        best_C = max(best_C, grank(crow))
        best_CY = max(best_CY, grank([crow[t] for t in ys]) if ys else 0)
    g = dV - best_S
    rhoJ = 3 * m - best_S
    d = best_C - 3 * m - g
    capO = best_C - best_CY
    q = len(omega) - capO
    dO = capO - u - rhoJ
    l0 = g + dO + q - u
    return dict(m=m, r=r, omega=len(omega), Y=len(ys), dV=dV, dD=dD, s1=s1, s2=s2, s3=s3, theta=theta,
                g=g, u=u, d=d, q=q, dO=dO, l0=l0, rhoJ=rhoJ, l0_fable=2 * rkY - len(ys))


def check(inv):
    th, s3, g, u, d, q, dO, l0 = (inv[x] for x in ("theta", "s3", "g", "u", "d", "q", "dO", "l0"))
    ok = {}
    ok["R1"] = th + s3 == g + u + dO + q and inv["omega"] == inv["rhoJ"] + u + dO + q
    ok["R2"] = 0 <= dO <= d and 0 <= q <= g + d and l0 >= 0 and l0 == inv["l0_fable"]
    ok["R3"] = th + s3 <= 2 * (g + dO + q) <= 4 * (g + d)
    return ok


def full_reduce(v, piv):
    """Canonical residue of v modulo the span given by a pivot dictionary (every pivot bit cleared)."""
    for h in sorted(piv, reverse=True):
        if (v >> h) & 1:
            v ^= piv[h]
    return v


def y_spaces(m, prods):
    """For every left matrix A != 0 a basis of {B : A (x) B in span(prods)}."""
    piv = echelon([product_vector(A, B, m) for (A, B) in prods])
    out = []
    for a in range(1, 64):
        A = [[(a >> (2 * i + j)) & 1 for j in range(2)] for i in range(3)]
        cols = []
        for b in range(2):
            for j in range(m):
                Bm = [[0] * m, [0] * m]
                Bm[b][j] = 1
                cols.append(full_reduce(product_vector(A, Bm, m), piv))
        # kernel of the residue map on F_2^{2m}
        kpiv, kcomb, kern = {}, {}, []
        for idx, v in enumerate(cols):
            w, c = v, 1 << idx
            while w:
                h = w.bit_length() - 1
                if h in kpiv:
                    w ^= kpiv[h]
                    c ^= kcomb[h]
                else:
                    kpiv[h], kcomb[h] = w, c
                    break
            if w == 0:
                kern.append(c)
        if kern:
            out.append((A, kern))
    return out


def random_basis(m, prods, rng):
    spaces = y_spaces(m, prods)
    r = len(prods)
    new, vecs = [], []
    while len(new) < r:
        A, kern = rng.choice(spaces)
        c = 0
        while c == 0:
            c = 0
            for k in kern:
                if rng.randrange(2):
                    c ^= k
        Bm = [[(c >> (b * m + j)) & 1 for j in range(m)] for b in range(2)]
        v = product_vector(A, Bm, m)
        if rank(vecs + [v]) == len(vecs) + 1:
            new.append((A, Bm))
            vecs.append(v)
    assert rank(vecs + [product_vector(A, B, m) for (A, B) in prods]) == r
    return new


def random_rank_one(m, rng, kind="any"):
    """kind 'any': random nonzero A, B; kind 'Y': A of rank one (left rank one)."""
    while True:
        A = [[rng.randrange(2) for _ in range(2)] for _ in range(3)]
        if kind == "Y":
            P = [rng.randrange(2) for _ in range(3)]
            a = [rng.randrange(2) for _ in range(2)]
            A = [[P[i] & a[j] for j in range(2)] for i in range(3)]
        B = [[rng.randrange(2) for _ in range(m)] for _ in range(2)]
        if any(map(any, A)) and any(map(any, B)):
            return (A, B)


def main():
    rng = random.Random(20261224)
    good = True
    tally = {}
    ranges = {}
    print("material: scheme or padded span, then the given basis (b0) and three random bases (b1..b3)")
    print("columns: theta g | sigma | u d_Omega q | d l0 | theta+sigma_3 = g+u+d_Omega+q | 2(g+d_Omega+q) | checks")
    for name in HK:
        m, P3 = load(name)
        base = [(A, B) for (A, B, C) in P3]
        plan = [("any", 0, 1)] + [("any", e, 2) for e in (1, 2, 3, 4)] + [("Y", e, 1) for e in (3, 6)]
        for kind, extra, reps in plan:
            for rep in range(reps):
                prods = list(base)
                vecs = [product_vector(A, B, m) for (A, B) in prods]
                while len(prods) < len(base) + extra:
                    cand = random_rank_one(m, rng, kind)
                    v = product_vector(cand[0], cand[1], m)
                    if rank(vecs + [v]) == len(vecs) + 1:
                        prods.append(cand)
                        vecs.append(v)
                label = "%s +%d%s #%d" % (name[:11], extra, "Y" if kind == "Y" else "", rep)
                ds = []
                for b in range(4):
                    basis = prods if b == 0 else random_basis(m, prods, rng)
                    inv = invariants(m, basis, rng)
                    ok = check(inv)
                    allok = all(ok.values())
                    good &= allok
                    ds.append(inv["d"])
                    for key in ("theta", "g", "s3", "u", "dO", "q", "d", "l0"):
                        ranges.setdefault(key, []).append(inv[key])
                    ranges.setdefault("d-dO", []).append(inv["d"] - inv["dO"])
                    for key, val in ok.items():
                        tally[key] = tally.get(key, 0) + (1 if val else 0)
                    tally["n"] = tally.get("n", 0) + 1
                    print("  %-20s b%d  theta=%d g=%d | sigma=(%d,%d,%d) | u=%d dO=%d q=%d | d=%d l0=%d | %d = %d | %d | %s"
                          % (label, b, inv["theta"], inv["g"], inv["s1"], inv["s2"], inv["s3"], inv["u"], inv["dO"],
                             inv["q"], inv["d"], inv["l0"], inv["theta"] + inv["s3"],
                             inv["g"] + inv["u"] + inv["dO"] + inv["q"], 2 * (inv["g"] + inv["dO"] + inv["q"]),
                             " ".join(k for k in ("R1", "R2", "R3") if ok[k]) or "-"))
                th = inv["theta"]
                if inv["g"] == 0 and th >= 1:
                    r4 = min(ds) >= 1
                    good &= r4
                    tally["R4"] = tally.get("R4", 0) + (1 if r4 else 0)
                    tally["R4n"] = tally.get("R4n", 0) + 1
    print("bases checked: %d; R1 %d, R2 %d, R3 %d; spans with g = 0, theta >= 1: %d, R4 holds in %d"
          % (tally["n"], tally["R1"], tally["R2"], tally["R3"], tally.get("R4n", 0), tally.get("R4", 0)))
    print("value ranges over all bases:", ", ".join("%s %d..%d" % (k, min(v), max(v)) for k, v in sorted(ranges.items())))
    print("all checks passed" if good else "CHECK FAILED")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
