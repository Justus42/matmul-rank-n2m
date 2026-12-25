"""Independent re-check of the Q feature test (qmerk.cpp).

Shares no code with the C++ program.  Differences in method: the right factors are
parametrised on a basis of X' = ker T, the value of the form on a chi = 1 type is carried
by three extra unknowns, the forced form class is recomputed here (another representative
of the same class), and the pure dimension is computed as a rank of tensors.

  verify.py models.txt u2.txt u3.txt sample.txt

Checks (exit code 0 iff all hold):
  V1  the test accepts consistent data: zero form, forms from the relation table and
      alternating forms c x G_g pass for exactly one n, the predicted one
  V2  forced form classes (B* = 29 - u): histogram over n equal to the C++ line
  V3  sampled candidates of the enumerated classes: theta <-> q, pure dimension, best count
  V4  pure dimension formula B* - nu + r' against the tensor rank on random functionals
  V5  table structure: sigma, B*, P1T; the moving rank-one label has a quadric with two
      distinct binary roots
  V6  shape of the admissible types as written in the report
"""
import sys, random

MONO = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]

def insert(basis, v):
    while v:
        h = v.bit_length() - 1
        if h in basis:
            v ^= basis[h]
        else:
            basis[h] = v
            return True
    return False

def member(basis, v):
    while v:
        h = v.bit_length() - 1
        if h not in basis:
            return False
        v ^= basis[h]
    return True

def residue(basis, v):
    """canonical residue modulo the span (a linear map)"""
    r = 0
    while v:
        h = v.bit_length() - 1
        if h in basis:
            v ^= basis[h]
        else:
            r |= 1 << h
            v ^= 1 << h
    return r

def nullspace(rows, n):
    m = []
    for r in rows:
        for c, pr in m:
            if r >> c & 1:
                r ^= pr
        if r:
            c = (r & -r).bit_length() - 1
            m = [(c2, (pr ^ r) if pr >> c & 1 else pr) for c2, pr in m]
            m.append((c, r))
    piv = {c for c, _ in m}
    sols = []
    for f in range(n):
        if f in piv:
            continue
        x = 1 << f
        for c, r in m:
            if r >> f & 1:
                x |= 1 << c
        sols.append(x)
    return sols

def par(x):
    return bin(x).count("1") & 1

def cross(a, b):
    a0, a1, a2 = a & 1, a >> 1 & 1, a >> 2 & 1
    b0, b1, b2 = b & 1, b >> 1 & 1, b >> 2 & 1
    return (a1 & b2 ^ a2 & b1) | (a2 & b0 ^ a0 & b2) << 1 | (a0 & b1 ^ a1 & b0) << 2

def col(x, g):
    return sum(((x >> (6 * i + g)) & 1) << i for i in range(3))

def tensor(A, B):
    r = 0
    for j, a in enumerate(A):
        for i in range(3):
            if a >> i & 1:
                for jj, b in enumerate(B):
                    r ^= b << ((j * 3 + i) * 36 + jj * 18)
    return r

class Model:
    def __init__(self, line):
        head, ts, pl = [s.strip() for s in line.split("|")[:3]]
        h = head.split()
        self.head = head + " | " + ts
        self.B, self.c = int(h[0]), int(h[1])
        self.ps = [int(x) for x in h[3:]]
        self.T = [int(x) for x in ts.split()]
        self.planes = int(pl.split()[1])
        self.pfull = [0] * self.c + self.ps
        self.X = nullspace(self.T, 18)
        assert len(self.X) == 15
        self.u = 2 if self.planes else 3
        self.j = {0: None, 2: 0, 4: 1, 16: 2}[self.planes]
        self.plane = 0 if self.j is None else 1 << self.j
    def Tp(self, p):
        out = []
        for t in self.T:
            z = 0
            for i in range(3):
                if p >> i & 1:
                    z ^= (t >> (6 * i)) & 63
            out.append(z)
        return out
    def Lp(self, p):
        return nullspace(self.Tp(p), 6)
    def TS(self):
        b = {}
        for p in range(1, 8):
            for v in self.Tp(p):
                insert(b, v)
        return b

def qeval(q, p):
    r = 0
    for k, (i, j) in enumerate(MONO):
        if (p >> i & 1) and (p >> j & 1):
            r ^= (q >> (6 * k)) & 63
    return r

def pure_tensor(p, eta):
    """p^2 (x) eta as a functional on quadrics (36 bits)"""
    row = 0
    for k, (i, j) in enumerate(MONO):
        if (p >> i & 1) and (p >> j & 1):
            row ^= eta << (6 * k)
    return row

