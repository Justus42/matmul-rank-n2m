"""Independent re-check of the rank bound of qpf.cpp on sampled (theta, n) pairs.

Shares no code with the C++ program.  Differences in method: the right factors are taken
in A (x) V^* with the equations T b = 0 added (no basis of X'), the quadric is recomputed
from theta with an own solver and only compared with the class of the C++ one, eps is
carried along every elimination instead of being recomputed from the product, and the
intersection with P^3 is computed with the Zassenhaus sum-intersection method.

  verify.py models.txt sample.txt

For every line C of sample.txt the script recomputes: whether the pair passes Fable's
span test, the Gamma test, chi1, D = dim Omega', dim S, dim(Y0 + W0), base = 27 - dim S
and rmax = dim(Y0 + W0) - 18.  It also checks the structure lemma Z (every chi = 0
solution of an Omega type with zero form value is a product l(z) (x) l(z) (x) eta) on the
sampled thetas.  Exit code 0 iff everything agrees.
"""
import sys

MONO = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
COLS = [(1, 0), (0, 1), (1, 1)]          # binary colours (z0, z1)


def bit(x, k):
    return (x >> k) & 1


def popc(x):
    return bin(x).count("1")


class Basis:
    """GF(2) row echelon basis of python ints, optionally carrying a payload."""

    def __init__(self):
        self.piv = {}

    def add(self, v, pay=0):
        while v:
            h = v.bit_length() - 1
            if h in self.piv:
                pv, pp = self.piv[h]
                v ^= pv
                pay ^= pp
            else:
                self.piv[h] = (v, pay)
                return None
        return pay              # payload of the dependent combination

    def rank(self):
        return len(self.piv)

    def reduce(self, v):
        while v:
            h = v.bit_length() - 1
            if h not in self.piv:
                return v
            v ^= self.piv[h][0]
        return 0


def nullspace(rows, n):
    """basis of {x in F2^n : r.x = 0 for all rows}"""
    piv = {}
    for r in rows:
        for c in sorted(piv, reverse=True):
            if r >> c & 1:
                r ^= piv[c]
        if r:
            c = r.bit_length() - 1
            for k in list(piv):
                if piv[k] >> c & 1:
                    piv[k] ^= r
            piv[c] = r
    free = [f for f in range(n) if f not in piv]
    out = []
    for f in free:
        x = 1 << f
        for c, r in piv.items():
            if r >> f & 1:
                x |= 1 << c
        out.append(x)
    return out


def cross(a, b):
    x = 0
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3
        x |= ((bit(a, j) & bit(b, k)) ^ (bit(a, k) & bit(b, j))) << i
    return x


def col(x, g):                       # A-column of x in A (x) V^* at label g
    return sum(bit(x, i * 6 + g) << i for i in range(3))


def ptimes(p, eta):                  # p (x) eta in A (x) V^*
    r = 0
    for i in range(3):
        if bit(p, i):
            r |= eta << (6 * i)
    return r


def atimes(a, x):                    # a (x) x in A (x) (A (x) V^*), 54 bits
    r = 0
    for i in range(3):
        if bit(a, i):
            r ^= x << (18 * i)
    return r


def product(l0, l1, r0, r1):
    """(l0 z0 + l1 z1) (x) (r1 z0 + r0 z1) as element of (A+A) (x) (X+X)  [l, r: 3 / 18 bits]
    layout: left index (j,i) -> 6, right index (jj,q) -> 36; bit left*36 + right"""
    L = [l0, l1]
    R = [r0, r1]
    v = 0
    for j in range(2):
        for i in range(3):
            if bit(L[j], i):
                for jj in range(2):
                    v ^= R[jj] << ((j * 3 + i) * 36 + jj * 18)
    return v


def epsilon(l0, l1, r0, r1):
    """(l(c) (x) rho(c))_c with l(z) = z0 l0 + z1 l1, rho(z) = z1 r0 + z0 r1"""
    e = 0
    for c, (z0, z1) in enumerate(COLS):
        lc = (l0 if z0 else 0) ^ (l1 if z1 else 0)
        rc = (r0 if z1 else 0) ^ (r1 if z0 else 0)
        e |= atimes(lc, rc) << (54 * c)
    return e


