"""R par.1-2 and Bl par.2: own enumeration of the binary relation tables T for (2,1,1).

Independent of search.py/check.cpp/reduce.py: different enumeration (depth-first search over
the key space C mod Q_col with the monotone bound sum_p rk T(p) <= 18), direct computation of
B* as a span inside A0 (x) X, and an own Brent span test in X-basis coordinates.

Table layout (same meaning as in R par.1, own bit layout):
 T has four relation rows R0, R1, Q1, Q2 in A0* (x) V_H, V_H = <F1..F4, G0, G1>.
 A table entry is t[r][a][g] (relation r, outer row a in 0..2, generator g in 0..5).
 Moving part: R0 -> e3* (x) G0, R1 -> e3* (x) G1, Q1, Q2 -> 2x2 blocks q1, q2 in outer rows 0,1.
 A "column" of generator g is the 12-bit vector (a, r) -> t[r][a][g], bit 4*a + r.
"""
import itertools, sys

def rk(vs):
    basis = []
    for x in vs:
        for b in basis:
            x = min(x, x ^ b)
        if x:
            basis.append(x)
    return len(basis)

def reduce_into(basis, x):
    for b in basis:
        x = min(x, x ^ b)
    return x

def add_basis(basis, x):
    x = reduce_into(basis, x)
    if x:
        basis.append(x)
        basis.sort(reverse=True)
        return True
    return False

# ---------- Q' classes ----------
def m2(bits):  # 2x2 matrix as tuple rows, bit 2*row+col
    return ((bits & 1, bits >> 1 & 1), (bits >> 2 & 1, bits >> 3 & 1))
def m2bits(M):
    return M[0][0] | M[0][1] << 1 | M[1][0] << 2 | M[1][1] << 3
def mmul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % 2 for j in range(2)) for i in range(2))
GL2 = [M for M in (m2(b) for b in range(16)) if (M[0][0] * M[1][1] + M[0][1] * M[1][0]) % 2]
def span_set(gens):
    S = {0}
    for g in gens:
        S |= {s ^ g for s in S}
    return frozenset(S)
planes = {span_set(p) for p in itertools.combinations(range(1, 16), 2) if rk(p) == 2}
assert len(planes) == 35
def act(plane, g, h):
    return frozenset(m2bits(mmul(mmul(g, m2(x)), h)) for x in plane)
orbits = []
left = set(planes)
while left:
    P = next(iter(left))
    O = {act(P, g, h) for g in GL2 for h in GL2}
    orbits.append(O)
    left -= O
print("Q' classes under GL2 x GL2:", sorted(len(O) for O in orbits))

def det_poly_nonzero(q1, q2):
    # det[q1 w | q2 w] as polynomial in w=(w0,w1): coefficients of w0^2, w0w1, w1^2
    A, B = m2(q1), m2(q2)
    coef = [0, 0, 0]
    # (q w)_i = q[i][0] w0 + q[i][1] w1 ; det = (q1w)_0 (q2w)_1 + (q1w)_1 (q2w)_0
    for (i, j) in ((0, 1), (1, 0)):
        for a in range(2):
            for b in range(2):
                coef[a + b] ^= A[i][a] & B[j][b]
    return any(coef)

admissible = []
for O in orbits:
    rep = min(O, key=lambda P: sorted(P))
    gens = sorted(x for x in rep if x)
    q1, q2 = gens[0], gens[1]
    ok = det_poly_nonzero(q1, q2)
    # the determinant condition is constant on an orbit
    assert all(det_poly_nonzero(*sorted(x for x in P if x)[:2]) == ok for P in O)
    print("  class size", len(O), "rep", (q1, q2), "determinant nonzero" if ok else "generically inadmissible")
    if ok:
        admissible.append((len(O), q1, q2))

# ---------- tables ----------
def moving_columns(q1, q2):
    A, B = m2(q1), m2(q2)
    cols = []
    for g in range(2):  # G0, G1
        c = 0
        # R0 has e3*(x)G0, R1 has e3*(x)G1  (outer row 2)
        c |= 1 << (4 * 2 + g)
        for a in range(2):
            if A[a][g]: c |= 1 << (4 * a + 2)
            if B[a][g]: c |= 1 << (4 * a + 3)
        cols.append(c)
    return cols

def colpoint(c, p):
    """column c (12 bits) evaluated at point p (3 bits): vector in F2^4 over relations"""
    v = 0
    for a in range(3):
        if p >> a & 1:
            v ^= (c >> (4 * a)) & 15
    return v

