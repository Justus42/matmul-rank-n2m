"""Ausserhalb der Stufen, ungeprueft, kein Status.

Hesse configuration 9_4 12_3 over GF(p) (p = 1 mod 3) or GF(4), kernels in the sense of
erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md (Satz B), exact evaluation and export.
Standard library only. The functions analyse / satzA / check are taken from the repo file
erkundung/steigung-fuenf/pappus/begleitchat-kernsatz-gegenprobe.py (loaded by path, not copied).
"""
import importlib.util, itertools, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
_GP = os.path.join(HERE, '..', 'pappus', 'begleitchat-kernsatz-gegenprobe.py')
_spec = importlib.util.spec_from_file_location('kernsatz_gegenprobe', _GP)
gp = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(gp)


class Field:
    """Finite field with table arithmetic. Elements are 0..q-1.
    GF(4): 2 = w, 3 = w + 1, w^2 = w + 1 (same encoding as the repo certificates)."""
    def __init__(self, q):
        self.q = q
        if q == 4:
            self.name = 'GF(4)'
            def mul(a, b):
                r = 0
                for i in range(2):
                    if (b >> i) & 1: r ^= a << i
                if r & 4: r ^= 0b111
                return r
            self.ADD = [[a ^ b for b in range(4)] for a in range(4)]
            self.MUL = [[mul(a, b) for b in range(4)] for a in range(4)]
            self.omega = 2
        else:
            assert all(q % d for d in range(2, q)), 'prime or 4 only'
            self.name = 'GF(%d)' % q
            self.ADD = [[(a + b) % q for b in range(q)] for a in range(q)]
            self.MUL = [[(a * b) % q for b in range(q)] for a in range(q)]
            self.omega = next((x for x in range(2, q) if x * x * x % q == 1), None)
        self.NEG = [next(b for b in range(q) if self.ADD[a][b] == 0) for a in range(q)]
        self.INV = [0] + [next(b for b in range(q) if self.MUL[a][b] == 1) for a in range(1, q)]
    def add(s, a, b): return s.ADD[a][b]
    def sub(s, a, b): return s.ADD[a][s.NEG[b]]
    def mul(s, a, b): return s.MUL[a][b]
    def neg(s, a): return s.NEG[a]
    def inv(s, a): assert a; return s.INV[a]
    def el(s, n): return (n & 1) if s.q == 4 else n % s.q
    def dot(s, u, v):
        r = 0
        for x, y in zip(u, v): r = s.ADD[r][s.MUL[x][y]]
        return r
    def cross(s, u, v):
        return (s.sub(s.mul(u[1], v[2]), s.mul(u[2], v[1])), s.sub(s.mul(u[2], v[0]), s.mul(u[0], v[2])),
                s.sub(s.mul(u[0], v[1]), s.mul(u[1], v[0])))
    def norm(s, v):
        i = next(i for i, x in enumerate(v) if x); iv = s.INV[v[i]]
        return tuple(s.MUL[iv][x] for x in v)
    def scal(s, c, v): return tuple(s.MUL[c][x] for x in v)
    def vadd(s, u, v): return tuple(s.ADD[x][y] for x, y in zip(u, v))


def hesse(F):
    """Returns dict with
       pts: list of 21 points (normalized coordinate triples): 0..8 flex points, 9..20 vertices
       lines: list of 12 dicts {normal, flex: [3 point ids], vert: [2 point ids], cls: class 0..3}
       classes: 4 lists of 3 line ids (lines of a class share no flex point)."""
    w = F.omega; assert w is not None, 'field has no primitive cube root of unity'
    one, zero = F.el(1), 0
    cube = [one, w, F.mul(w, w)]
    flex = []
    for c in cube:
        flex += [(zero, one, F.neg(c)), (one, zero, F.neg(c)), (one, F.neg(c), zero)]
    flex = [F.norm(p) for p in flex]
    assert len(set(flex)) == 9
    normals = [(one, zero, zero), (zero, one, zero), (zero, zero, one)] + [(one, a, b) for a in cube for b in cube]
    lines = []
    for n in normals:
        on = [i for i, p in enumerate(flex) if F.dot(n, p) == 0]
        assert len(on) == 3, (n, on)
        lines.append({'normal': n, 'flex': on})
    assert len(lines) == 12
    for i in range(9): assert sum(i in L['flex'] for L in lines) == 4
    # parallel classes
    classes, seen = [], set()
    for i in range(12):
        if i in seen: continue
        cl = [j for j in range(12) if j == i or not set(lines[i]['flex']) & set(lines[j]['flex'])]
        assert len(cl) == 3; classes.append(cl); seen |= set(cl)
    assert len(classes) == 4
    pts = list(flex)
    for ci, cl in enumerate(classes):
        for a, b in itertools.combinations(cl, 2):
            v = F.norm(F.cross(lines[a]['normal'], lines[b]['normal']))
            assert v not in pts
            pts.append(v)
    for li, L in enumerate(lines):
        L['cls'] = next(ci for ci, cl in enumerate(classes) if li in cl)
        L['vert'] = [i for i in range(9, 21) if F.dot(L['normal'], pts[i]) == 0]
        assert len(L['vert']) == 2
    # every vertex lies on exactly two of the twelve lines
    for i in range(9, 21): assert sum(F.dot(L['normal'], pts[i]) == 0 for L in lines) == 2
    return {'pts': pts, 'lines': lines, 'classes': classes}


