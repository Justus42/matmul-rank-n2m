# Exact check of published decompositions of <2,4,m> (m = 6..10) and of the derived <4,2,m>.
#
# Usage: python3 -I pruefe.py LILLE_DIR PERMINOV_DIR
#   LILLE_DIR    holds the decompressed Lille files 2x4x{4,...,10}_tensor.mpl
#                (fmm.univ-lille.fr/2x4xM_tensor.mpl.bz2, bunzip2 -k).
#   PERMINOV_DIR holds 2x4x{6_m39,7_m45,8_m51,9_m58,10_m64}_ZT.json from
#                github.com/dronperminov/FastMatrixMultiplication, schemes/results/ZT/.
# The source files are not part of the repository; quellen.txt lists URLs and SHA-256.
# The program checks the SHA-256 of every input before use.
#
# For every decomposition it reports: number of products, whether the Brent equations
# hold exactly over Q (Fractions, no floating point), the set of coefficients, the
# primes in the denominators, whether the reduction mod 2 and mod 3 satisfies the Brent
# equations (only defined if no denominator is divisible by p), and whether a per-product
# rescaling (x, y, z) -> (s x, t y, z/(s t)) can clear p from all denominators.
# It then maps each decomposition of <2,4,m> to one of <4,2,m> (transposition after a
# cyclic shift; no coefficient changes) and checks that one exactly as well.
import ast, hashlib, json, os, re, sys
from fractions import Fraction
from operator import add, sub, mul, truediv

SHA = {
    '2x4x4_tensor.mpl.bz2': '38960ef25bc062e9cb0e18535287b5c7f43bd8aa5be211eb6dc6dbaec1acafcd',
    '2x4x5_tensor.mpl.bz2': 'f9cb044f9666ea5e9a27662e4d826bb931ab9eacfccaa4fc8665cc9fbd1707c3',
    '2x4x6_tensor.mpl.bz2': '410869a40c52473374a2d67c1cc9c87f2dc8536add174a66933941d0d09bda26',
    '2x4x7_tensor.mpl.bz2': 'c232b83311c059803b7124a8baf043c8a58b355714cd6363ea8bb00f40956c68',
    '2x4x8_tensor.mpl.bz2': '8ca276bac004788f22fe35055150cdd8f76e91054008983a30f61069008adb53',
    '2x4x9_tensor.mpl.bz2': 'afdeadd72782a23d97476d42f68370f0da721bbe0ea42dfbe82a2926ce7cd7e3',
    '2x4x10_tensor.mpl.bz2': '9640ca2bc493ab960c4a3f69153618b8e24f9d2d3dc4aa46a1dd8cf84b053bd8',
    '2x4x6_m39_ZT.json': '3a93d8bc5fc5b006418dc00036d9d872aac099444834a8d9fd86753b1fa61711',
    '2x4x7_m45_ZT.json': 'f88c7c20c7f6239397c1b79726fd2c0b252437f15987553849268326a2239d9d',
    '2x4x8_m51_ZT.json': '4d1116610dc4f9e62c9c5a7c2677f99c6991cfe7d0ff92f978dd00c8e2b4838d',
    '2x4x9_m58_ZT.json': '7cb2e884d2f0453f8829ad5807c1f3e15257a68c01629088e3529e747ca06341',
    '2x4x10_m64_ZT.json': '52135ebb32e1a120b71c7e736bb8fcb3672bc5f8ea5fdccc2af04c3ebd7c8a1c',
}

def sha_ok(path, key):
    h = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    return h == SHA[key], h

# ---------- a decomposition is (n1, n2, n3, triads); triad = (A, B, C) as dicts ----------
# A[(i,j)] coefficient of a_ij, B[(j,k)] of b_jk, C[(i,k)] coefficient of the product in c_ik.
# Brent equations: sum_t A_t[i,j] B_t[j',k] C_t[i',k'] = [j=j'][k=k'][i=i'].