class Model:
    def __init__(self, line):
        head, tt, pl = [s.strip() for s in line.split("|")]
        h = [int(x) for x in head.split()]
        self.c = h[1]
        ps = h[3:] + [0, 0, 0]
        self.pg = [0] * 6
        for g in range(self.c, 6):
            self.pg[g] = ps[g - self.c]
        self.T = [int(x) for x in tt.split()]
        self.planes = int(pl.split()[1])
        self.plane = {2: 1, 4: 2, 16: 4}[self.planes]
        self.Xb = nullspace(self.T, 18)
        self.Tp = {}
        self.L = {}
        for p in range(1, 8):
            rows = []
            for t in self.T:
                z = 0
                for i in range(3):
                    if bit(p, i):
                        z ^= (t >> (6 * i)) & 63
                rows.append(z)
            self.Tp[p] = rows
            self.L[p] = nullspace(rows, 6)
        self.targets = []
        for i in range(3):
            for x in self.Xb:
                self.targets.append(product(1 << i, 0, x, 0) ^ product(0, 1 << i, 0, x))

    def solutions(self, a0, a1):
        """basis of (b0, b1, chi) with T b = 0 and the base equations; 37 bits: b0 | b1<<18 | chi<<36"""
        N = cross(a0, a1)
        rows = []
        for t in self.T:
            rows.append(t)
            rows.append(t << 18)
        for g in range(6):
            for m in range(3):
                for l in range(3):
                    r = 0
                    # coefficient of z^m in l(z) x b_g(z), component l
                    for i in range(3):
                        e = 1 << i
                        # b0 enters with z1, b1 with z0; l = z0 a0 + z1 a1
                        # z0^2: a0 x b1 ; z0 z1: a0 x b0 + a1 x b1 ; z1^2: a1 x b0
                        terms = {0: [(a0, 1)], 1: [(a0, 0), (a1, 1)], 2: [(a1, 0)]}[m]
                        for (a, which) in terms:
                            if bit(cross(a, e), l):
                                r ^= 1 << (which * 18 + i * 6 + g)
                    if bit(self.pg[g], m) and bit(N, l):
                        r ^= 1 << 36
                    rows.append(r)
        if N and popc(N & self.plane) % 2:
            rows.append(1 << 36)
        return nullspace(rows, 37)


def solve_quadric(M, t):
    """q in Sym^2 A^* (x) V (36 bits) with q(p) . eta = t_p . eta for eta in L_p"""
    rows = []
    for p in range(1, 8):
        for eta in M.L[p]:
            r = 0
            for k, (a, b) in enumerate(MONO):
                if bit(p, a) and bit(p, b):
                    r ^= eta << (6 * k)
            rhs = popc(eta & t[p]) % 2
            rows.append(r | (rhs << 36))
    # affine solve: find x with rows . (x,1) = 0
    sol = nullspace(rows, 37)
    for s in sol:
        if bit(s, 36):
            return s & ((1 << 36) - 1)
    return None


def qeval(q, p):
    r = 0
    for k, (a, b) in enumerate(MONO):
        if bit(p, a) and bit(p, b):
            r ^= (q >> (6 * k)) & 63
    return r


def phi(q, a, x):
    """upper lift of q: Phi(a, x) = sum_{i<=j} q_ij . a_i x_j  (x in A (x) V^*)"""
    v = 0
    for k, (i, j) in enumerate(MONO):
        if bit(a, i):
            v ^= popc(((q >> (6 * k)) & 63) & ((x >> (6 * j)) & 63)) % 2
    return v


