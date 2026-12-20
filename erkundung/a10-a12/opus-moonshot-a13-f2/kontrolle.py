"""Negative control: the binary schemes of length 5m-1 for m = 16, 17, 18 (A-shape, |Omega| = m+1).
Compute the quantities of the descent (codex-astra-a11-a12-f2.md sections 2-5) directly from
the data and run the descent of section 3 until no two right spaces of one colour meet.
Python 3.10+, stdlib.  Conventions as in opus-c12-resttest/kriterium.py:
term (u, v): a, b = columns of u (in F2^3), p, q = rows of v (in F2^m);
colour 0: point a, right q; colour 1: point b, right p; colour 2: point a+b, right p+q.
"""
import json, sys
from fractions import Fraction
from itertools import product, permutations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FILES = ['erkundung/katalog-export/bausteine/3x2x16-r79-gf2-binaryTerms16.json',
         'erkundung/katalog-export/bausteine/3x2x17-r84-gf2-terms17.json',
         'erkundung/katalog-export/bausteine/3x2x18-r89-gf2-binaryTerms18.json']


def f2(x):
    f = Fraction(str(x))
    if f.denominator % 2 == 0:
        raise ValueError
    return f.numerator % 2


def load(path):
    d = json.loads((ROOT / path).read_text())
    terms = d.get('products') or d.get('summanden')
    m = len(terms[0]['v'][0])
    out = []
    for t in terms:
        u = [[f2(x) for x in r] for r in t['u']]
        v = [[f2(x) for x in r] for r in t['v']]
        a = sum(u[i][0] << i for i in range(3))
        b = sum(u[i][1] << i for i in range(3))
        p = sum(v[0][j] << j for j in range(m))
        q = sum(v[1][j] << j for j in range(m))
        out.append((a, b, p, q))
    return m, out


class Basis:
    """Incremental F2 basis with pivot = highest bit."""
    def __init__(self, rows=()):
        self.b = {}
        for r in rows:
            self.add(r)

    def reduce(self, x):
        while x:
            h = x.bit_length()
            if h in self.b:
                x ^= self.b[h]
            else:
                break
        return x

    def add(self, x):
        x = self.reduce(x)
        if x:
            self.b[x.bit_length()] = x
            return True
        return False

    def __len__(self):
        return len(self.b)


def rank(rows):
    return len(Basis(rows))


def kernel(rows):
    """Basis of {lambda : sum lambda_i rows_i = 0} as bitmasks over indices."""
    basis, ker = {}, []
    for i, x in enumerate(rows):
        mask = 1 << i
        while x and x.bit_length() in basis:
            y, my = basis[x.bit_length()]
            x ^= y
            mask ^= my
        if x:
            basis[x.bit_length()] = (x, mask)
        else:
            ker.append(mask)
    return ker


def intersect(U, W):
    """Intersection of spans of lists U, W (ints)."""
    rows = list(U) + list(W)
    res = []
    for lam in kernel(rows):
        x = 0
        for i in range(len(U)):
            if lam >> i & 1:
                x ^= U[i]
        if x:
            res.append(x)
    return Basis(res)


def tensor(x, y, m):
    return sum(y << (m * i) for i in range(3) if x >> i & 1)


