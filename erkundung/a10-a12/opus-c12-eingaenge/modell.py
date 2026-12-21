#!/usr/bin/env python3
"""Independent model for C12 Nr. 2, degree one (order opus-c12-eingaenge).

Written from the text of the reports and from the hand derivation in
opus-c12-eingaenge.md, without code of projection.cpp, lift.cpp, trio.cpp,
tl.cpp or tl_fast.cpp.

Coordinates.
  V      = F2^3 (outer space), vectors are 3-bit ints.
  Lambda = F2^5, coordinates l = 0,1,2 span ker M, l = 3 is x, l = 4 is y.
           M(lambda) = lambda_3 * Mx + lambda_4 * My  (3x3 binary matrices,
           9-bit ints, bit 3*row+col).
  A right row is an element of V (x) Lambda, bit 5*j + l.
  A product (a, b | q, p) is stored as four 45-bit blocks in V (x) V (x) Lambda
  (bit 15*i + 5*j + l):
      Pi1 = a(x)q,  Pi2 = b(x)p,  Pi3 = (a+b)(x)(q+p),  F = a(x)p.
  The 36 Brent targets are (0, 0, 0, t) for t in V (x) X.
"""
from itertools import product

def mat_apply(m, v):
    r = 0
    for row in range(3):
        s = 0
        for col in range(3):
            if m >> (3 * row + col) & 1 and v >> col & 1:
                s ^= 1
        r |= s << row
    return r

def cross(a, b):
    a0, a1, a2 = a & 1, a >> 1 & 1, a >> 2 & 1
    b0, b1, b2 = b & 1, b >> 1 & 1, b >> 2 & 1
    return ((a1 & b2) ^ (a2 & b1)) | (((a2 & b0) ^ (a0 & b2)) << 1) | (((a0 & b1) ^ (a1 & b0)) << 2)

def row(v, lam):
    """v (x) lam as right row (15 bit)."""
    r = 0
    for j in range(3):
        if v >> j & 1:
            r |= lam << (5 * j)
    return r

def ten(a, q):
    """a (x) q, a in V, q a right row (45 bit)."""
    r = 0
    for i in range(3):
        if a >> i & 1:
            r |= q << (15 * i)
    return r

X_, Y_ = 1 << 3, 1 << 4
B45 = (1 << 45) - 1

def prod_vec(a, b, q, p):
    return ten(a, q) | (ten(b, p) << 45) | (ten(a ^ b, q ^ p) << 90) | (ten(a, p) << 135)

def blocks(w):
    return [(w >> (45 * k)) & B45 for k in range(4)]

class Basis:
    """Incremental GF(2) basis with reduction (ints as vectors)."""
    def __init__(self, vecs=()):
        self.piv = {}
        for v in vecs:
            self.add(v)
    def reduce(self, v):
        while v:
            h = v.bit_length() - 1
            if h in self.piv:
                v ^= self.piv[h]
            else:
                return v
        return 0
    def add(self, v):
        v = self.reduce(v)
        if v:
            # keep pivots fully reduced is not needed for membership tests
            self.piv[v.bit_length() - 1] = v
            return True
        return False
    def __len__(self):
        return len(self.piv)
    def copy(self):
        b = Basis(); b.piv = dict(self.piv); return b

def asym(block, l):
    """cross-product vector of the antisymmetric part of the l-slice of a V(x)V(x)Lambda block."""
    m = lambda i, j: block >> (15 * i + 5 * j + l) & 1
    return (m(1, 2) ^ m(2, 1)) | ((m(2, 0) ^ m(0, 2)) << 1) | ((m(0, 1) ^ m(1, 0)) << 2)

def sig(w):
    b = blocks(w)
    return asym(b[0], 3) | (asym(b[1], 4) << 3)

class Model:
    def __init__(self, Mx, My):
        self.Mx, self.My = Mx, My
        self.M = lambda lam: (Mx if lam & X_ else 0) ^ (My if lam & Y_ else 0)
        # X = right space: rows r = sum v_l (x) e_l with sum M(e_l) v_l = 0
        self.X = []
        for r in range(1 << 15):
            s = 0
            for j in range(3):
                lam = r >> (5 * j) & 31
                # contribution of e_j (x) lam: M(lam) e_j
                s ^= mat_apply(self.M(lam), 1 << j)
            if s == 0:
                self.X.append(r)
        assert len(self.X) == 1 << 12, len(self.X)
        self.N = {P: [lam for lam in range(32) if mat_apply(self.M(lam), P) == 0] for P in range(1, 8)}
        # pure space (one block): P(x)P(x)lam, lam in N_P
        self.pure = Basis(ten(P, row(P, lam)) for P in range(1, 8) for lam in self.N[P])
        # V (x) X in one block
        self.VX = Basis(ten(1 << i, r) for i in range(3) for r in self.X)
        assert len(self.VX) == 36

    def omega_bank(self):
        bank = []
        for al in range(1, 8):
            for be in range(1, 8):
                if al == be:
                    continue
                for d in range(8):
                    for eta in range(32):
                        if d == 0 and eta == 0:
                            continue
                        Me = self.M(eta)
                        if mat_apply(Me, al) != mat_apply(self.Mx, d):
                            continue
                        if mat_apply(Me, be) != mat_apply(self.My, d):
                            continue
                        q = row(al, eta) ^ row(d, X_)
                        p = row(be, eta) ^ row(d, Y_)
                        bank.append(dict(al=al, be=be, d=d, eta=eta, w=prod_vec(al, be, q, p)))
        return bank

    def atoms(self, P, colour):
        """single atom at P with inner colour (l0, l1); all d with P x d != 0."""
        l0, l1 = colour
        a, b = (P if l0 else 0), (P if l1 else 0)
        out = []
        for d in range(8):
            if cross(P, d) == 0:
                continue
            taus = [t for t in range(32) if mat_apply(self.M(t), P) == mat_apply(self.Mx, d)]
            ups = [u for u in range(32) if mat_apply(self.M(u), P) == mat_apply(self.My, d)]
            for t in taus:
                for u in ups:
                    q = row(P, t) ^ row(d, X_)
                    p = row(P, u) ^ row(d, Y_)
                    out.append(dict(P=P, colour=colour, d=d, tau=t, ups=u, w=prod_vec(a, b, q, p)))
        return out

if __name__ == "__main__":
    m = Model(1, 161)
    bank = m.omega_bank()
    act = [x for x in bank if x["d"]]
    print("Mx=1 My=161: bank", len(bank), "active", len(act), "inactive", len(bank) - len(act))
    print("pure dim", len(m.pure), "dims N_P", {P: len(m.N[P]).bit_length() - 1 for P in m.N})
    from collections import Counter
    print("active types (al,be,d):", sorted(Counter((x["al"], x["be"], x["d"]) for x in act).items()))
    print("active signatures:", Counter(sig(x["w"]) for x in act))
    # sanity: signature formula equals (al x d, be x d)
    assert all(sig(x["w"]) == cross(x["al"], x["d"]) | (cross(x["be"], x["d"]) << 3) for x in bank)
    # sanity: every product lies in (V(x)X)^4
    for x in bank:
        for blk in blocks(x["w"]):
            assert m.VX.reduce(blk) == 0
    print("ok")