def p1t(M):
    b = {}
    for t in M.T:
        for k in range(3):
            q = 0
            for i in range(3):
                q ^= ((t >> (6 * i)) & 63) << (6 * MONO.index((min(i, k), max(i, k))))
            insert(b, q)
    return b

def bstar_rows(M, t=None):
    rows = []
    for p in range(1, 8):
        for eta in (M.Lp(p) if t is None else nullspace(M.Tp(p) + [t[p]], 6)):
            rows.append(pure_tensor(p, eta))
    return rows

def rank(vs):
    b = {}
    for v in vs:
        insert(b, v)
    return len(b)

def upper_lift(q):
    Phi = 0
    for k, (i, j) in enumerate(MONO):
        Phi ^= ((q >> (6 * k)) & 63) << ((i * 3 + j) * 6)
    return Phi

def bilin_row(Phi, a):
    m = 0
    for i in range(3):
        if a >> i & 1:
            m ^= (Phi >> (i * 18)) & ((1 << 18) - 1)
    return m

def solve(rows_rhs, n):
    eqs = [m | (r << n) for m, r in rows_rhs]
    for s in nullspace(eqs, n + 1):
        if s >> n & 1:
            return s & ((1 << n) - 1)
    return None

def type_data(M, a0, a1, Phi):
    """chi = 0 solutions and, for every value nu of the three coefficients of
    Phi(l(z), rho(z)), one chi = 1 solution (if any)"""
    X = M.X
    nb = 15
    N = cross(a0, a1)
    rows = []
    for g in range(6):
        cols0 = [col(x, g) for x in X]
        for m in range(3):
            for l in range(3):
                row = 0
                for q in range(nb):
                    y = cols0[q]
                    w0 = [0, cross(a0, y), cross(a1, y)]
                    w1 = [cross(a0, y), cross(a1, y), 0]
                    if w0[m] >> l & 1:
                        row |= 1 << q
                    if w1[m] >> l & 1:
                        row |= 1 << (nb + q)
                if (M.pfull[g] >> m & 1) and (N >> l & 1):
                    row |= 1 << (2 * nb)
                rows.append(row)
    chi_ok = N != 0 and not (M.plane and par(N & M.plane))
    r0 = bilin_row(Phi, a0)
    r1 = bilin_row(Phi, a1)
    e = [0, 0, 0]
    for q in range(nb):
        x = X[q]
        if par(r0 & x):
            e[0] |= 1 << (nb + q)
            e[1] |= 1 << q
        if par(r1 & x):
            e[2] |= 1 << q
            e[1] |= 1 << (nb + q)
    for k in range(3):
        e[k] |= 1 << (2 * nb + 1 + k)
    def dec(sol):
        b0 = b1 = 0
        for q in range(nb):
            if sol >> q & 1:
                b0 ^= X[q]
            if sol >> (nb + q) & 1:
                b1 ^= X[q]
        return b0, b1
    nv = 2 * nb + 4
    base = rows + e
    chi0 = [dec(s) for s in nullspace(base + [1 << (2 * nb)] + [1 << (2 * nb + 1 + k) for k in range(3)], nv)]
    extras = {}
    if chi_ok:
        for nu in range(8):
            cons = [(1 << (2 * nb), 1)] + [(1 << (2 * nb + 1 + k), (nu >> k) & 1) for k in range(3)]
            s = solve([(r, 0) for r in base] + cons, nv)
            if s is not None:
                extras[nu] = dec(s)
    return chi0, extras, N

def targets(M):
    tg = []
    for p in range(3):
        for y in M.X:
            tg.append(tensor((1 << p, 0), (y, 0)) ^ tensor((0, 1 << p), (0, y)))
    return tg