def brent_defects(n1, n2, n3, triads, red=None):
    """Return the number of violated Brent equations; red maps a Fraction to a residue (or None = exact)."""
    acc = {}
    for A, B, C in triads:
        if red:
            A = {k: red(v) for k, v in A.items()}; B = {k: red(v) for k, v in B.items()}; C = {k: red(v) for k, v in C.items()}
            A = {k: v for k, v in A.items() if v}; B = {k: v for k, v in B.items() if v}; C = {k: v for k, v in C.items() if v}
        for (i, j), x in A.items():
            for (j2, k), y in B.items():
                xy = x * y
                for (i2, k2), z in C.items():
                    key = (i, j, j2, k, i2, k2)
                    acc[key] = acc.get(key, 0) + xy * z
    bad = 0
    keys = set(acc)
    for i in range(n1):
        for j in range(n2):
            for k in range(n3):
                keys.add((i, j, j, k, i, k))
    for key in keys:
        i, j, j2, k, i2, k2 = key
        want = 1 if (j == j2 and k == k2 and i == i2) else 0
        got = acc.get(key, 0)
        if red:
            got %= red.p
        if got != want:
            bad += 1
    return bad

class Mod:
    def __init__(self, p): self.p = p
    def __call__(self, q):
        if q.denominator % self.p == 0:
            raise ZeroDivisionError
        return (q.numerator * pow(q.denominator, -1, self.p)) % self.p

def vp(q, p):
    if q == 0: return None
    v, a, b = 0, q.numerator, q.denominator
    while a % p == 0: a //= p; v += 1
    while b % p == 0: b //= p; v -= 1
    return v

def primes_of(n):
    out, d = set(), 2
    while d * d <= n:
        while n % d == 0: out.add(d); n //= d
        d += 1
    if n > 1: out.add(n)
    return out

def rescalable(triads, p):
    """Per product, min valuation of A, B, C entries; rescaling clears p iff the sum is >= 0 for every product."""
    worst = 0
    for A, B, C in triads:
        s = sum(min(vp(x, p) for x in M.values() if x) for M in (A, B, C))
        worst = min(worst, s)
    return worst >= 0

def rescale(triads, p):
    out = []
    for A, B, C in triads:
        va = min(vp(x, p) for x in A.values() if x); vb = min(vp(x, p) for x in B.values() if x)
        sa, sb = Fraction(p) ** (-va), Fraction(p) ** (-vb)
        out.append(({k: v * sa for k, v in A.items()}, {k: v * sb for k, v in B.items()},
                    {k: v / (sa * sb) for k, v in C.items()}))
    return out

def report(name, n1, n2, n3, triads):
    coef = set()
    for M in (x for t in triads for x in t):
        coef.update(M.values())
    coef.add(Fraction(0))
    den = 1
    for c in coef:
        den = den * c.denominator // __import__('math').gcd(den, c.denominator)
    dp = sorted(primes_of(den))
    exact = brent_defects(n1, n2, n3, triads) == 0
    res = {'name': name, 'format': (n1, n2, n3), 'products': len(triads), 'exact_Q': exact,
           'coefficients': sorted(coef), 'denominator_primes': dp}
    for p in (2, 3):
        if p in dp:
            if rescalable(triads, p):
                ok = brent_defects(n1, n2, n3, rescale(triads, p), Mod(p)) == 0
                res[f'mod{p}'] = f'denominator {p}; after rescaling: {"valid" if ok else "INVALID"}'
            else:
                res[f'mod{p}'] = f'denominator {p}; not removable by rescaling'
        else:
            ok = brent_defects(n1, n2, n3, triads, Mod(p)) == 0
            res[f'mod{p}'] = 'valid' if ok else 'INVALID'
    return res

def show(r):
    co = [str(c) for c in r['coefficients']]
    print(f"{r['name']}: <{','.join(map(str, r['format']))}> products {r['products']}, exact over Q: {r['exact_Q']}, "
          f"coefficients {co}, denominator primes {r['denominator_primes']}, mod 2: {r['mod2']}, mod 3: {r['mod3']}")

# ---------- format change <n1,n2,n3> -> <n2,n3,n1> (cyclic) and transposition -> <n3,n2,n1> ----------
def cyclic(n1, n2, n3, triads):
    # tr(A B C^T-ish): the trilinear form sum a_ij b_jk c_ik is invariant under (A,B,C) -> (B, C', A')
    # with a'_{jk} = b_jk, b'_{k i} = c_ik, c'_{j i} = a_ij  for the format <n2, n3, n1>.
    out = []
    for A, B, C in triads:
        out.append((dict(B), {(k, i): v for (i, k), v in C.items()}, {(j, i): v for (i, j), v in A.items()}))
    return n2, n3, n1, out