PTS = range(1, 8)

def table_from_columns(cols6):
    """cols6: 6 columns (12 bits each) for g=0..5 -> 4 relation rows as 18-bit ints (bit 6a+g)."""
    rows = []
    for r in range(4):
        t = 0
        for a in range(3):
            for g in range(6):
                if cols6[g] >> (4 * a + r) & 1:
                    t |= 1 << (6 * a + g)
        rows.append(t)
    return rows

def kernel18(rows):
    """all x in F2^18 with <t,x>=0; returns basis of X"""
    basis = []
    piv = {}
    for t in rows:
        x = t
        for k, b in piv.items():
            if x >> k & 1:
                x ^= b
        if x:
            k = x.bit_length() - 1
            for kk in list(piv):
                if piv[kk] >> k & 1:
                    piv[kk] ^= x
            piv[k] = x
    free = [i for i in range(18) if i not in piv]
    out = []
    for f in free:
        x = 1 << f
        for k, b in piv.items():
            if b >> f & 1:
                x |= 1 << k
        out.append(x)
    return out

def comp(x, a, g):  # (G_g x)_a for embedded x
    return x >> (6 * a + g) & 1
def Gx(x, g):
    return sum(comp(x, a, g) << a for a in range(3))

def bstar_direct(X):
    """B* = sum_p p (x) W_p*, W_p* = {y in X : G y in <p> for all six G}; computed as a span in A0 (x) F2^18."""
    vecs = []
    n = len(X)
    for p in PTS:
        # W_p* as kernel: y = sum c_i X_i, condition: for each g, G_g y in <p>
        # parallel to p  <=> y lies in p (x) F2^6 inside A0 (x) F2^6
        # brute force over F2^14 is too big: solve linearly
        # condition linear: for each g, G_g y in <p>: pick two forms vanishing on p
        forms = [f for f in range(1, 8) if bin(f & p).count('1') % 2 == 0]
        f1, f2 = forms[0], [f for f in forms if f != forms[0]][0]
        eqs = []
        for g in range(6):
            for f in (f1, f2):
                e = 0
                for i, xi in enumerate(X):
                    if bin(Gx(xi, g) & f).count('1') % 2:
                        e |= 1 << i
                eqs.append(e)
        # kernel of eqs in F2^n
        Y = nullspace(eqs, n)
        for c in Y:
            y = 0
            for i in range(n):
                if c >> i & 1:
                    y ^= X[i]
            # p (x) y in A0 (x) F2^18 : 54 bits, bit 18*a + k
            v = 0
            for a in range(3):
                if p >> a & 1:
                    v |= y << (18 * a)
            vecs.append(v)
    return rk(vecs)

def nullspace(eqs, n):
    piv = {}
    for e in eqs:
        x = e
        for k, b in piv.items():
            if x >> k & 1:
                x ^= b
        if x:
            k = x.bit_length() - 1
            for kk in list(piv):
                if piv[kk] >> k & 1:
                    piv[kk] ^= x
            piv[k] = x
    out = []
    for f in range(n):
        if f in piv:
            continue
        x = 1 << f
        for k, b in piv.items():
            if b >> f & 1:
                x |= 1 << k
        out.append(x)
    return out

# GF(4) for the rank-three test at v = (1, w)
def gmul(a, b):
    r = 0
    if b & 1: r ^= a
    if b & 2:
        x, y = a & 1, a >> 1 & 1
        r ^= y | ((x ^ y) << 1)
    return r

def rank3_at_w(rows):
    R0, R1 = rows[0], rows[1]
    M = [[(R0 >> (6 * a + g) & 1) ^ gmul(2, R1 >> (6 * a + g) & 1) for g in range(6)] for a in range(3)]
    for p in itertools.product(range(4), repeat=3):
        if p == (0, 0, 0):
            continue
        if all(gmul(p[0], M[0][g]) ^ gmul(p[1], M[1][g]) ^ gmul(p[2], M[2][g]) == 0 for g in range(6)):
            return False
    return True

