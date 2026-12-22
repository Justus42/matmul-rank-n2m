"""Joint lift search (own design).

A *state* is a configuration of good Y colour spaces Lambda_{P,c}
(P = 1..7, c = 0,1,2), stored as 32-bit element masks of subspaces of
Lambda.  B_c = sum_P P P^T (x) Lambda_{P,c};  B = B_0 + B_1 + B_2.

Validity (monotone, i.e. never repaired by adding vectors):
  * Lambda_{P,c} inside Lambda_P = {lam : M(lam) P = 0}       (by shifts)
  * at every point the three colours are direct
  * the seven point sums W_P have trivial common intersection
    (this is exactly directness of B over points, because the only
    relation among the seven P P^T is their total sum)
  * sum of dimensions <= budget (21 resp. 20)
  * optional: the extra kernel vector (Dreier case: P (x) R) not in B.

References: the products whose paths span the path space modulo
prod B_c (Einzelstelle s and an Omega reference r; resp. the two Dreier
anchors and r).  A candidate Omega product w is compatible iff
  Pi_c(w) - sum_k coef_k Pi_c(ref_k)  lies in B_c  for c = 0,1,2,
with coef determined by the antisymmetric (signature) class.  Its
corrected fourth value is z_w = w_4 - sum_k coef_k ref_k,4.

Goal (Brent output): Z + B = E with dim B = budget, Z = span of all z_w
of compatible products plus the extra kernel vectors.

Search ("pivot branching"): if Z + Bmax != E pick a linear form phi on
E vanishing on Z + Bmax.  Since B is always inside Bmax, every complete
solution extending the state contains a compatible product w with
phi(z_w) = 1; branch over all such w and all ways (shifts) of making w
compatible.  Once Z + Bmax = E, continue with phi vanishing on Z + B and
branch additionally over single pure vectors P P^T (x) lam with
phi = 1.  A leaf with Z + B = E is reported as a hit.
"""

import os

import algebra as A

# C12_BOUND=channel: weaker (channel-wise) potential test in the rank bound.
# Same completeness, more visited states; used only to look for full
# states with a larger output rank (statistics, not the exclusion).
CHANNELWISE = os.environ.get("C12_BOUND") == "channel"

FULL = (1 << 45) - 1


class Prod:
    __slots__ = ("name", "a", "b", "q", "p", "path", "four", "coef", "t",
                 "shifts", "z")

    def __init__(self, name, a, b, q, p):
        self.name = name
        self.a, self.b, self.q, self.p = a, b, q, p
        self.path = (A.tensor(a, q), A.tensor(b, p), A.tensor(a ^ b, q ^ p))
        self.four = A.tensor(a, p)


def solve_coef(cls, refcls):
    """Solve cls = sum coef_k refcls_k over F_2 (refcls independent)."""
    n = len(refcls)
    for m in range(1 << n):
        s = 0
        for k in range(n):
            if (m >> k) & 1:
                s ^= refcls[k]
        if s == cls:
            return m
    return None


