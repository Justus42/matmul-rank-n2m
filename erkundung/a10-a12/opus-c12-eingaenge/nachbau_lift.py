#!/usr/bin/env python3
"""Exact lift for C12 Nr. 2, degree one, single atom (independent rebuild).

For fixed (M, atom s, reference r) an algorithm exists iff there are point data
Lambda_{P,k} (subspace of N_P for channel k, direct over k at each P, sum of all
dimensions 21, intersection over P of Lambda_P = sum_k Lambda_{P,k} equal to zero)
such that, with B_k = sum_P P(x)P(x)Lambda_{P,k} and B = sum_k B_k,
  C = { w in bank : Pi_k(w) + i Pi_k(s) + j Pi_k(r) in B_k for k = 1,2,3 }
  (sig(w) = i sig(s) + j sig(r)) has corrected fourth values z_w spanning (V(x)X)/B.
The search assigns the point data point by point.  Pruning is sound: undecided
points get all of N_P in every channel and in B, which only enlarges C and B.
"""
import sys, time
from itertools import product
from collections import Counter
from modell import *

def subspaces(vecs):
    """all subspaces of span(vecs) (vecs: list of ints incl. 0) as sorted tuples."""
    space = set(vecs)
    seen = {(0,)}
    frontier = [frozenset([0])]
    out = [frozenset([0])]
    while frontier:
        nf = []
        for S in frontier:
            for v in space:
                if v in S:
                    continue
                T = frozenset(S | {x ^ v for x in S})
                key = tuple(sorted(T))
                if key not in seen:
                    seen.add(key); nf.append(T); out.append(T)
        frontier = nf
    return out

def dim(S):
    return len(S).bit_length() - 1

def point_options(NP):
    subs = subspaces(NP)
    opts = []
    full = dim(frozenset(NP))
    for S1 in subs:
        for S2 in subs:
            if len(S1 & S2) > 1:
                continue
            S12 = frozenset(a ^ b for a in S1 for b in S2)
            if dim(S12) != dim(S1) + dim(S2):
                continue
            for S3 in subs:
                T = frozenset(a ^ b for a in S12 for b in S3)
                if dim(T) != dim(S12) + dim(S3):
                    continue
                opts.append(((S1, S2, S3), T, full - dim(T)))
    return opts

def solve_sig(sw, ss, sr):
    for i in (0, 1):
        for j in (0, 1):
            if (ss if i else 0) ^ (sr if j else 0) == sw:
                return i, j
    return None

def basis_of(S):
    b = Basis()
    for v in S:
        b.add(v)
    return list(b.piv.values())

class Lift:
    def __init__(self, m, bank, s, r, order=None, deficit=None):
        self.m = m
        self.target = len(m.VX)
        bs, br = blocks(s["w"]), blocks(r["w"])
        ss, sr = sig(s["w"]), sig(r["w"])
        self.items = []
        for w in bank:
            ij = solve_sig(sig(w["w"]), ss, sr)
            if ij is None:
                continue
            i, j = ij
            bw = blocks(w["w"])
            dl = [bw[k] ^ (bs[k] if i else 0) ^ (br[k] if j else 0) for k in range(4)]
            if any(m.pure.reduce(dl[k]) for k in range(3)):
                continue
            self.items.append(dl)       # dl[3] is z_w
        self.pts = order or list(range(1, 8))
        self.opts = {P: point_options(m.N[P]) for P in self.pts}
        self.Nfull = {P: frozenset(m.N[P]) for P in self.pts}
        self.deficit = deficit if deficit is not None else sum(dim(self.Nfull[P]) for P in self.pts) - 21
        self.nodes = 0
        self.leaves = 0
        self.best = 0

    def pv(self, P, S):
        return [ten(P, row(P, lam)) for lam in basis_of(S)]

    def bound(self, chosen):
        """chosen: dict P -> (S1,S2,S3,T).  Returns (rank of z_C + B_upper, |C|, exact?)."""
        Bk = [Basis() for _ in range(3)]
        B4 = Basis()
        for P in self.pts:
            if P in chosen:
                S1, S2, S3, T = chosen[P]
                for k, S in enumerate((S1, S2, S3)):
                    for v in self.pv(P, S):
                        Bk[k].add(v)
                for v in self.pv(P, T):
                    B4.add(v)
            else:
                for v in self.pv(P, self.Nfull[P]):
                    for k in range(3):
                        Bk[k].add(v)
                    B4.add(v)
        n = 0
        for dl in self.items:
            if Bk[0].reduce(dl[0]) or Bk[1].reduce(dl[1]) or Bk[2].reduce(dl[2]):
                continue
            n += 1
            B4.add(dl[3])
        return len(B4), n

    def run(self):
        self.found = []
        self.rec(0, {}, self.deficit)
        return self.found

    def rec(self, idx, chosen, budget):
        self.nodes += 1
        rk, n = self.bound(chosen)
        if rk < self.target:
            return
        if idx == len(self.pts):
            # exact leaf: intersection of Lambda_P must be zero and deficit used up
            if budget != 0:
                return
            inter = None
            for P in self.pts:
                T = chosen[P][3]
                inter = T if inter is None else inter & T
            if len(inter) > 1:
                return
            self.leaves += 1
            self.found.append({P: chosen[P] for P in self.pts})
            return
        P = self.pts[idx]
        for (S, T, df) in self.opts[P]:
            if df > budget:
                continue
            chosen[P] = (S[0], S[1], S[2], T)
            self.rec(idx + 1, chosen, budget - df)
            del chosen[P]

if __name__ == "__main__":
    m = Model(1, 161)
    bank = m.omega_bank()
    P = 3
    s = [a for a in m.atoms(P, (1, 0)) if a["d"] == 1][0]
    r = [x for x in bank if (x["al"], x["be"], x["d"]) == (1, 2, 2)][0]
    t0 = time.time()
    L = Lift(m, bank, s, r)
    print("items", len(L.items), "options", {P: len(L.opts[P]) for P in L.pts})
    f = L.run()
    print("nodes", L.nodes, "leaves", L.leaves, "time", round(time.time() - t0, 1))
