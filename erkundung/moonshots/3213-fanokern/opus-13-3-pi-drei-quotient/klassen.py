"""Check of the colourwise class bound (Lemma K) on explicit product spans.

Own implementation (Python 3, standard library only).

Conventions (checked against all Brent equations on load):
  term t = (l1, l2, b0, b1): l1 = A e1, l2 = A e2 (3-bit ints),
  b0, b1 = rows of B (m-bit ints).
  Colours 0, 1, 2 <-> v = e1, e2, e1+e2.  Left value l_c = A v_c,
  right value rho_c = B^T J v_c, i.e. rho = (b1, b0, b0 ^ b1).
  Path z(t) = (l_c (x) rho_c)_c in E^3, E = A (x) X, A = F2^3, X = F2^m.
  Inside E bit i*m + k stands for e_i (x) e_k.

What is checked, per model:
  1. Pi(tau(N)) = 0 and N^(c,c')(tau(N)) = N for c != c' (cross maps).
  2. theta = 0 base schemes (Hopcroft-Kerr, m = 5..8): with the pair basis,
     E = B^E + A (x) W_c for every colour c.
  3. Planted models of the (0,0,1) shape: one packet at P (raw sum zero),
     Z_Q with null colour 2, Z_R with null colour 1, collisions of the
     packet values with the Z values in colours 1 and 2, equal Z values in
     colour 0.  For every colour c:
       (a) Hat W_c = W_c in the collision colours 1 and 2;
       (b) N^(c,c')(y) in E_0 + A (x) Hat W_c for every y in Y_0;
       (c) E = E_0 + A (x) Hat W_c + span{N^(c,c')(t) : t outside Y_0,
           invisible in colour c};
       (d) 3m - dim E_0 <= 3 dim Hat W_c - dim(E_0 cap A (x) Hat W_c) + inv_c.
These are the mechanics of the report, sections 2 and 3, on models that are
not 64-term schemes.  They do not test the numbers 39, 23, 22.
"""
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]

HK = {5: "verfahren/3x2x5-r25-hk71.json", 6: "verfahren/3x2x6-r30-hk71.json",
      7: "verfahren/3x2x7-r35-hk71.json", 8: "verfahren/3x2x8-r40-hk71.json"}


# ------------------------------------------------------------------ GF(2)
class Ech:
    """Echelon form over GF(2) of int bit vectors."""

    def __init__(self, vecs=()):
        self.rows = {}
        for v in vecs:
            self.add(v)

    def reduce(self, v):
        while v:
            r = self.rows.get(v.bit_length())
            if r is None:
                return v
            v ^= r
        return 0

    def add(self, v):
        v = self.reduce(v)
        if v:
            self.rows[v.bit_length()] = v
            return True
        return False

    def __contains__(self, v):
        return self.reduce(v) == 0

    def __len__(self):
        return len(self.rows)

    def basis(self):
        return list(self.rows.values())


def rank(vecs):
    return len(Ech(vecs))


def kernel(vecs):
    """Basis of {c : sum c_i vecs[i] = 0} as int masks over the index set."""
    rows = {}
    out = []
    for i, v in enumerate(vecs):
        tag = 1 << i
        while v:
            h = v.bit_length()
            if h not in rows:
                rows[h] = (v, tag)
                break
            v ^= rows[h][0]
            tag ^= rows[h][1]
        else:
            out.append(tag)
    return out


def intersect(U, W):
    """Basis of span(U) cap span(W)."""
    U, W = Ech(U).basis(), Ech(W).basis()
    out = []
    for tag in kernel(U + W):
        x = 0
        for i, u in enumerate(U):
            if tag >> i & 1:
                x ^= u
        out.append(x)
    return Ech(out).basis()


# ------------------------------------------------------------- schemes
def bits(row):
    return sum((int(x) & 1) << i for i, x in enumerate(row))


def load(rel):
    d = json.loads((ROOT / rel).read_text())
    m = d["m"]
    terms, outs = [], []
    for p in d["products"]:
        u = [[int(x) & 1 for x in row] for row in p["u"]]
        l1 = sum(u[i][0] << i for i in range(3))
        l2 = sum(u[i][1] << i for i in range(3))
        terms.append((l1, l2, bits(p["v"][0]), bits(p["v"][1])))
        C = 0
        for i, row in enumerate(p["w"]):
            C |= bits(row) << (i * m)
        outs.append(C)
    assert brent(m, terms, outs), rel
    return m, terms