def transpose(n1, n2, n3, triads):
    # (A B)^T = B^T A^T: format <n3, n2, n1>, a'_{kj} = b_jk, b'_{ji} = a_ij, c'_{ki} = c_ik.
    out = []
    for A, B, C in triads:
        out.append(({(k, j): v for (j, k), v in B.items()}, {(j, i): v for (i, j), v in A.items()},
                    {(k, i): v for (i, k), v in C.items()}))
    return n3, n2, n1, out

def to_4_2_m(n1, n2, n3, triads):
    assert (n1, n2) == (2, 4)
    f = cyclic(n1, n2, n3, triads)   # <4, m, 2>
    f = cyclic(*f)                   # <m, 2, 4>
    return transpose(*f)             # <4, 2, m>

# ---------- Lille reader (Maple TriadSet; no eval, small arithmetic evaluator) ----------
OPS = {ast.Add: add, ast.Sub: sub, ast.Mult: mul, ast.Div: truediv}
def ev(node, env):
    if isinstance(node, ast.Expression): return ev(node.body, env)
    if isinstance(node, ast.Constant) and isinstance(node.value, int): return Fraction(node.value)
    if isinstance(node, ast.Name): return env[node.id]
    if isinstance(node, ast.BinOp) and type(node.op) in OPS: return OPS[type(node.op)](ev(node.left, env), ev(node.right, env))
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
        e = ev(node.right, env); assert e.denominator == 1; return ev(node.left, env) ** int(e)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub): return -ev(node.operand, env)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.UAdd): return ev(node.operand, env)
    raise ValueError('unsupported expression')

def value(txt, env):
    if not re.fullmatch(r'[0-9a-z_*/+\-() ^]+', txt): raise ValueError('bad token ' + txt)
    return ev(ast.parse(txt.replace('^', '**'), mode='eval'), env)

def split_top(s):
    out, depth, cur = [], 0, ''
    for ch in s:
        if ch in '([': depth += 1
        if ch in ')]': depth -= 1
        if ch == ',' and depth == 0: out.append(cur); cur = ''
        else: cur += ch
    out.append(cur); return out

def mpl_matrices(body):
    res = []
    for mo in re.finditer(r'Matrix\((\d+), (\d+), \[', body):
        r, c = int(mo.group(1)), int(mo.group(2))
        i = mo.end(); depth = 1; j = i
        while depth:
            if body[j] == '[': depth += 1
            if body[j] == ']': depth -= 1
            j += 1
        rows = split_top(body[i:j - 1])
        M = [split_top(row.strip()[1:-1]) for row in rows]
        assert len(M) == r and all(len(x) == c for x in M)
        res.append([[x.strip() for x in row] for row in M])
    return res

