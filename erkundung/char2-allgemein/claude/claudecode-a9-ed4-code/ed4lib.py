"""ed4lib.py -- system ED4 (chatgpt-a9-ep5.md, section 2) over GF(2^k).  Python 3, standard library only.
Point order: 0=X, 1..3=B1..B3, 4=P4, 5=Q4, 6=P5, 7=Q5.  Lines: L1..L3 = X-B_i, L4 = P4Q4, L5 = P5Q5.
Coordinates of g (9): c[0..6] = lambda of points 1..7 (g_P = lambda * nu_L), c[7],c[8] = coordinates of g_X in
the basis (1,1,0),(0,0,1) of G_X = (X^[2])^perp.
"""
import random
POLY = {8: 0x11D, 10: 0x409, 12: 0x1053, 16: 0x1100B}

class F:
    def __init__(self, k):
        self.k = k; self.q = 1 << k
        self.exp = [0] * (2 * self.q); self.log = [0] * self.q
        x = 1
        for i in range(self.q - 1):
            self.exp[i] = x; self.log[x] = i
            x <<= 1
            if x & self.q: x ^= POLY[k]
        assert x == 1, "polynomial not primitive"
        for i in range(self.q - 1, 2 * self.q): self.exp[i] = self.exp[i - (self.q - 1)]
    def mul(self, a, b): return self.exp[self.log[a] + self.log[b]] if a and b else 0
    def inv(self, a):
        assert a; return self.exp[(self.q - 1) - self.log[a]]
    def rnd(self): return random.randrange(self.q)
    def rndnz(self): return random.randrange(1, self.q)

class Num:
    """dual number a + b*eps over GF(2^k); field set as class attribute"""
    f = None
    __slots__ = ("a", "b")
    def __init__(self, a, b=0): self.a = a; self.b = b
    def __add__(s, o): return Num(s.a ^ o.a, s.b ^ o.b)
    __sub__ = __add__
    def __mul__(s, o):
        f = Num.f
        return Num(f.mul(s.a, o.a), f.mul(s.a, o.b) ^ f.mul(s.b, o.a))
    def inv(s):
        f = Num.f; ia = f.inv(s.a)
        return Num(ia, f.mul(f.mul(ia, ia), s.b))          # char 2: d(1/x) = dx/x^2
    def sq(s): return Num(Num.f.mul(s.a, s.a), 0)            # char 2: d(x^2) = 0
    def iszero(s): return s.a == 0 and s.b == 0

def N(a): return Num(a, 0)
ZERO = Num(0, 0); ONE = Num(1, 0)

def dot(u, v):
    r = ZERO
    for a, b in zip(u, v): r = r + a * b
    return r
def cross(u, v):
    return [u[1] * v[2] + u[2] * v[1], u[2] * v[0] + u[0] * v[2], u[0] * v[1] + u[1] * v[0]]

LINE_OF = {1: 0, 2: 1, 3: 2, 4: 3, 5: 3, 6: 4, 7: 4}          # incident Lambda of single blocks
LINE_PTS = [(0, 1), (0, 2), (0, 3), (4, 5), (6, 7)]
H_X = [Num(1), Num(1), Num(0)]; H_X2 = [Num(0), Num(0), Num(1)]  # basis of G_X

class Params:
    """unknowns of the system; all entries are Num (dual numbers; eps-part = seed)"""
    def __init__(self, pts, b, th, c, hn):
        self.pts = pts          # 7 pairs (x,y) for points 1..7
        self.b = b              # parameter b
        self.th = th            # 4 values theta of P4,Q4,P5,Q5 (own marking parameters)
        self.c = c              # 9 coordinates of g
        self.hn = hn            # list of (n1,n2): H-normals (1,n1,n2)
        self.a = ONE            # a = 1 (global scaling of parameters)