class Datum:
    """m, positions (line frame data), V (list spanning), all as F2 data."""
    def __init__(self, m, pos, Vrows):
        self.m, self.pos, self.V = m, pos, Vrows

    def endpoints(self, t):
        a, b, p, q = t
        return [(a, q), (b, p), (a ^ b, p ^ q)]

    def report(self, tag):
        m, pos = self.m, self.pos
        k = len(pos)
        Vb = Basis(self.V)
        dimV = len(Vb)
        classes = [tensor(b, q, m) for a, b, p, q in pos]
        full = Basis(self.V)
        indep = all(full.add(c) for c in classes)
        T = [[tensor(P, R, m) for P, R in [self.endpoints(t)[c]]] for t in pos for c in range(3)]
        Tc = [[tensor(*self.endpoints(t)[c], m) for t in pos] for c in range(3)]
        r = [rank(x) for x in Tc]
        tot = rank(sum(Tc, []))
        Dsp = [{} for _ in range(3)]
        for t in pos:
            for c, (P, R) in enumerate(self.endpoints(t)):
                Dsp[c].setdefault(P, []).append(R)
        Dd = [{P: rank(v) for P, v in Dsp[c].items()} for c in range(3)]
        w = [rank(sum(Dsp[c].values(), [])) for c in range(3)]
        Dplus = [sum(Dd[c].values()) for c in range(3)]
        e = [Dplus[c] - r[c] for c in range(3)]
        wall = rank([R for c in range(3) for v in Dsp[c].values() for R in v])
        l = m - wall
        meets = []
        for c in range(3):
            pts = sorted(Dsp[c])
            for i, P in enumerate(pts):
                for Q in pts[i + 1:]:
                    I = intersect(Dsp[c][P], Dsp[c][Q])
                    if len(I):
                        meets.append((c, P, Q, next(iter(I.b.values()))))
        print(f"[{tag}] m={m} k={k} dimV={dimV} (3m-k={3*m-k}) classes independent mod V: {indep}")
        print(f"   r_c={r} sum={sum(r)} rank of all={tot} directness defect={sum(r)-tot} (allowed <= k-m-1={k-m-1})"
              f" w_c={w} defects r-w={[r[c]-w[c] for c in range(3)]} D_c^+={Dplus} e_c={e} l={l}")
        print(f"   bound k<=3w_c-r_c: {[3*w[c]-r[c] for c in range(3)]}; "
              f"points per colour {[len(Dsp[c]) for c in range(3)]}; pairwise meets {len(meets)}")
        return dict(k=k, r=r, w=w, e=e, l=l, D=sum(Dplus), meets=meets, Dsp=Dsp, indep=indep)

    def descend(self, c, P, Q, u):
        """Project W modulo u, keep a maximal set of positions whose classes stay independent."""
        m = self.m
        h = u.bit_length() - 1

        def pr(y):
            if y >> h & 1:
                y ^= u
            return (y & ((1 << h) - 1)) | ((y >> (h + 1)) << h)

        def prt(x):  # tensor in A (x) W
            return sum(pr((x >> (m * i)) & ((1 << m) - 1)) << ((m - 1) * i) for i in range(3))
        V2 = [prt(x) for x in self.V]
        tdim = len(Basis(self.V)) - rank(V2)
        newpos = [(a, b, pr(p), pr(q)) for a, b, p, q in self.pos]
        full = Basis(V2)
        keep = []
        for t in newpos:
            if full.add(tensor(t[1], t[3], m - 1)):
                keep.append(t)
        for a, b, p, q in keep:
            assert p and q and p ^ q, "an endpoint vanished"
        print(f"   descent: colour {c}, points {P},{Q}, t={tdim}, k'={len(keep)} (k-3+t={len(self.pos)-3+tdim})")
        return Datum(m - 1, keep, V2)