def run_form(M, Phi):
    """histogram {dim(targets cap span): number of n} and the list of passing n"""
    S0 = {}
    ex = []
    for a0 in range(8):
        for a1 in range(8):
            if not (a0 or a1):
                continue
            chi0, extras, N = type_data(M, a0, a1, Phi)
            for b0, b1 in chi0:
                if b0 or b1:
                    insert(S0, tensor((a0, a1), (b0, b1)))
            if extras:
                ex.append((N, {nu: residue(S0, 0) for nu in extras}, (a0, a1), extras))
    ex = [(N, {nu: residue(S0, tensor(A, b)) for nu, b in extras.items()}) for N, _, A, extras in ex]
    res = [x for x in (residue(S0, t) for t in targets(M)) if x]
    axes = [1 << i for i in range(3) if i != M.j]
    nn = 1 << len(axes)
    hist = {}
    passing = []
    for code in range(nn ** 3):
        n = []
        for k in range(3):
            v = (code // nn ** k) % nn
            n.append(sum(axes[t] for t in range(len(axes)) if v >> t & 1))
        sp = {}
        for N, extras in ex:
            nu = sum(par(n[k] & N) << k for k in range(3))
            if nu in extras and extras[nu]:
                insert(sp, extras[nu])
        miss = 0
        for x in res:
            if not member(sp, x):
                insert(sp, x)
                miss += 1
        hist[45 - miss] = hist.get(45 - miss, 0) + 1
        if miss == 0:
            passing.append(tuple(n))
    return hist, passing

def fail(msg):
    print("FAIL:", msg)
    sys.exit(1)

def main():
    models_path, u2_path, u3_path, sample_path = sys.argv[1:5]
    random.seed(20261224)
    models = [Model(l) for l in open(models_path) if l.strip()]
    by_head = {m.head: m for m in models}
    assert len(models) == 228

    # V5: table structure
    tables = {}
    r1count = 0
    for m in models:
        key = tuple(m.T)
        sg = 9 - len(p1t(m))
        bs = rank(bstar_rows(m))
        if bs != m.B:
            fail("B* of " + m.head)
        tables.setdefault(key, set()).add((m.c, m.B, sg, m.planes != 0))
        if m.planes:
            # moving label lam with e_i^* (x) lam in T for both i != j
            tb = {}
            for t in m.T:
                insert(tb, t)
            lams = [lam for lam in range(1, 64) if all(member(tb, lam << (6 * i)) for i in range(3) if i != m.j)]
            if len(lams) != 1 or lams[0] >> m.c == 0:
                fail("rank-one transporter of " + m.head)
            lam = lams[0]
            p = 0
            for g in range(6):
                if lam >> g & 1:
                    p ^= m.pfull[g]
            if p not in (2, 3, 6):          # z0 z1, z0 (z0+z1), z1 (z0+z1)
                fail("quadric of the rank-one label of " + m.head)
            if sg != 1:
                fail("sigma of " + m.head)
            r1count += 1
        elif sg != 0:
            fail("sigma of " + m.head)
    if len(tables) != 11 or r1count != 54 or any(len(v) != 1 for v in tables.values()):
        fail("table structure")
    print("V5 tables %d, models with a moving rank-one transporter %d: sigma = 1 there, 0 elsewhere; its quadric has two distinct binary roots" % (len(tables), r1count))

    # V1: consistent data pass for exactly the predicted n
    picks = []
    seen = set()
    for m in models:
        key = (tuple(m.T), m.u)
        if key not in seen and (m.planes or m.B == 26):
            seen.add(key)
            picks.append(m)
    picks = [m for m in picks if m.planes] + [m for m in picks if not m.planes][:2]
    nforms = 0
    for m in picks:
        zero = [0, 0, 0]
        hist, passing = run_form(m, 0)
        if passing != [tuple(zero)]:
            fail("zero form on " + m.head)
        nforms += 1
        gens = sorted(p1t(m).values())
        for q in gens[:3] + [gens[0] ^ gens[-1]]:
            hist, passing = run_form(m, upper_lift(q))
            if len(passing) != 1:
                fail("relation-table form on " + m.head)
            nforms += 1
        for trial in range(6):
            c = random.randrange(1, 8)
            g = random.randrange(6)
            Phi = 0
            for i in range(3):
                for jj in range(3):
                    if par(c & cross(1 << i, 1 << jj)):
                        Phi |= 1 << ((i * 3 + jj) * 6 + g)
            cm = c & ~m.plane
            want = tuple(cm if (m.pfull[g] >> k) & 1 else 0 for k in range(3))
            hist, passing = run_form(m, Phi)
            if passing != [want]:
                fail("alternating form on %s: %s instead of %s" % (m.head, passing, want))
            nforms += 1
    print("V1 consistent forms accepted for exactly the predicted n: %d forms on %d models" % (nforms, len(picks)))

    # V2: forced classes
    def parse(path):
        d = {}
        for l in open(path):
            if l.startswith("S ") or not l.strip():
                continue
            f = [s.strip() for s in l.split("|")]
            d[f[0] + " | " + f[1]] = f[2:]
        return d
    out = {2: parse(u2_path), 3: parse(u3_path)}
    nforced = 0
    for m in models:
        if m.B != 29 - m.u:
            continue
        f = out[m.u].get(m.head)
        if f is None or not any(x.startswith("forced") for x in f):
            fail("no forced line for " + m.head)
        ann = nullspace(bstar_rows(m), 36)
        b = dict(p1t(m))
        extra = [q for q in ann if insert(b, q)]
        if len(extra) != 1:
            fail("forced class not unique " + m.head)
        # another representative of the same class
        q = extra[0] ^ sorted(p1t(m).values())[nforced % len(p1t(m))]
        hist, passing = run_form(m, upper_lift(q))
        hs = "hist " + " ".join("%d:%d" % kv for kv in sorted(hist.items()))
        want = [x for x in f if x.startswith("hist")][0]
        bp = [x for x in f if x.startswith("best")][0]
        if hs != want or bp != "best %d pass %d" % (max(hist), len(passing)):
            fail("forced class of %s: %s vs %s" % (m.head, hs, want))
        nforced += 1
    print("V2 forced form classes recomputed with another representative: %d models, all histograms equal" % nforced)

    # V3: sampled candidates
    nsamp = 0
    for l in open(sample_path):
        if not l.startswith("C "):
            continue
        f = [s.strip() for s in l[2:].split("|")]
        m = by_head[f[0] + " | " + f[1]]
        t = [0] + [int(x) for x in f[2].split()[1:]]
        q = int(f[3].split()[1], 16)
        best = int(f[4].split()[1])
        for p in range(1, 8):
            b = {}
            for v in m.Tp(p):
                insert(b, v)
            if not member(b, qeval(q, p) ^ t[p]):
                fail("theta/q mismatch in sample")
        if rank(bstar_rows(m, t)) != 29 - m.u:
            fail("pure dimension in sample")
        hist, passing = run_form(m, upper_lift(q))
        if max(hist) != best:
            fail("sample best count %s: %d vs %d" % (l.strip(), max(hist), best))
        nsamp += 1
    if nsamp < 40:
        fail("too few samples")
    print("V3 sampled candidates recomputed: %d, all best counts equal" % nsamp)

    # V4: pure dimension formula
    nform = 0
    for m in picks:
        ts = m.TS()
        for trial in range(300):
            t = [0] * 8
            for p in range(1, 8):
                if random.random() < 0.6:
                    t[p] = random.randrange(64)
            nu = 0
            hb = dict(ts)
            r = 0
            for p in range(1, 8):
                b = {}
                for v in m.Tp(p):
                    insert(b, v)
                if not member(b, t[p]):
                    nu += 1
                if insert(hb, t[p]):
                    r += 1
            if rank(bstar_rows(m, t)) != m.B - nu + r:
                fail("pure dimension formula")
            nform += 1
    print("V4 pure dimension = B* - nu + r' on %d random functionals" % nform)

    # V6: shape of the admissible types (formulas of the report, section 1.5)
    ntypes = 0
    for m in picks:
        pk = [sum(((m.pfull[g] >> k) & 1) << g for g in range(6)) for k in range(3)]   # p^k in V^*
        def at(a, eta):                       # a (x) eta in A (x) V^*
            return sum(eta << (6 * i) for i in range(3) if a >> i & 1)
        def label(x, a):                      # eta with x = a (x) eta, or None
            i = (a & -a).bit_length() - 1
            eta = (x >> (6 * i)) & 63
            return eta if at(a, eta) == x else None
        for a0 in range(8):
            for a1 in range(8):
                if not (a0 or a1):
                    continue
                chi0, extras, N = type_data(m, a0, a1, 0)
                if N == 0:                    # Y: l(z) = kappa(z) p, b_s = p (x) eta_s with eta_s in L_p
                    p = a0 or a1
                    Lb = {}
                    for e in m.Lp(p):
                        insert(Lb, e)
                    for b0, b1 in chi0:
                        e0, e1 = label(b0, p), label(b1, p)
                        if e0 is None or e1 is None or not member(Lb, e0) or not member(Lb, e1):
                            fail("Y type shape")
                    if len(chi0) != 2 * len(Lb):
                        fail("Y type dimension")
                else:                         # Omega, chi = 0: b1 = a0 (x) eta, b0 = a1 (x) eta
                    for b0, b1 in chi0:
                        e = label(b0, a1)
                        if e is None or b1 != at(a0, e):
                            fail("Omega type shape, chi = 0")
                    if 0 in extras:           # chi = 1: b1 = a0 (x) (eta + p^1) + a1 (x) p^0, b0 = a0 (x) p^2 + a1 (x) eta
                        b0, b1 = extras[0]
                        e = label(b0 ^ at(a0, pk[2]), a1)
                        if e is None or b1 != at(a0, e ^ pk[1]) ^ at(a1, pk[0]):
                            fail("Omega type shape, chi = 1")
                ntypes += 1
    print("V6 shape of the admissible types (Y, Omega with chi = 0 and chi = 1) on %d left factors" % ntypes)
    print("verify: all checks passed")

if __name__ == "__main__":
    main()