def frame(F, pA, pB, pC):
    """g ~ pA, h ~ pB with g + h = pC (as in begleitchat-kernsatz-gegenprobe.build)."""
    M = [[pA[r], pB[r], pC[r]] for r in range(3)]
    rk, null = gp.rank_and_null(F, M, 3)
    assert rk == 2, 'corners not collinear or not distinct'
    z = null[0]; assert z[0] and z[1] and z[2]
    iv = F.inv(F.neg(z[2]))
    l1, l2 = F.mul(z[0], iv), F.mul(z[1], iv)
    return F.scal(l1, pA), F.scal(l2, pB)


def to_T(F, G, kernel):
    """kernel: list of (line id, (pidA, pidB, pidC), weight tuple[, marks]) -> term dicts of the Gegenprobe."""
    T = []
    for term in kernel:
        li, tri, a = term[0], term[1], term[2]
        marks = term[3] if len(term) > 3 else tri
        for pid in tri: assert F.dot(G['lines'][li]['normal'], G['pts'][pid]) == 0
        g, h = frame(F, *(G['pts'][pid] for pid in tri))
        T.append({'g': g, 'h': h, 'a': list(a), 'marks': dict(zip('ABC', marks)), 'line': li})
    return T


def evaluate(F, G, kernel):
    """Exact numbers of Satz B: l, e, D, rkR, rkPsi, x, m; plus r = 6m - l and sigma = rkR - l."""
    T = to_T(F, G, kernel); n = len(kernel[0][2])
    info, null = gp.analyse(T, n, F)
    info['r'] = 6 * info['m'] - info['l']; info['sigma'] = info['rkR'] - info['l']
    return info, T, null


def algorithm(F, T, null):
    """Satz A construction; returns products (U, V, W), m and the number of failing unit pairs."""
    prods, m = gp.satzA(T, F, null)
    return prods, m, gp.check(F, prods, m)


def write_json(F, prods, m, path, ident, notes):
    ring = 'GF(4), 2=X, 3=X+1, X^2=X+1' if F.q == 4 else 'GF(%d)' % F.q
    out = {'format_version': 1, 'id': ident, 'n': 3, 'k': 2, 'm': m, 'rank': len(prods), 'ring': ring,
           'origin': {'source': 'erkundung/steigung-fuenf/hesse-superatom', 'method': 'kernel search, Satz A',
                      'created': '2026-12-15', 'created_by': 'Claude Code'},
           'notes': notes,
           'products': [{'u': [[str(x) for x in r] for r in U], 'v': [[str(x) for x in r] for r in V],
                         'w': [[str(x) for x in r] for r in W]} for U, V, W in prods]}
    json.dump(out, open(path, 'w'), indent=1)