def brent(m, terms, outs):
    for i in range(3):
        for j in range(2):
            for k in range(2):
                for l in range(m):
                    acc = 0
                    for (l1, l2, b0, b1), C in zip(terms, outs):
                        if (l1, l2)[j] >> i & 1 and (b0, b1)[k] >> l & 1:
                            acc ^= C
                    if acc != ((1 << (i * m + l)) if j == k else 0):
                        return False
    return True


def colours(t):
    l1, l2, b0, b1 = t
    return (l1, l2, l1 ^ l2), (b1, b0, b0 ^ b1)


def tens(P, y, m):
    out = 0
    for i in range(3):
        if P >> i & 1:
            out |= y << (i * m)
    return out


def path(t, m):
    L, R = colours(t)
    return sum(tens(L[c], R[c], m) << (c * 3 * m) for c in range(3))


def chan(z, c, m):
    return (z >> (c * 3 * m)) & ((1 << (3 * m)) - 1)


def pvec(t, m):
    """t as a vector of the product space (bit ((i*2+j)*2+k)*m + l)."""
    l1, l2, b0, b1 = t
    cols, rows = (l1, l2), (b0, b1)
    out = 0
    for i in range(3):
        for j in range(2):
            if cols[j] >> i & 1:
                for k in range(2):
                    out |= rows[k] << (((i * 2 + j) * 2 + k) * m)
    return out


def tau(i, l, m):
    """tau(e_i (x) e_l) = sum_j E_ij (x) E_jl."""
    return sum(1 << (((i * 2 + j) * 2 + j) * m + l) for j in range(2))


V_OF = [(1, 0), (0, 1), (1, 1)]   # v_c
JV = [(0, 1), (1, 0), (1, 1)]     # J v_c (J swaps the two coordinates)


def Pi_vec(x, m):
    """Path map on an arbitrary product-space vector."""
    out = 0
    for i in range(3):
        for j in range(2):
            for k in range(2):
                for l in range(m):
                    if x >> (((i * 2 + j) * 2 + k) * m + l) & 1:
                        for c in range(3):
                            if V_OF[c][j] and JV[c][k]:
                                out ^= 1 << (c * 3 * m + i * m + l)
    return out


def cross(x, c, cp, m):
    """N^(c,c')(x): E_ij (x) E_kl -> (v_c')_j (J v_c)_k e_i (x) e_l."""
    out = 0
    for i in range(3):
        for j in range(2):
            for k in range(2):
                if V_OF[cp][j] and JV[c][k]:
                    for l in range(m):
                        if x >> (((i * 2 + j) * 2 + k) * m + l) & 1:
                            out ^= 1 << (i * m + l)
    return out


def rows_of(e, m):
    return [(e >> (i * m)) & ((1 << m) - 1) for i in range(3)]


def right_span(vecs, m):
    return Ech([r for e in vecs for r in rows_of(e, m) if r]).basis()


def a_tensor(W, m):
    """Basis of A (x) span(W)."""
    return [tens(1 << i, w, m) for i in range(3) for w in W]


def yterm(P, nc, vis):
    """Y term at P with null colour nc and right values vis[c] (c != nc)."""
    l1, l2 = [(0, P), (P, 0), (P, P)][nc]
    if nc == 0:
        b0, b1 = vis[1], vis[1] ^ vis[2]
    elif nc == 1:
        b1, b0 = vis[0], vis[0] ^ vis[2]
    else:
        b1, b0 = vis[0], vis[1]
    t = (l1, l2, b0, b1)
    L, R = colours(t)
    assert L[nc] == 0
    for c in range(3):
        if c != nc:
            assert L[c] == P and R[c] == vis[c]
    return t


def pair_terms(P, y, c):
    out = []
    for nc in range(3):
        if nc == c:
            continue
        vis = {c: y, 3 - c - nc: 0}
        out.append(yterm(P, nc, vis))
    return out


def pure_data(Vech, m):
    """W[c][L] = basis of {x : (L (x) x)_c in V}, and list of pure vectors."""
    W = [[None] * 8 for _ in range(3)]
    pures = []
    for c in range(3):
        for L in range(1, 8):
            e = Ech()
            for x in range(1, 1 << m):
                v = tens(L, x, m) << (c * 3 * m)
                if v in Vech:
                    if e.add(x):
                        pures.append((c, L, x))
            W[c][L] = e.basis()
    return W, pures


def say(*a):
    print(*a, flush=True)