def check(M, t, code):
    # an own quadric for theta (only needed for the form values)
    q = solve_quadric(M, t)
    if q is None:
        return "no quadric"
    for p in range(1, 8):
        span = Basis()
        for r in M.Tp[p]:
            span.add(r)
        if span.reduce(qeval(q, p) ^ t[p]) != 0:
            return "quadric does not reproduce theta"
    axes = [1 << i for i in range(3) if not bit(M.plane, i)]
    nN = 1 << len(axes)
    n = []
    for k in range(3):
        v = (code // (nN ** k)) % nN
        n.append(sum(axes[s] for s in range(len(axes)) if bit(v, s)))
    Np = {}
    for p in range(1, 8):
        Np[p] = nullspace(M.Tp[p] + [t[p]], 6)
    S0Y, S0O = [], []         # lists of (product, eps)
    reps = []                 # (N, product, eps)
    zbad = 0
    for a0 in range(8):
        for a1 in range(8):
            if not (a0 or a1):
                continue
            N = cross(a0, a1)
            # form signature: z0^2 Phi(a0,b1), z0z1 Phi(a0,b0)+Phi(a1,b1), z1^2 Phi(a1,b0)
            gens = M.solutions(a0, a1)
            items = []
            for s in gens:
                b0, b1, chi = s & 0x3FFFF, (s >> 18) & 0x3FFFF, s >> 36
                sig = chi | phi(q, a0, b1) << 1 | (phi(q, a0, b0) ^ phi(q, a1, b1)) << 2 | phi(q, a1, b0) << 3
                items.append((sig, s))
            # kernel of the signature map on the solution space
            m = len(items)
            rows = []
            for k in range(4):
                r = 0
                for idx, (sig, s) in enumerate(items):
                    if bit(sig, k):
                        r |= 1 << idx
                rows.append(r)
            ker = nullspace(rows, m)

            def comb(mask):
                s = 0
                for idx in range(m):
                    if bit(mask, idx):
                        s ^= items[idx][1]
                return s
            zero = [comb(x) for x in ker]
            for s in zero:
                b0, b1 = s & 0x3FFFF, (s >> 18) & 0x3FFFF
                (S0O if N else S0Y).append((product(a0, a1, b0, b1), epsilon(a0, a1, b0, b1)))
            if N:
                nu = sum((popc(n[k] & N) % 2) << k for k in range(3))
                want_sig = 1 | nu << 1
                # affine solve: signature = want_sig
                rows2 = []
                for k in range(4):
                    r = 0
                    for idx, (sig, s) in enumerate(items):
                        if bit(sig, k):
                            r |= 1 << idx
                    rows2.append(r | (bit(want_sig, k) << m))
                sol = [x for x in nullspace(rows2, m + 1) if bit(x, m)]
                if sol:
                    s = comb(sol[0] & ((1 << m) - 1))
                    b0, b1 = s & 0x3FFFF, (s >> 18) & 0x3FFFF
                    reps.append((N, product(a0, a1, b0, b1), epsilon(a0, a1, b0, b1)))
                # structure lemma Z
                Lb0, Lb1 = Basis(), Basis()
                for x in M.L[a0]:
                    Lb0.add(x)
                for x in M.L[a1]:
                    Lb1.add(x)
                Z = Basis()
                for s in zero:
                    Z.add(product(a0, a1, s & 0x3FFFF, (s >> 18) & 0x3FFFF))
                Qs = Basis()
                for eta in range(1, 64):
                    if Lb0.reduce(eta) == 0 and Lb1.reduce(eta) == 0:
                        pr = product(a0, a1, ptimes(a1, eta), ptimes(a0, eta))
                        if Z.reduce(pr) == 0:
                            Qs.add(pr)
                if Qs.rank() != Z.rank():
                    zbad += 1

    def span_rank(vs):
        b = Basis()
        for v in vs:
            b.add(v)
        return b.rank()
    tg = M.targets
    # Fable's span test
    allv = [x[0] for x in S0Y] + [x[0] for x in S0O] + [x[1] for x in reps]
    fable = span_rank(allv + tg) == span_rank(allv)
    Nspan = Basis()
    for r in reps:
        Nspan.add(r[0])
    chi1 = len(reps) - Nspan.rank()
    res = {"fable": fable, "chi1": chi1, "zbad": zbad}
    if not fable:
        return res
    # P0: S0O + combinations of reps with sum N = 0  (carry (product, eps))
    P0 = list(S0O)
    rows = []
    for k in range(3):
        r = 0
        for idx, rp in enumerate(reps):
            if bit(rp[0], k):
                r |= 1 << idx
        rows.append(r)
    for x in nullspace(rows, len(reps)):
        pr, ep = 0, 0
        for idx, rp in enumerate(reps):
            if bit(x, idx):
                pr ^= rp[1]
                ep ^= rp[2]
        P0.append((pr, ep))
    gamma_v = [x[0] for x in P0] + [x[0] for x in S0Y]
    res["gamma"] = span_rank(gamma_v + tg) == span_rank(gamma_v)
    # Y_max: graph pairs for every point, colour and label of Np
    Ymax = []
    for p in range(1, 8):
        for c in range(3):
            others = [u for u in range(3) if u != c]
            for eta in Np[p]:
                b = ptimes(p, eta)
                for s in range(2):
                    ka = [1, 0] if others[s] == 1 else ([0, 1] if others[s] == 0 else [1, 1])
                    kb = [1, 0] if others[1 - s] == 1 else ([0, 1] if others[1 - s] == 0 else [1, 1])
                    # form vanishing at colour u: u=(1,0) -> z1 ; u=(0,1) -> z0 ; u=(1,1) -> z0+z1
                    # l = kappa_a(z) p ; rho = kappa_b(z) b  with rho(z) = z1 r0 + z0 r1
                    l0, l1 = (p if ka[0] else 0), (p if ka[1] else 0)
                    r1, r0 = (b if kb[0] else 0), (b if kb[1] else 0)
                    Ymax.append((product(l0, l1, r0, r1), epsilon(l0, l1, r0, r1)))

    def ziel_part(items):
        """w with tau(w) in span(items): kernel of eps, read the (j=0, jj=0) block"""
        b = Basis()
        out = []
        for pr, ep in items:
            dep = b.add(ep, pr)
            if dep is not None:
                # dep: a combination of the items with eps = 0, i.e. a target tau(w)
                w = 0
                for i in range(3):
                    blk = (dep >> (i * 36)) & 0x3FFFF
                    w |= blk << (18 * i)
                out.append(w)
        return out
    Y0 = ziel_part(Ymax)
    W0 = ziel_part(P0)
    dYW = span_rank(Y0 + W0)
    res["dYW"] = dYW
    res["rmax"] = dYW - 18
    # Eps = eps(P0); slots
    eps_list = [x[1] for x in P0]
    slots = []
    for p in range(1, 8):
        for c in range(3):
            for eta in Np[p]:
                slots.append(atimes(p, ptimes(p, eta)) << (54 * c))
    dE = span_rank(eps_list)
    res["D"] = span_rank(eps_list + slots) - dE
    # Zassenhaus: rows (a | a) for a in Eps, (b | 0) for b in slots; vectors with zero left part give Eps cap P3
    SH = 162
    zb = Basis()
    for a in eps_list:
        zb.add(a << SH | a)
    for s in slots:
        zb.add(s << SH)
    inter = [v for (v, _) in zb.piv.values() if (v >> SH) == 0]
    sig = []
    for v in inter:
        s = 0
        for c in range(3):
            s ^= (v >> (54 * c)) & ((1 << 54) - 1)
        sig.append(s)
    res["S"] = span_rank(sig)
    res["base"] = 27 - res["S"]
    return res


def main():
    models = {}
    for line in open(sys.argv[1]):
        if line.strip():
            parts = line.split("|")
            models[" ".join(parts[0].split()) + " | " + " ".join(parts[1].split())] = Model(line)
    bad = n = zb = 0
    for line in open(sys.argv[2]):
        if not line.startswith("C "):
            continue
        parts = line[2:].split("|")
        head = " ".join(parts[0].split()) + " | " + " ".join(parts[1].split())
        t = [0] + [int(x) for x in parts[2].split()[1:]]
        code = int(parts[3].split()[1])
        f = parts[4].split()
        want = {f[i]: int(f[i + 1]) for i in range(0, len(f), 2)}
        r = check(models[head], t, code)
        n += 1
        if isinstance(r, str):
            print("FAIL", head, r)
            bad += 1
            continue
        zb += r["zbad"]
        ok = r["fable"] and r.get("gamma", False)
        for k, kk in (("chi1", "chi1"), ("D", "D"), ("S", "S"), ("YW", "dYW"), ("base", "base"), ("rmax", "rmax")):
            if r.get(kk) != want[k]:
                ok = False
        if not ok:
            print("DIFF", line.strip(), r)
            bad += 1
    print("sampled pairs %d, differences %d, structure lemma Z violations %d" % (n, bad, zb))
    sys.exit(1 if bad or zb or n == 0 else 0)


main()