class BigField:
    """Prime field without tables (for p = 2^31 - 1, the modulus of erkundung/grundfragen-programme/kernel_ledger.py)."""
    def __init__(self, p):
        assert p % 3 == 1
        self.q = p; self.name = 'GF(%d)' % p
        self.omega = next(x for x in (pow(g, (p - 1) // 3, p) for g in range(2, 50)) if x != 1)
    def add(s, a, b): return (a + b) % s.q
    def sub(s, a, b): return (a - b) % s.q
    def mul(s, a, b): return (a * b) % s.q
    def neg(s, a): return (-a) % s.q
    def inv(s, a): assert a % s.q; return pow(a, s.q - 2, s.q)
    def el(s, n): return n % s.q
    def dot(s, u, v): return sum(x * y for x, y in zip(u, v)) % s.q
    def cross(s, u, v):
        return ((u[1] * v[2] - u[2] * v[1]) % s.q, (u[2] * v[0] - u[0] * v[2]) % s.q, (u[0] * v[1] - u[1] * v[0]) % s.q)
    def norm(s, v):
        i = next(i for i, x in enumerate(v) if x); iv = s.inv(v[i])
        return tuple(iv * x % s.q for x in v)
    def scal(s, c, v): return tuple(c * x % s.q for x in v)
    def vadd(s, u, v): return tuple((x + y) % s.q for x, y in zip(u, v))


def net_labels(G, colour_class=3):
    """Labels A1..C3 for the nine flex points such that the nine lines outside the given class are
    exactly the net lines (A_i, B_j, C_k), j = k - i + 1 mod 3, of fable-kernsatz 5.1.
    Returns ({name: point id}, {line key 'ik': line id})."""
    cls = G['classes'][colour_class]
    A, B, C = (G['lines'][li]['flex'] for li in cls)
    other = [li for li in range(12) if li not in cls]
    for pb in itertools.permutations(B):
        for pc in itertools.permutations(C):
            lab = {}
            for i in range(3): lab['A%d' % (i + 1)] = A[i]; lab['B%d' % (i + 1)] = pb[i]; lab['C%d' % (i + 1)] = pc[i]
            key = {}
            ok = True
            for k, names in gp.LINES.items():
                ids = set(lab[x] for x in names)
                hit = [li for li in other if set(G['lines'][li]['flex']) == ids]
                if not hit: ok = False; break
                key[k] = hit[0]
            if ok: return lab, key
    raise AssertionError('no net labelling')


def net_kernel(F, G, name, colour_class=3):
    """The kernels SS, F27, F40, F108 of fable-kernsatz 5.4, placed on the Hesse configuration."""
    lab, key = net_labels(G, colour_class)
    atoms, pairs = gp.kern_def(name)
    names = sorted(atoms); n = len(names); idx = {v: i for i, v in enumerate(names)}
    unit = lambda *vs: tuple(1 if i in [idx[v] for v in vs] else 0 for i in range(n))
    kernel = []
    for v in names:
        for k in atoms[v]['pure']:
            kernel.append((key[k], tuple(lab[x] for x in gp.LINES[k]), unit(v)))
    for (X, v, w) in pairs:
        s, _ = atoms[v]['red'][X]; s2, _ = atoms[w]['red'][X]
        z = F.norm(F.cross(G['lines'][key[s]]['normal'], G['lines'][key[s2]]['normal']))
        zid = G['pts'].index(z)
        for line in (s, s2):
            tri = [lab[x] for x in gp.LINES[line]]; tri['ABC'.index(X)] = zid
            kernel.append((key[line], tuple(tri), unit(v, w)))
    return kernel


def export_geometry(F, G, path):
    """Text file for hsearch.c."""
    with open(path, 'w') as f:
        f.write('%d\n' % F.q)
        for a in range(F.q): f.write(' '.join(map(str, F.ADD[a])) + '\n')
        for a in range(F.q): f.write(' '.join(map(str, F.MUL[a])) + '\n')
        f.write('%d\n' % len(G['pts']))
        for p in G['pts']: f.write('%d %d %d\n' % p)
        f.write('%d\n' % len(G['lines']))
        for L in G['lines']:
            sp = L['flex'] + L['vert']
            f.write('%d %d %d %d %s\n' % (L['normal'] + (len(sp),) + (' '.join(map(str, sp)),)))


if __name__ == '__main__':
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    F = Field(q); G = hesse(F)
    print(F.name, 'omega =', F.omega)
    for li, L in enumerate(G['lines']): print(' line', li, L)
    for name in ('SS', 'F27', 'F40', 'F108'):
        ker = net_kernel(F, G, name)
        info, T, null = evaluate(F, G, ker)
        line = '%s on Hesse over %s: %s' % (name, F.name, info)
        if name != 'F108' or '--full' in sys.argv:
            prods, m, bad = algorithm(F, T, null)
            line += ' | Satz A: m=%d r=%d unit-pair failures=%d' % (m, len(prods), bad)
        print(line)
    if len(sys.argv) > 2 and sys.argv[2].endswith('.txt'): export_geometry(F, G, sys.argv[2])