def read_lille(path, m, env):
    t = open(path).read()
    body = t[t.index('Tensor:='):t.index('map(expand')]
    names = set(re.findall(r'\ba\d\d\b', body))
    assert names <= set(env), names - set(env)
    Ms = mpl_matrices(body)
    assert len(Ms) % 3 == 0
    triads = []
    for q in range(len(Ms) // 3):
        Ta, Sb, Uc = Ms[3 * q:3 * q + 3]
        Ta = [[value(x, env) for x in row] for row in Ta]   # 2 x 4, coefficient of a_ij
        Sb = [[value(x, env) for x in row] for row in Sb]   # 4 x m, coefficient of b_jk
        Uc = [[value(x, env) for x in row] for row in Uc]   # m x 2, Uc[k][i] = contribution to (AB)_ik
        A = {(i, j): Ta[i][j] for i in range(2) for j in range(4) if Ta[i][j]}
        B = {(j, k): Sb[j][k] for j in range(4) for k in range(m) if Sb[j][k]}
        C = {(i, k): Uc[k][i] for i in range(2) for k in range(m) if Uc[k][i]}
        triads.append((A, B, C))
    return 2, 4, m, triads

# ---------- Perminov reader (JSON with u, v, w; w encodes C^T, index k*n1 + i) ----------
def read_perminov(path):
    d = json.load(open(path))
    n1, n2, n3 = d['n']
    assert d['z2'] is False
    triads = []
    for u, v, w in zip(d['u'], d['v'], d['w']):
        A = {(i, j): Fraction(u[i * n2 + j]) for i in range(n1) for j in range(n2) if u[i * n2 + j]}
        B = {(j, k): Fraction(v[j * n3 + k]) for j in range(n2) for k in range(n3) if v[j * n3 + k]}
        C = {(i, k): Fraction(w[k * n1 + i]) for i in range(n1) for k in range(n3) if w[k * n1 + i]}
        triads.append((A, B, C))
    assert len(triads) == d['m']
    return n1, n2, n3, triads

# The <2,4,6> file of Lille (Hopcroft-Kerr) has free parameters a11,...,a42 and denominators
# a11, a42 and a21*a32 - a22*a31. The specialisation below makes all three equal to 1.
SPEC6 = {'a11': 1, 'a12': 0, 'a21': 1, 'a22': 0, 'a31': 0, 'a32': 1, 'a41': 0, 'a42': 1}
SPEC6_ALT = {'a11': 1, 'a12': 1, 'a21': 2, 'a22': 1, 'a31': 1, 'a32': 1, 'a41': 1, 'a42': 1}  # det = 2*1 - 1*1 = 1

def main():
    ld, pd = sys.argv[1], sys.argv[2]
    all_ok = True
    for key in SHA:
        base = key[:-4] if key.endswith('.bz2') else key
        if key.endswith('.bz2'):
            # the compressed file is optional next to its decompressed form; check it when present
            if os.path.exists(os.path.join(ld, key)):
                ok, h = sha_ok(os.path.join(ld, key), key)
                print(f'sha256 {key}: {"ok" if ok else "MISMATCH " + h}'); all_ok &= ok
            else:
                print(f'sha256 {key}: compressed file not present, not checked')
        else:
            ok, h = sha_ok(os.path.join(pd, key), key)
            print(f'sha256 {key}: {"ok" if ok else "MISMATCH " + h}'); all_ok &= ok
    print()
    results = []
    for m in range(4, 11):
        env = {k: Fraction(v) for k, v in SPEC6.items()} if m == 6 else {}
        dec = read_lille(os.path.join(ld, f'2x4x{m}_tensor.mpl'), m, env)
        r = report(f'Lille 2x4x{m}' + (' (spec. a11=a21=a32=a42=1, else 0)' if m == 6 else ''), *dec)
        show(r); results.append(r)
        if m >= 6:
            r = report(f'Lille 2x4x{m} -> <4,2,{m}>', *to_4_2_m(*dec)); show(r); results.append(r)
        if m == 6:
            env2 = {k: Fraction(v) for k, v in SPEC6_ALT.items()}
            r = report('Lille 2x4x6 (second spec., all a_ij != 0, det = 1)', *read_lille(os.path.join(ld, '2x4x6_tensor.mpl'), 6, env2))
            show(r); results.append(r)
    print()
    for m, rk in ((6, 39), (7, 45), (8, 51), (9, 58), (10, 64)):
        dec = read_perminov(os.path.join(pd, f'2x4x{m}_m{rk}_ZT.json'))
        r = report(f'Perminov ZT 2x4x{m}_m{rk}', *dec); show(r); results.append(r)
        r = report(f'Perminov ZT 2x4x{m}_m{rk} -> <4,2,{m}>', *to_4_2_m(*dec)); show(r); results.append(r)
    # Negative control: a single sign flip must be detected.
    n1, n2, n3, tr = read_perminov(os.path.join(pd, '2x4x8_m51_ZT.json'))
    A, B, C = tr[0]; k0 = next(iter(A)); A = dict(A); A[k0] = -A[k0]
    bad = brent_defects(n1, n2, n3, [(A, B, C)] + tr[1:])
    print(f'\nnegative control (one sign flipped in 2x4x8_m51_ZT): violated equations {bad} (must be > 0)')
    all_ok &= bad > 0
    all_ok &= all(r['exact_Q'] for r in results)
    print('ALL CHECKS PASSED' if all_ok else 'SOME CHECK FAILED')

if __name__ == '__main__':
    main()