class Problem:
    def __init__(self, model, refs, cands, budget, extra=(), forbid=None,
                 group=None):
        self.model = model
        self.refs = refs
        self.budget = budget
        self.extra = list(extra)
        self.forbid = forbid          # (P, rho): P P^T (x) rho must stay outside B
        self.lamP = model.lamP
        refcls = [self._cls(r) for r in refs]
        assert A.Space(refcls).dim == len(refs)
        self.cands = []
        self.dropped = 0
        for w in cands:
            m = solve_coef(self._cls(w), refcls)
            if m is None:
                self.dropped += 1
                continue
            T = list(w.path)
            z = w.four
            for k, r in enumerate(refs):
                if (m >> k) & 1:
                    T = [T[c] ^ r.path[c] for c in range(3)]
                    z ^= r.four
            w.coef = m
            w.z = z
            w.t = []
            w.shifts = []
            ok = True
            for c in range(3):
                t = A.sym_decompose(T[c])
                sh = [mu for mu in range(32)
                      if all((self.lamP[P] >> (t[P] ^ mu)) & 1
                             for P in range(1, 8))]
                if not sh:
                    ok = False
                    break
                w.t.append(t)
                w.shifts.append(sh)
            if not ok:
                self.dropped += 1
                continue
            assm = model.E.contains(z)
            assert assm
            self.cands.append(w)
        self.group = group or [None]
        # statistics
        self.nodes = 0
        self.pruned = 0
        self.hits = []
        self.max_compat = 0
        self.max_rank = 0      # max dim(Z + Bmax) - dim Bmax over states
        # statistics at full states (sum of dimensions = budget), the
        # analogue of the "completely tested leaves" of the report
        self.full_states = 0
        self.full_max_compat = 0
        self.full_max_rank = 0   # rank of Z modulo B at a full state
        self.full_best = None    # (rank, compatible count, state)
        self.seen = set()
        # positive-control knobs: a target space T (default E; the pivot
        # branching is complete for "Z + Bmax contains T" for every T),
        # or mode "all": enumerate all rank-raising additions.
        self.T = model.E
        self.mode = "pivot"
        self.best = None

    @staticmethod
    def _cls(w):
        return (A.antisym_class(w.path[0])
                | (A.antisym_class(w.path[1]) << 15)
                | (A.antisym_class(w.path[2]) << 30))

    # ------------------------------------------------------------ states
    def valid(self, lam):
        inter = 0xFFFFFFFF
        tot = 0
        for P in range(1, 8):
            m0, m1, m2 = lam[3 * P - 3], lam[3 * P - 2], lam[3 * P - 1]
            d = A.mdim(m0) + A.mdim(m1) + A.mdim(m2)
            W = A.span_sum(A.span_sum(m0, m1), m2)
            if A.mdim(W) != d:
                return False
            tot += d
            inter &= W
        if tot > self.budget or inter != 1:
            return False
        if self.forbid is not None:
            P0, rho = self.forbid
            W = {P: A.span_sum(A.span_sum(lam[3 * P - 3], lam[3 * P - 2]),
                               lam[3 * P - 1]) for P in range(1, 8)}
            for mu in range(32):
                if (W[P0] >> (rho ^ mu)) & 1 and all(
                        (W[P] >> mu) & 1 for P in range(1, 8) if P != P0):
                    return False
        return True

    def add_channel(self, lam, c, t, mu, W=None, tot=None):
        """Add the vectors t[P] ^ mu to colour c; return (lam', W', tot')
        or None if directness, intersection, budget or the forbidden
        vector is violated (all monotone conditions)."""
        if W is None:
            W = [0] + [A.span_sum(A.span_sum(lam[3 * P - 3], lam[3 * P - 2]),
                                  lam[3 * P - 1]) for P in range(1, 8)]
            tot = sum(A.mdim(W[P]) for P in range(1, 8))
        l2 = None
        W2 = None
        for P in range(1, 8):
            v = t[P] ^ mu
            if not v:
                continue
            m = lam[3 * P - 3 + c]
            if (m >> v) & 1:
                continue
            if (W[P] >> v) & 1:
                return None
            if l2 is None:
                l2 = list(lam)
                W2 = list(W)
            l2[3 * P - 3 + c] = A.span_add(m, v)
            W2[P] = A.span_add(W2[P], v)
            tot += 1
        if l2 is None:
            return lam, W, tot
        if tot > self.budget:
            return None
        inter = W2[1]
        for P in range(2, 8):
            inter &= W2[P]
        if inter != 1:
            return None
        l2 = tuple(l2)
        if self.forbid is not None:
            P0, rho = self.forbid
            for mu2 in range(32):
                if (W2[P0] >> (rho ^ mu2)) & 1 and all(
                        (W2[P] >> mu2) & 1 for P in range(1, 8) if P != P0):
                    return None
        return l2, W2, tot

    def compat(self, lam, w):
        for c in range(3):
            t = w.t[c]
            for mu in w.shifts[c]:
                if all((lam[3 * P - 3 + c] >> (t[P] ^ mu)) & 1
                       for P in range(1, 8)):
                    break
            else:
                return False
        return True

    def options(self, lam, w):
        """All valid states extending lam in which w is compatible."""
        states = [(lam, None, None)]
        for c in range(3):
            t = w.t[c]
            nxt = []
            for st, W, tot in states:
                seen_here = set()
                for mu in w.shifts[c]:
                    r = self.add_channel(st, c, t, mu, W, tot)
                    if r is None or r[0] in seen_here:
                        continue
                    seen_here.add(r[0])
                    nxt.append(r)
            states = nxt
            if not states:
                break
        return [st for st, W, tot in states]

    def potential(self, lam, w, c=0, W=None, tot=None):
        """Necessary condition: w can be made compatible from lam (joint
        over the three channels, depth-first, first success suffices)."""
        if c == 3:
            return True
        t = w.t[c]
        for mu in w.shifts[c]:
            r = self.add_channel(lam, c, t, mu, W, tot)
            if r is not None and self.potential(r[0], w, c + 1, r[1], r[2]):
                return True
        return False

    def potential_channelwise(self, lam, w, W=None, tot=None):
        """Weaker, cheaper variant: each channel can be made compatible
        alone (used for the rank bound)."""
        for c in range(3):
            t = w.t[c]
            if not any(self.add_channel(lam, c, t, mu, W, tot) is not None
                       for mu in w.shifts[c]):
                return False
        return True

    def Bspace(self, lam):
        S = A.Space()
        for P in range(1, 8):
            for c in range(3):
                for v in A.basis_of(lam[3 * P - 3 + c]):
                    S.add(A.ppt(P, v))
        return S

    def canon(self, lam):
        if self.group[0] is None:
            return lam
        best = None
        for g in self.group:
            img = tuple(g_mask(g, m) for m in lam)
            if best is None or img < best:
                best = img
        return best

    # ------------------------------------------------------------ search
    @staticmethod
    def phi_from(Q, E):
        for e in E.vectors():
            r = Q.reduce(e)
            if r:
                k = r.bit_length() - 1
                return lambda v, Q=Q, k=k: (Q.reduce(v) >> k) & 1
        return None

    def search(self, lam, depth=0, cands=None):
        """cands: candidates still possible at the parent (compatible or
        potentially compatible there).  Both properties are monotone, so
        the child only needs to re-test them."""
        key = self.canon(lam)
        if key in self.seen:
            return
        self.seen.add(key)
        self.nodes += 1
        if cands is None:
            cands = self.cands
        comp = [w for w in cands if self.compat(lam, w)]
        if len(comp) > self.max_compat:
            self.max_compat = len(comp)
        Z = A.Space(self.extra + [w.z for w in comp])
        Q = self.model.Bmax.copy()
        for v in Z.vectors():
            Q.add(v)
        rk = Q.dim - self.model.Bmax.dim
        if rk > self.max_rank:
            self.max_rank = rk
        if sum(A.mdim(m) for m in lam) == self.budget:
            Bc = self.Bspace(lam)
            d0 = Bc.dim
            for w in comp:        # extras (P (x) R) not counted, as in
                Bc.add(w.z)       # the report's "Ausgaberang"
            self.full_states += 1
            self.full_max_compat = max(self.full_max_compat, len(comp))
            self.full_max_rank = max(self.full_max_rank, Bc.dim - d0)
            cand = (Bc.dim - d0, len(comp), lam)
            if self.full_best is None or cand[:2] > self.full_best[:2]:
                self.full_best = cand
        if self.mode == "all" and rk == self.max_rank:
            self.best = Q
        reached = all(Q.contains(e) for e in self.T.vectors())
        if reached and self.T is not self.model.E:
            self.hits.append(lam)
            return
        W = [0] + [A.span_sum(A.span_sum(lam[3 * P - 3], lam[3 * P - 2]),
                              lam[3 * P - 1]) for P in range(1, 8)]
        tot = sum(A.mdim(W[P]) for P in range(1, 8))
        compset = set(id(w) for w in comp)
        if CHANNELWISE:
            pot = [w for w in cands if id(w) not in compset
                   and self.potential_channelwise(lam, w, W, tot)]
        else:
            pot = [w for w in cands if id(w) not in compset
                   and self.potential(lam, w, 0, W, tot)]
        alive = comp + pot
        if self.mode == "all":
            for w in pot:
                if not Q.contains(w.z):
                    for l2 in self.options(lam, w):
                        self.search(l2, depth + 1, alive)
            return
        Qp = Q.copy()
        for w in pot:
            Qp.add(w.z)
        if not all(Qp.contains(e) for e in self.T.vectors()):
            self.pruned += 1
            return
        if not reached:
            phi = self.phi_from(Q, self.T)
            for w in pot:
                if phi(w.z):
                    for l2 in self.options(lam, w):
                        self.search(l2, depth + 1, alive)
            return
        # phase 2: Z + Bmax = E; need Z + B = E
        Bc = self.Bspace(lam)
        Q2 = Bc.copy()
        for v in Z.vectors():
            Q2.add(v)
        if Q2.dim == 36:
            self.hits.append(lam)
            return
        phi = self.phi_from(Q2, self.model.E)
        for w in pot:
            if phi(w.z):
                for l2 in self.options(lam, w):
                    self.search(l2, depth + 1, alive)
        for P in range(1, 8):
            for lamv in A.bits(self.lamP[P]):
                if lamv and phi(A.ppt(P, lamv)):
                    for c in range(3):
                        l2 = list(lam)
                        l2[3 * P - 3 + c] = A.span_add(l2[3 * P - 3 + c], lamv)
                        l2 = tuple(l2)
                        if l2 != lam and self.valid(l2):
                            self.search(l2, depth + 1, alive)