def relations(d):
    """b = dim ker(positions -> direct sum of the local right spaces); B spaces, S, M."""
    m, pos = d.m, d.pos
    k = len(pos)
    # coordinates: for each (colour, point) block a copy of F2^m
    blocks = {}
    rows = []
    for t in pos:
        x = 0
        for c, (P, R) in enumerate(d.endpoints(t)):
            idx = blocks.setdefault((c, P), len(blocks))
            x |= R << (m * idx)
        rows.append(x)
    ker = kernel(rows)
    b = len(ker)
    cols = [sum((lam >> j & 1) << i for i, lam in enumerate(ker)) for j in range(k)]
    B = {}
    for j, t in enumerate(pos):
        for c, (P, R) in enumerate(d.endpoints(t)):
            B.setdefault((P, c), []).append(cols[j])
    Bdim = {key: rank(v) for key, v in B.items()}
    S = sum(Bdim.values())
    lines = sorted({tuple(sorted((x, y, x ^ y))) for x in range(1, 8) for y in range(1, 8) if x != y})
    Mcap = 0
    for L in lines:
        for s in permutations(range(3)):
            spaces = [B.get((P, c), []) for P, c in zip(L, s)]
            I = Basis(spaces[0])
            I = intersect(list(I.b.values()), spaces[1]) if len(I) else Basis()
            I = intersect(list(I.b.values()), spaces[2]) if len(I) else Basis()
            Mcap += len(I)
    # omissions per relation
    om = []
    for lam in range(1, 1 << b):
        zero_lines = []
        for L in lines:
            js = [j for j, t in enumerate(pos) if tuple(sorted((t[0], t[1], t[0] ^ t[1]))) == L]
            if js and all(bin(cols[j] & lam).count("1") % 2 == 0 for j in js):
                zero_lines.append(L)
            if not js:
                zero_lines.append(L)
        om.append(len(zero_lines))
    linecount = {}
    for t in pos:
        L = tuple(sorted((t[0], t[1], t[0] ^ t[1])))
        linecount[L] = linecount.get(L, 0) + 1
    # N: positions left after merging equal frames = sum of column ranks per frame
    frames = {}
    for j, t in enumerate(pos):
        a_, b_, p_, q_ = t
        frames.setdefault((a_, b_, a_ ^ b_), []).append(cols[j])
    N = sum(rank(v) for v in frames.values())
    # feed the B data into the independent frame test of rahmen.py (positive control)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import rahmen
    def mask(vs):
        sp = Basis(vs)
        if len(sp) == 0:
            return 0
        if len(sp) == 2:
            return 7
        v = next(iter(sp.b.values()))
        return 1 << (v - 1)
    types = {P: tuple(mask(B.get((P, c), [])) for c in range(3)) for P in range(1, 8)}
    om2, cap, bad = 0, 0, False
    for L in rahmen.LINES:
        o, cp = rahmen.line_data(*(types[P] for P in L))
        bad |= bool(om2 & o)
        om2 |= o
        cap += cp
    cost = tuple(sum(rahmen.DIM[x] for x in types[P]) for P in range(1, 8))
    if b == 2:
        print(f"   rahmen.py on these B spaces: cost per point {cost}, double omission {bad}, capacity {cap}")
    print(f"   N after merging equal frames = {N}")
    print(f"   relations: b={b} S={S} (7b={7*b}) M={Mcap} need N>=S-3*b/2 -> {S - (3*b)//2}; "
          f"lines omitted per nonzero relation (max over relations) {max(om) if om else '-'}; "
          f"positions per line {sorted(linecount.values())}")
    return b, S, Mcap


def main():
    for f in FILES:
        m, terms = load(f)
        omega = [t for t in terms if t[0] and t[1] and t[0] != t[1]]
        V = []
        for a, b, p, q in terms:
            V += [tensor(a, q, m), tensor(b, p, m), tensor(a ^ b, p ^ q, m)]
        print(f"=== {Path(f).name}: m={m} r={len(terms)} |Omega|={len(omega)}")
        if len(terms) != 5 * m - 1:
            print("   not of length 5m-1; skipped beyond the header")
            continue
        d = Datum(m, omega, V)
        step = 0
        while True:
            info = d.report(f"step {step}")
            if not info['indep'] or len(Basis(d.V)) != 3 * d.m - len(d.pos):
                print("   classes are not a basis of E/V; datum outside the hypotheses")
            if not info['meets']:
                break
            c, P, Q, u = info['meets'][0]
            d = d.descend(c, P, Q, u)
            step += 1
        relations(d)


if __name__ == "__main__":
    main()