def search(q1, q2):
    mov = moving_columns(q1, q2)
    # complement of Q_col in F2^12: reduce unit vectors
    qb = []
    for c in mov:
        add_basis(qb, c)
    comp_units = []
    tmp = list(qb)
    for i in range(12):
        if add_basis(tmp, 1 << i):
            comp_units.append(1 << i)
    assert len(comp_units) == 10
    movp = [[colpoint(c, p) for c in mov] for p in PTS]
    found = []
    nodes = [0]
    def ranks_of(basis_cols):
        return [rk(movp[i] + [colpoint(c, p) for c in basis_cols]) for i, p in enumerate(PTS)]
    def lift(v10):
        return sum(comp_units[i] for i in range(10) if v10 >> i & 1)
    # depth first over RREF in the 10-dim complement, pivots increasing (pivot = highest bit)
    def dfs(rows10, last_piv, used_pivs):
        nodes[0] += 1
        cols = [lift(r) for r in rows10]
        rs = ranks_of(cols)
        if sum(rs) > 18:
            return
        found.append((tuple(cols), rs))
        if len(rows10) == 4:
            return
        for piv in range(last_piv + 1, 10):
            free = [i for i in range(piv) if i not in used_pivs]
            for fb in range(1 << len(free)):
                r = 1 << piv
                for k, i in enumerate(free):
                    if fb >> k & 1:
                        r |= 1 << i
                dfs(rows10 + [r], piv, used_pivs | {piv})
    dfs([], -1, frozenset())
    return mov, found, nodes[0]

results = {}
for size, q1, q2 in admissible:
    mov, found, nodes = search(q1, q2)
    keep = []
    for cols, rs in found:
        if min(rs) < 2:
            continue
        cols6 = list(cols) + [0] * (4 - len(cols)) + mov
        rows = table_from_columns(cols6)
        # B* from formula (1)
        def rowvec(r, p):
            v = 0
            for g in range(6):
                bit = 0
                for a in range(3):
                    bit ^= (rows[r] >> (6 * a + g) & 1) & (p >> a & 1)
                v |= bit << g
            return v
        span = rk([rowvec(r, p) for r in range(4) for p in PTS])
        Bform = 36 - sum(rs) + span
        if Bform < 24:
            continue
        if not rank3_at_w(rows):
            continue
        keep.append((cols, rows, Bform))
    results[(q1, q2)] = (mov, keep)
    print("Q' rep", (q1, q2), "dfs nodes", nodes, "keys with sum rk<=18", len(found),
          "keys after B*>=24 and rank 3 at w", len(keep), flush=True)

# ---------- canonical key (own implementation) ----------
def canon_rows(rows):
    """re-choose the relation basis: RREF on (moving part high, constant part low)."""
    vecs = []
    for t in rows:
        mv = 0
        cs = 0
        for a in range(3):
            for g in range(6):
                if t >> (6 * a + g) & 1:
                    if g >= 4:
                        mv |= 1 << (2 * a + (g - 4))
                    else:
                        cs |= 1 << (4 * a + g)
        vecs.append((mv << 12) | cs)
    piv = {}
    for x in vecs:
        for k in sorted(piv, reverse=True):
            if x >> k & 1:
                x ^= piv[k]
        assert x
        k = x.bit_length() - 1
        for kk in piv:
            if piv[kk] >> k & 1:
                piv[kk] ^= x
        piv[k] = x
    assert all(k >= 12 for k in piv)  # moving projection injective
    out = []
    for k in sorted(piv, reverse=True):
        x = piv[k]
        t = 0
        for a in range(3):
            for g in range(4):
                if x >> (4 * a + g) & 1:
                    t |= 1 << (6 * a + g)
            for j in range(2):
                if x >> (12 + 2 * a + j) & 1:
                    t |= 1 << (6 * a + 4 + j)
        out.append(t)
    return out

def col_of(rows, g):
    return sum((rows[r] >> (6 * a + g) & 1) << (4 * a + r) for r in range(4) for a in range(3))

def rref_set(vs):
    piv = {}
    for x in vs:
        for k in sorted(piv, reverse=True):
            if x >> k & 1:
                x ^= piv[k]
        if x:
            k = x.bit_length() - 1
            for kk in piv:
                if piv[kk] >> k & 1:
                    piv[kk] ^= x
            piv[k] = x
    return tuple(sorted(piv.values()))

def key_of(rows):
    R = canon_rows(rows)
    m4, m5 = col_of(R, 4), col_of(R, 5)
    return (m4, m5, rref_set([m4, m5] + [col_of(R, g) for g in range(4)]))

# ---------- own Brent span test in X-basis coordinates ----------
def cross(a, y):
    r = 0
    for l in range(3):
        j, k = (l + 1) % 3, (l + 2) % 3
        r |= (((a >> j & 1) & (y >> k & 1)) ^ ((a >> k & 1) & (y >> j & 1))) << l
    return r