# ------------------------------------------------- GL(C) group elements
def gl_c_elements():
    """All 168 elements of GL(C), C = <e2,e3,e4> in Lambda, acting on
    Lambda with e0, e1 fixed; returned as permutation tables of 0..31."""
    out = []
    for c0 in range(1, 8):
        for c1 in range(1, 8):
            for c2 in range(1, 8):
                cols = [c0, c1, c2]
                # invertible?
                if A.Space(cols).dim != 3:
                    continue
                tab = []
                for lam in range(32):
                    img = lam & 3
                    for k in range(3):
                        if (lam >> (2 + k)) & 1:
                            img ^= cols[k] << 2
                    tab.append(img)
                out.append(tuple(tab))
    assert len(out) == 168
    return out


def g_mask(g, m):
    r = 0
    for e in A.bits(m):
        r |= 1 << g[e]
    return r


def stabilizer(vectors):
    """Elements of GL(C) fixing all given Lambda vectors."""
    return [g for g in GL_C if all(g[v] == v for v in vectors)]


GL_C = gl_c_elements()


def c_orbit_reps(n, nonzero=()):
    """Representatives of n-tuples of C-vectors (as Lambda vectors with
    zero e0,e1 part) under GL(C): reduced echelon sequences."""
    reps = []

    def rec(seq, dim):
        if len(seq) == n:
            if all(seq[i] for i in nonzero):
                reps.append(tuple(seq))
            return
        span = A.Space([v >> 2 for v in seq])
        opts = [v for v in range(8) if span.contains(v)]
        if dim < 3:
            opts.append(1 << dim)
        for v in opts:
            rec(seq + [v << 2], dim + (1 if not span.contains(v) else 0))

    rec([], 0)
    return reps