# ------------------------------------------------------------ checks
def check_cross(m):
    for i in range(3):
        for l in range(m):
            t = tau(i, l, m)
            assert Pi_vec(t, m) == 0
            for c in range(3):
                for cp in range(3):
                    if c != cp:
                        assert cross(t, c, cp, m) == 1 << (i * m + l)
    # Pi on rank-one vectors agrees with path()
    rng = random.Random(m)
    for _ in range(200):
        t = (rng.randrange(8), rng.randrange(8), rng.randrange(1 << m),
             rng.randrange(1 << m))
        assert Pi_vec(pvec(t, m), m) == path(t, m)
        L, R = colours(t)
        for c in range(3):
            for cp in range(3):
                if c != cp:
                    assert cross(pvec(t, m), c, cp, m) == tens(L[cp], R[c], m)


def base_check(m, terms):
    """theta = 0 scheme: E = B^E + A (x) W_c for every colour."""
    R = Ech([pvec(t, m) for t in terms])
    for i in range(3):
        for l in range(m):
            assert tau(i, l, m) in R
    V = Ech([path(t, m) for t in terms])
    W, pures = pure_data(V, m)
    beta = [sum(len(W[c][L]) for L in range(1, 8)) for c in range(3)]
    Bc = [[tens(L, x, m) for (cc, L, x) in pures if cc == c] for c in range(3)]
    beta = [rank(b) for b in Bc]
    assert sum(beta) == len(V), "base scheme not pure"
    BE = Bc[0] + Bc[1] + Bc[2]
    assert rank(BE) == sum(beta)
    out = []
    for c in range(3):
        Wc = right_span(Bc[c], m)
        d = rank(BE + a_tensor(Wc, m))
        assert d == 3 * m, (m, c, d)
        lhs = 3 * m - sum(beta)
        rhs = 3 * len(Wc) - len(intersect(BE, a_tensor(Wc, m)))
        assert lhs <= rhs
        out.append((beta[c], len(Wc), rhs - lhs))
    return out


