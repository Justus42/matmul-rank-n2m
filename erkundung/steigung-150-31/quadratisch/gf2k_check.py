"""Pointwise checks over GF(2^k) (and GF(7) for contrast) of the identities
used in the report: (8) triangle coupling, (14) lift identity, the shape of
ker G in characteristic 2, the diagonal kernel n^[2], and the vanishing of the
c-terms when psi is applied to a diagonal relation.  Random data, fixed seed."""
import random

random.seed(20261206)


class GF2k:
    def __init__(self, k, poly):
        self.k, self.poly, self.q = k, poly, 1 << k

    def add(self, a, b): return a ^ b
    def sub(self, a, b): return a ^ b
    def neg(self, a): return a

    def mul(self, a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a >> self.k:
                a ^= self.poly
        return r

    def rnd(self): return random.randrange(self.q)
    def two(self): return 0
    name = property(lambda self: f"GF(2^{self.k})")


class GFp:
    def __init__(self, p): self.p = p; self.q = p
    def add(self, a, b): return (a + b) % self.p
    def sub(self, a, b): return (a - b) % self.p
    def neg(self, a): return (-a) % self.p
    def mul(self, a, b): return (a * b) % self.p
    def rnd(self): return random.randrange(self.p)
    def two(self): return 2 % self.p
    name = property(lambda self: f"GF({self.p})")


def ssum(F, xs):
    r = 0
    for x in xs:
        r = F.add(r, x)
    return r


def check_lift(F, trials=2000):
    """(14): psi(a_i h) = a_i psi(h) + u_i(h) - c_i h at an Omega point, where
    u_i(h) = pi(a_i h) - a_i pi(h) + c_i h, psi(j) = pi(j) + b0 j, c_i = b_i - a_i b0."""
    bad = 0
    for _ in range(trials):
        a1, a2, b0, b1, b2, h, pih, pia1h, pia2h = (F.rnd() for _ in range(9))
        a = [1, a1, a2]; b = [b0, b1, b2]
        pia = [pih, pia1h, pia2h]
        for i in (1, 2):
            c = F.sub(b[i], F.mul(a[i], b0))
            u = F.add(F.sub(pia[i], F.mul(a[i], pih)), F.mul(c, h))
            psi_ai_h = F.add(pia[i], F.mul(b0, F.mul(a[i], h)))
            psi_h = F.add(pih, F.mul(b0, h))
            rhs = F.sub(F.add(F.mul(a[i], psi_h), u), F.mul(c, h))
            bad += psi_ai_h != rhs
    return bad


def check_triangle(F, trials=2000):
    """(8): on Omega, for T upper triangular with entries in E (psi = 0), and
    pi(a_l t) = u_l(t) - b_l t, one has
    u_B(j) = sum_i a_i f_i - b^T (T + T^T) a,  j = T a,  f_i = sum_l u_l(T_il)."""
    bad = 0
    for _ in range(trials):
        a = [1, F.rnd(), F.rnd()]; b = [F.rnd() for _ in range(3)]
        T = [[F.rnd() if l >= i else 0 for l in range(3)] for i in range(3)]
        # error values u_l(T_il), with u_0 = 0
        U = [[F.rnd() if (l >= i and l > 0) else 0 for l in range(3)] for i in range(3)]
        pi_aT = [[F.sub(U[i][l], F.mul(b[l], T[i][l])) for l in range(3)] for i in range(3)]
        j = [ssum(F, (F.mul(a[l], T[i][l]) for l in range(3))) for i in range(3)]
        pij = [ssum(F, pi_aT[i]) for i in range(3)]
        theta = ssum(F, (F.mul(b[i], j[i]) for i in range(3)))
        uB = F.sub(ssum(F, (F.mul(a[i], pij[i]) for i in range(3))), theta)
        f = [ssum(F, U[i]) for i in range(3)]
        S = [[F.add(T[i][l], T[l][i]) for l in range(3)] for i in range(3)]
        G = [ssum(F, (F.mul(S[i][l], a[l]) for l in range(3))) for i in range(3)]
        thetaG = ssum(F, (F.mul(b[i], G[i]) for i in range(3)))
        rhs = F.sub(ssum(F, (F.mul(a[i], f[i]) for i in range(3))), thetaG)
        bad += uB != rhs
    return bad


def check_kerG_char2(F, trials=2000):
    """char 2: (T+T^T)a = 0 iff x01 = a2 x12 and x02 = a1 x12 (row 0 then automatic);
    and then a^T T a = x00 + a1^2 x11 + a2^2 x22 + a1 a2 x12."""
    bad = 0
    for _ in range(trials):
        a1, a2 = F.rnd(), F.rnd()
        x00, x11, x22, x12 = (F.rnd() for _ in range(4))
        x01, x02 = F.mul(a2, x12), F.mul(a1, x12)
        a = [1, a1, a2]
        T = [[x00, x01, x02], [0, x11, x12], [0, 0, x22]]
        S = [[F.add(T[i][l], T[l][i]) for l in range(3)] for i in range(3)]
        G = [ssum(F, (F.mul(S[i][l], a[l]) for l in range(3))) for i in range(3)]
        bad += any(G)
        q = ssum(F, (F.mul(a[i], F.mul(T[i][l], a[l])) for i in range(3) for l in range(3)))
        q2 = ssum(F, [x00, F.mul(F.mul(a1, a1), x11), F.mul(F.mul(a2, a2), x22), F.mul(F.mul(a1, a2), x12)])
        bad += q != q2
        # converse: random x01 with row 1 violated must give G != 0
        y01 = F.add(x01, 1)
        T[0][1] = y01
        S = [[F.add(T[i][l], T[l][i]) for l in range(3)] for i in range(3)]
        G = [ssum(F, (F.mul(S[i][l], a[l]) for l in range(3))) for i in range(3)]
        bad += not any(G)
    return bad


def check_diag(F, trials=2000):
    """char 2, a and b independent: {e : sum a_i^2 e_i = 0 = sum b_i^2 e_i} = span n^[2],
    n = a x b.  Brute force over all e for small fields only."""
    bad = 0
    for _ in range(trials):
        a = [1, F.rnd(), F.rnd()]; b = [F.rnd() for _ in range(3)]
        n = [F.sub(F.mul(a[1], b[2]), F.mul(a[2], b[1])),
             F.sub(F.mul(a[2], b[0]), F.mul(a[0], b[2])),
             F.sub(F.mul(a[0], b[1]), F.mul(a[1], b[0]))]
        if not any(n):
            continue
        sq = lambda v: [F.mul(t, t) for t in v]
        a2, b2, n2 = sq(a), sq(b), sq(n)
        dot = lambda u, w: ssum(F, (F.mul(x, y) for x, y in zip(u, w)))
        bad += dot(a2, n2) != 0 or dot(b2, n2) != 0
        if F.q <= 16:
            sols = [(e0, e1, e2) for e0 in range(F.q) for e1 in range(F.q) for e2 in range(F.q)
                    if dot(a2, (e0, e1, e2)) == 0 and dot(b2, (e0, e1, e2)) == 0]
            bad += len(sols) != F.q
    return bad


def check_diag_psi(F, trials=2000):
    """psi applied to the diagonal relation (e0, a1 e1, a2 e2) gives the error identity
    plus the term -2 (c1 a1 e1 + c2 a2 e2); it vanishes exactly in characteristic 2."""
    bad = 0
    for _ in range(trials):
        a1, a2, b0, b1, b2, e1, e2 = (F.rnd() for _ in range(7))
        c1 = F.sub(b1, F.mul(a1, b0)); c2 = F.sub(b2, F.mul(a2, b0))
        term = F.mul(F.two(), F.add(F.mul(c1, F.mul(a1, e1)), F.mul(c2, F.mul(a2, e2))))
        bad += (term == 0) != (F.two() == 0 or (F.add(F.mul(c1, F.mul(a1, e1)), F.mul(c2, F.mul(a2, e2))) == 0))
    return bad


fields = [GF2k(2, 0b111), GF2k(4, 0b10011), GF2k(8, 0b100011011), GFp(7)]
for F in fields:
    print(F.name,
          "lift(14) bad:", check_lift(F),
          "| triangle(8) bad:", check_triangle(F),
          "| diag psi bad:", check_diag_psi(F),
          end="")
    if isinstance(F, GF2k):
        print(" | kerG char2 bad:", check_kerG_char2(F), "| diag n^[2] bad:", check_diag(F, 300 if F.q <= 16 else 2000))
    else:
        print()
# contrast: in odd characteristic the char-2 kernel shape fails
F = GFp(7)
cnt = 0
for _ in range(2000):
    a1, a2 = F.rnd(), F.rnd(); x00, x11, x22, x12 = (F.rnd() for _ in range(4))
    a = [1, a1, a2]
    T = [[x00, F.mul(a2, x12), F.mul(a1, x12)], [0, x11, x12], [0, 0, x22]]
    S = [[F.add(T[i][l], T[l][i]) for l in range(3)] for i in range(3)]
    G = [ssum(F, (F.mul(S[i][l], a[l]) for l in range(3))) for i in range(3)]
    cnt += any(G)
print("GF(7): char-2 kernel shape gives G != 0 in", cnt, "of 2000 trials")
