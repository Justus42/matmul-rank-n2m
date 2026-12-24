"""The universal model of a configuration of rank-two places (report, section 7).

A configuration is a list of places with frames (P_1, P_2, P_3) (three points of a Fano line,
P_c the left value in colour c, points coded 1..7) and, for every colour a and point P, a local
kernel K_{P,a}: a subspace of F_2^(places at (P,a)), given by basis vectors (bit masks over the
global place indices).  The universal right space is

    X_univ = F_2^(2n) / L,   L = span of the local dependencies  sum_{t in k} rho_a(t),  k in K_{P,a},

with two formal right values rho_1(t), rho_2(t) per place and rho_3 = rho_1 + rho_2.  In the three
one-relation profiles every linear dependency of the right values is a sum of local ones
(opus-sechzehner-schlupf.md, P4 part 1), so the real right space of a scheme in these profiles is
exactly X_univ of its configuration.  All invariants below are therefore those of the scheme.

Colours are indexed 0, 1, 2 (the colours v_1, v_2, v_3 of the reports).
"""
import sys

MUTATION = ""
for _arg in sys.argv[1:]:
    if _arg.startswith("--mutation="):
        MUTATION = _arg.split("=", 1)[1]

POINTS = list(range(1, 8))
FRAMES = [(a, b, a ^ b) for a in POINTS for b in POINTS if b != a]
FRAME_INDEX = {f: i for i, f in enumerate(FRAMES)}
LINES = sorted({frozenset(f) for f in FRAMES}, key=sorted)
COEFF = (1, 2, 3)          # bit pattern of rho_a in (rho_1, rho_2)


# ---------------------------------------------------------------- linear algebra over F_2
def echelon(rows):
    piv = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v
                break
    return piv


def reduce(v, piv):
    while v:
        h = v.bit_length() - 1
        if h in piv:
            v ^= piv[h]
        else:
            return v
    return 0


def rank(rows):
    return len(echelon(rows))


def nullspace(rows, n):
    """Basis of {x in F_2^n : <x, row> = 0 for all rows} (rows are bit masks of length n)."""
    piv = echelon(rows)
    hs = sorted(piv)
    for h in hs:
        for h2 in hs:
            if h2 != h and (piv[h2] >> h) & 1:
                piv[h2] ^= piv[h]
    out = []
    for f in range(n):
        if f not in piv:
            x = 1 << f
            for h, row in piv.items():
                if (row >> f) & 1:
                    x |= 1 << h
            out.append(x)
    return out


def span_all(basis):
    """All elements of the span of an independent list."""
    out = [0]
    for b in basis:
        out += [x ^ b for x in out]
    return out


def tensor(P, y, m):
    t = 0
    for i in range(3):
        if (P >> i) & 1:
            t |= y << (i * m)
    return t


def popcount(x):
    return bin(x).count("1")


# ---------------------------------------------------------------- configurations
def local_places(frames):
    """(a, P) -> list of place indices with left value P in colour a."""
    out = {}
    for t, f in enumerate(frames):
        for a in range(3):
            out.setdefault((a, f[a]), []).append(t)
    return out


def lambda_space(frames, K):
    """Lambda = {x : x restricted to every (P, a) lies in K_{P,a}} (the Omega-relations)."""
    n = len(frames)
    loc = local_places(frames)
    eqs = []
    for key, pl in loc.items():
        kb = K.get(key, [])
        mask = sum(1 << t for t in pl)
        # the annihilator of K inside F_2^(pl): equations on x restricted to pl
        local_n = len(pl)
        local_basis = []
        for k in kb:
            local_basis.append(sum(1 << i for i, t in enumerate(pl) if (k >> t) & 1))
        ann = nullspace(local_basis, local_n)
        for y in ann:
            eqs.append(sum(1 << pl[i] for i in range(local_n) if (y >> i) & 1))
    return nullspace(eqs, n)


class Model:
    """Universal right space of a configuration and its invariants."""

    def __init__(self, frames, K):
        self.frames = frames
        self.n = n = len(frames)
        self.K = K
        self.loc = local_places(frames)
        gens = []
        for (a, P), kb in K.items():
            for k in kb:
                v = 0
                for t in range(n):
                    if (k >> t) & 1:
                        v ^= COEFF[a] << (2 * t)
                gens.append(v)
        piv = echelon(gens)
        hs = sorted(piv)
        for h in hs:
            for h2 in hs:
                if h2 != h and (piv[h2] >> h) & 1:
                    piv[h2] ^= piv[h]
        free = [j for j in range(2 * n) if j not in piv]
        idx = {j: i for i, j in enumerate(free)}
        image = [0] * (2 * n)
        for j in free:
            image[j] = 1 << idx[j]
        for h, row in piv.items():
            v = row ^ (1 << h)
            img = 0
            while v:
                b = v & -v
                img ^= 1 << idx[b.bit_length() - 1]
                v ^= b
            image[h] = img
        self.rankL = len(piv)
        self.m = len(free)
        self.rho = [(image[2 * t], image[2 * t + 1], image[2 * t] ^ image[2 * t + 1]) for t in range(n)]

    # -- point spaces, profile
    def g(self, a, P):
        return rank([self.rho[t][a] for t in self.loc.get((a, P), [])])

    def colour_profile(self, a):
        """(r_a, w_a, e_a, sum_P dim G_{P,a})."""
        m = self.m
        ends = [tensor(self.frames[t][a], self.rho[t][a], m) for t in range(self.n)]
        r = rank(ends)
        w = rank([self.rho[t][a] for t in range(self.n)])
        gs = sum(self.g(a, P) for P in POINTS)
        return r, w, gs - r, gs

    def local_kernels_exact(self):
        """True if every induced local kernel has the prescribed dimension (no extra local dependency)."""
        for (a, P), pl in self.loc.items():
            if self.g(a, P) != len(pl) - len(self.K.get((a, P), [])):
                return False
        return True

    def injective(self):
        return all(rank([r[0], r[1]]) == 2 for r in self.rho)

    def endpoint_span(self, a):
        return [tensor(self.frames[t][a], self.rho[t][a], self.m) for t in range(self.n)]

    def v0(self):
        return [e for a in range(3) for e in self.endpoint_span(a)]

    def classes(self):
        if MUTATION == "class-wrong":
            return [tensor(self.frames[t][0], self.rho[t][0], self.m) for t in range(self.n)]
        return [tensor(self.frames[t][0], self.rho[t][1], self.m) for t in range(self.n)]

    def t1_t2(self):
        """(rank V_0, sum of colour ranks, rank of V_0 plus the classes)."""
        V0 = self.v0()
        rv = rank(V0)
        rs = sum(rank(self.endpoint_span(a)) for a in range(3))
        return rv, rs, rank(V0 + self.classes())

    # -- Lemma S (S1): sum_a dim(D_a cap F_2^3 (x) U) <= 2 j - 1 + kappa(m - j)
    def s1_lhs(self, U):
        m = self.m
        ub = list(echelon(U).values())
        j = len(ub)
        W = [u << (i * m) for u in ub for i in range(3)]
        tot = 0
        for a in range(3):
            D = self.endpoint_span(a)
            dD = rank(D)
            tot += dD + len(W) - rank(D + W)
        return tot, j


def kappa_bound(j, m):
    """Upper bound for kappa(m - j) = 5(m - j) - R(<3,2,m-j>) under (IH_m)."""
    if j == m:
        return 0
    if m - j in (1, 2):
        return -1
    return 0