def planted(m, terms, rng):
    """One model of the (0,0,1) shape, or None if the random choice fails."""
    Rb = Ech([pvec(t, m) for t in terms])
    Vb = Ech([path(t, m) for t in terms])
    Wb, _ = pure_data(Vb, m)

    def rnd(basis):
        x = 0
        for b in basis:
            if rng.random() < 0.5:
                x ^= b
        return x

    P = rng.randrange(1, 8)
    # colour-1 collision at Q = P + L1, colour-2 collision at R = P + L2.
    # Q = R if possible; otherwise Z values in colour 0 collide via L1 + L2.
    c1 = [L for L in range(1, 8) if L != P and Wb[1][L]]
    c2 = [L for L in range(1, 8) if L != P and Wb[2][L]]
    both = [L for L in c1 if L in c2]
    if both and rng.random() < 0.7:
        L1 = L2 = rng.choice(both)
    else:
        opts = [(a, b) for a in c1 for b in c2
                if a != b and Wb[0][a ^ b]]
        if not opts:
            return None
        L1, L2 = rng.choice(opts)
    Q, Rp = P ^ L1, P ^ L2
    y1 = rnd(Wb[1][L1]) or Wb[1][L1][0]
    y2 = rnd(Wb[2][L2]) or Wb[2][L2][0]
    r1 = y1 ^ rnd(Wb[1][P])
    z1 = y1 ^ rnd(Wb[1][Q])
    r2 = y2 ^ rnd(Wb[2][P])
    z2 = y2 ^ rnd(Wb[2][Rp])
    r0 = rng.randrange(1, 1 << m)
    if Q == Rp:
        z0 = z0p = rng.randrange(1, 1 << m)
    else:
        y0 = rnd(Wb[0][Q ^ Rp]) or Wb[0][Q ^ Rp][0]
        z0 = y0 ^ rnd(Wb[0][Q])
        z0p = y0 ^ rnd(Wb[0][Rp])
    Y0 = yterm(P, 0, {1: r1, 2: r2})
    Y1 = yterm(P, 1, {0: r0, 2: r2})
    Y2 = yterm(P, 2, {0: r0, 1: r1})
    ZQ = yterm(Q, 2, {0: z0, 1: z1})
    ZR = yterm(Rp, 1, {0: z0p, 2: z2})
    assert path(Y0, m) ^ path(Y1, m) ^ path(Y2, m) == 0
    extra = [Y0, Y1, Y2, ZQ, ZR]
    R = Ech(Rb.basis() + [pvec(t, m) for t in extra])
    V = Ech(Vb.basis() + [path(t, m) for t in extra])
    W, pures = pure_data(V, m)
    Bvec = [tens(L_, x, m) << (c * 3 * m) for (c, L_, x) in pures]
    Bech = Ech(Bvec)
    beta = len(Bech)
    if len(V) - beta != 3:
        return None
    # colour hulls
    D = [Ech([chan(v, c, m) for v in V.basis()]) for c in range(3)]
    Bc = [Ech([tens(L_, x, m) for (cc, L_, x) in pures if cc == c])
          for c in range(3)]
    dd = tuple(len(D[c]) - len(Bc[c]) for c in range(3))
    if dd != (2, 1, 1):
        return None
    # Z_Q + Z_R + Y_0 has path in B
    if (path(ZQ, m) ^ path(ZR, m) ^ path(Y0, m)) not in Bech:
        return None
    # pure basis of B and pair basis
    basis_terms = []
    pb = Ech()
    for (c, L_, x) in pures:
        v = tens(L_, x, m) << (c * 3 * m)
        if pb.add(v):
            basis_terms += pair_terms(L_, x, c)
    y0_terms = basis_terms + [Y0, Y1, Y2]
    Rech = Ech()
    for t in y0_terms + [ZQ, ZR]:
        if not Rech.add(pvec(t, m)):
            return None
    b1_terms = [ZQ, ZR]
    for t in terms:
        if Rech.add(pvec(t, m)):
            b1_terms.append(t)
    if len(Rech) != len(R):
        return None
    # E_0 = tau^{-1}(Y_0)
    y0v = [pvec(t, m) for t in y0_terms]
    taus = [tau(i, l, m) for i in range(3) for l in range(m)]
    E0 = []
    for tag in kernel(y0v + taus):
        n = 0
        for j, tv in enumerate(taus):
            if tag >> (len(y0v) + j) & 1:
                n ^= 1 << j          # tau(e_i (x) e_l) has index i*m + l
        E0.append(n)
    E0 = Ech(E0).basis()
    assert len(E0) == len(y0v) - (beta + 2), (len(E0), beta)
    res = {"m": m, "beta": beta, "betac": [len(b) for b in Bc],
           "dimE0": len(E0), "P": P, "Q": Q, "R": Rp, "colours": []}
    for c in range(3):
        Wc = right_span(Bc[c].basis(), m)
        Whc = right_span(D[c].basis(), m)
        cp = (c + 1) % 3
        AW = a_tensor(Whc, m)
        base = Ech(E0 + AW)
        # (b) hypothesis on Y_0
        for t in y0_terms:
            assert cross(pvec(t, m), c, cp, m) in base, ("hyp", c)
        # visible products outside Y_0 have right values in Hat W_c
        inv = []
        for t in b1_terms:
            L, Rr = colours(t)
            if L[c] == 0:
                inv.append(cross(pvec(t, m), c, cp, m))
            else:
                assert Rr[c] in Ech(Whc)
        full = rank(E0 + AW + inv)
        assert full == 3 * m, ("class formula", c, full)
        lhs = 3 * m - len(E0)
        rhs = 3 * len(Whc) - len(intersect(E0, AW)) + len(inv)
        assert lhs <= rhs, ("bound", c, lhs, rhs)
        collision_ok = (c == 0) or (rank(Whc) == rank(Wc) and
                                     rank(Whc + Wc) == rank(Wc))
        assert collision_ok, ("Hat W != W", c)
        res["colours"].append({
            "c": c, "beta_c": len(Bc[c]), "w_c": len(Wc),
            "hat_w_c": len(Whc), "inv_c": len(inv),
            "dim_E0_cap": len(intersect(E0, AW)), "slack": rhs - lhs})
    return res


def main():
    for m in HK:
        check_cross(m)
    say("cross maps: N^(c,c') o tau = id, Pi o tau = 0, m = 5..8")
    rng = random.Random(20261222)
    total = 0
    for m, rel in HK.items():
        _, terms = load(rel)
        bc = base_check(m, terms)
        say(f"HK m={m}: E = B^E + A(x)W_c in all colours; "
            f"(beta_c, w_c, slack) = {bc}")
        got = 0
        tries = 0
        while got < 12 and tries < 400:
            tries += 1
            r = planted(m, terms, rng)
            if r is None:
                continue
            got += 1
            total += 1
            cs = r["colours"]
            say(f"  model m={m} P={r['P']} Q={r['Q']} R={r['R']} beta={r['beta']} "
                f"beta_c={r['betac']} dimE0={r['dimE0']} | " +
                " ; ".join(f"c{x['c']}: w={x['w_c']} hatw={x['hat_w_c']} "
                           f"inv={x['inv_c']} cap={x['dim_E0_cap']} "
                           f"slack={x['slack']}" for x in cs))
        assert got > 0, m
    say(f"planted (0,0,1)-shape models checked: {total}, no violation")
    say("ALL CHECKS PASSED")


if __name__ == "__main__":
    sys.exit(main())