def build(p):
    """returns dict with points, E, line normals, nu, t, g_P, Hnormals"""
    X = [ONE, ONE, ZERO]
    P = [X] + [[ONE, x, y] for (x, y) in p.pts]
    nE = [ZERO, ONE, ZERO]
    nl = [cross(P[a], P[b]) for (a, b) in LINE_PTS]
    nu = [[v.sq() for v in n] for n in nl]
    a, b, th = p.a, p.b, p.th
    t = [a, b, b, b, th[1], th[0], th[3], th[2]]          # eigenvalue of T_out on Y_P
    thp = [b, a, a, a, th[0], th[1], th[2], th[3]]         # own marking parameters
    h = {}                                                  # direction vectors of the 9 coordinates
    owner = []
    for m in range(7): h[m] = nu[LINE_OF[m + 1]]; owner.append(m + 1)
    h[7] = H_X; owner.append(0); h[8] = H_X2; owner.append(0)
    Hn = [[ONE, n1, n2] for (n1, n2) in p.hn]
    return dict(P=P, nE=nE, nl=nl, nu=nu, t=t, thp=thp, h=h, owner=owner, Hn=Hn)

def gvec(D, p, Pi):
    """g_P as 3-vector"""
    if Pi == 0:
        return [p.c[7] * H_X[i] + p.c[8] * H_X2[i] for i in range(3)]
    return [p.c[Pi - 1] * D["nu"][LINE_OF[Pi]][i] for i in range(3)]

def residuals(p):
    D = build(p); P = D["P"]; nE = D["nE"]; t = D["t"]
    g = [gvec(D, p, i) for i in range(8)]
    res = []
    xs = [dot(nE, P[i]) for i in range(8)]
    for r in range(3):
        s1 = ZERO; s2 = ZERO
        for i in range(8): s1 = s1 + xs[i] * g[i][r]; s2 = s2 + t[i] * xs[i] * g[i][r]
        res.append(s1); res.append(s2)                      # E1, E2
    for n in D["Hn"]:
        nu = [v.sq() for v in n]
        cj = [xs[i] * dot(n, P[i]).inv() for i in range(8)]
        Z = [[ZERO] * 3 for _ in range(3)]; Zp = [[ZERO] * 3 for _ in range(3)]; V = [ZERO] * 3
        for i in range(8):
            for r in range(3):
                for s in range(3):
                    e = cj[i] * P[i][r] * g[i][s]
                    Z[r][s] = Z[r][s] + e; Zp[r][s] = Zp[r][s] + t[i] * e
        for r in range(3):
            for i in range(8): V[r] = V[r] + t[i] * cj[i] * xs[i] * g[i][r]
        res += V
        e = [[ONE, ZERO, ZERO], [ZERO, ONE, ZERO], [ZERO, ZERO, ONE]]
        for ek in e:
            w = cross(nu, ek)
            for M in (Z, Zp):
                for r in range(3): res.append(dot(M[r], w))
    return res

# ---------------------------------------------------------------- linear algebra over F (plain ints)
def rref(f, M, ncols=None):
    M = [row[:] for row in M]; piv = []; r = 0
    nc = len(M[0]) if M else 0
    for col in range(nc):
        pr = None
        for i in range(r, len(M)):
            if M[i][col]: pr = i; break
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]
        iv = f.inv(M[r][col]); M[r] = [f.mul(x, iv) for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][col]:
                fac = M[i][col]; M[i] = [x ^ f.mul(fac, y) for x, y in zip(M[i], M[r])]
        piv.append(col); r += 1
        if r == len(M): break
    return M, piv
def rank(f, M): return len(rref(f, M)[1]) if M else 0
def nullspace(f, M, nc):
    if not M: return [[1 if i == j else 0 for i in range(nc)] for j in range(nc)]
    R, piv = rref(f, M); free = [c for c in range(nc) if c not in piv]; out = []
    for fc in free:
        v = [0] * nc; v[fc] = 1
        for i, pc in enumerate(piv): v[pc] = R[i][fc]
        out.append(v)
    return out

def cubic_rank(f, normals):
    mon = [(3,0,0),(2,1,0),(2,0,1),(1,2,0),(1,1,1),(1,0,2),(0,3,0),(0,2,1),(0,1,2),(0,0,3)]
    M = []
    for n in normals:
        row = []
        for (i, j, k) in mon:
            v = 1
            for idx, e in zip(range(3), (i, j, k)):
                for _ in range(e): v = f.mul(v, n[idx])
            row.append(v)
        M.append(row)
    return rank(f, M)