def brent_full(rows):
    X = kernel18(rows)
    n = len(X)
    assert n == 14
    GX = [[Gx(x, g) for g in range(6)] for x in X]
    span_basis = []
    nprod_space = 0
    for A in range(1, 64):
        a0, a1 = A & 7, A >> 3
        # unknowns: c0 (bits 0..13) coordinates of x0 (coeff of v0 in rho), c1 (bits 14..27) of x1
        eqs = []
        def lin(fn):
            # returns, for each of 3 components, a 28-bit equation
            out = [0, 0, 0]
            for u in range(28):
                val = fn(u)
                for l in range(3):
                    if val >> l & 1:
                        out[l] |= 1 << u
            return out
        def y(u, g, which):
            # G_g applied to unit coordinate u, restricted to x0 (which=0) or x1 (which=1)
            if which == 0:
                return GX[u][g] if u < 14 else 0
            return GX[u - 14][g] if u >= 14 else 0
        for g in range(4):
            eqs += lin(lambda u: cross(a0, y(u, g, 0)))
            eqs += lin(lambda u: cross(a0, y(u, g, 1)) ^ cross(a1, y(u, g, 0)))
            eqs += lin(lambda u: cross(a1, y(u, g, 1)))
        # moving: G(v) = v0 G0 + v1 G1, rho = v0 x0 + v1 x1
        eqs += lin(lambda u: cross(a0, y(u, 4, 0)))
        eqs += lin(lambda u: cross(a0, y(u, 4, 1) ^ y(u, 5, 0)) ^ cross(a1, y(u, 4, 0)))
        eqs += lin(lambda u: cross(a0, y(u, 5, 1)) ^ cross(a1, y(u, 4, 1) ^ y(u, 5, 0)))
        eqs += lin(lambda u: cross(a1, y(u, 5, 1)))
        sols = nullspace(eqs, 28)
        nprod_space += len(sols)
        for c in sols:
            c0, c1 = c & ((1 << 14) - 1), c >> 14
            # B rows: row0 = x1, row1 = x0 ; tensor bit = 28*abit + 14*row + i
            Bv = c1 | (c0 << 14)
            t = 0
            for ab in range(6):
                if A >> ab & 1:
                    t |= Bv << (28 * ab)
            add_basis(span_basis, t)
    ok = 0
    for a in range(3):
        for i in range(14):
            # A bit (a, col 0) = a ; A bit (a, col 1) = 3 + a ; B row k = y
            t = ((1 << i) << (28 * a)) | (((1 << i) << 14) << (28 * (3 + a)))
            if reduce_into(span_basis, t) == 0:
                ok += 1
    return ok, len(span_basis)

all_keys = {}
pass_keys = {}
bdiff = 0
for (q1, q2), (mov, keep) in results.items():
    for cols, rows, Bform in keep:
        k = key_of(rows)
        assert k not in all_keys
        Bd = bstar_direct(kernel18(rows))
        if Bd != Bform:
            bdiff += 1
        all_keys[k] = rows
        ok, r = brent_full(rows)
        if ok == 42:
            pass_keys[k] = (rows, Bd)
print("keys before Brent", len(all_keys), "B* formula (1) vs direct span: disagreements", bdiff)
print("keys passing own Brent span test", len(pass_keys),
      "B* values", sorted(set(v[1] for v in pass_keys.values())))

# ---------- comparison with the register of R/Bl (directory given as argument) ----------
if len(sys.argv) > 1:
    d = sys.argv[1]
    def load(name):
        return [tuple(map(int, l.split())) for l in open(d + "/" + name)]
    theirs_all = load("models.txt")
    theirs_pass = load("product-rest.txt")
    ka = {}
    for T in theirs_all:
        ka.setdefault(key_of(list(T)), []).append(T)
    kp = {}
    for T in theirs_pass:
        kp.setdefault(key_of(list(T)), []).append(T)
    print("R register: tables", len(theirs_all), "keys", len(ka), "; after Brent: tables", len(theirs_pass), "keys", len(kp))
    print("key sets equal before Brent:", set(ka) == set(all_keys), "; after Brent:", set(kp) == set(pass_keys))
    print("every key class complete under Brent (all tables of a passing key pass):",
          all(len(ka[k]) == len(kp[k]) for k in kp))
    from collections import Counter
    print("class sizes after Brent", sorted(Counter(len(v) for v in kp.values()).items()))
    # own Brent test on every one of the 6478 tables (not only key representatives)
    agree = all((brent_full(list(T))[0] == 42) == (key_of(list(T)) in pass_keys) for T in theirs_all)
    print("own Brent test on all", len(theirs_all), "tables agrees with key verdict:", agree)
