# Inactive models: kappa oriented lines (p, q, r = p^q) and local codes L[c] (words as bit masks
# over the inactives, each word inside one colour-c group).  Formal space F = F2^(2 kappa),
# colour-c value of inactive i: a_i (c = 0), b_i (c = 1), a_i + b_i (c = 2).
# K = sum of the embedded words, X_in = F / K.
from f2 import *
def cval(i, c):
    return (1 << 2 * i) if c == 0 else (1 << (2 * i + 1)) if c == 1 else (3 << 2 * i)
class Inactive:
    def __init__(s, Tp, L):
        s.Tp = [tuple(t) for t in Tp]; s.L = L; s.n = len(Tp); s.W = 2 * s.n
        s.Kgen = [sum(cval(i, c) for i in range(s.n) if w >> i & 1) for c in range(3) for w in L[c]]
        s.Kb = {}
        for v in s.Kgen:
            add(s.Kb, v)
        s.dimK = len(s.Kb)
    def ten(s, P, f):
        # tensor P (x) f in A (x) F, A = F2^3, coordinates a*W + bit
        t = 0
        for a in range(3):
            if P >> a & 1:
                t |= f << (a * s.W)
        return t
    def relations(s):
        """per-colour point relations rho_c, total relations rho (B_in, in X_in) and the
        K4 defect delta (cross classes q_i (x) x_i modulo B_in), via canonical forms in X_in"""
        nf = lambda v: normal_form(s.Kb, v)
        pts = []; per = []; tot_b = 0
        for c in range(3):
            ts = []; b = 0
            for P in range(1, 8):
                mem = [i for i in range(s.n) if s.Tp[i][c] == P]
                if not mem:
                    continue
                gb = span_basis([nf(cval(i, c)) for i in mem])
                b += len(gb); ts += [s.ten(P, v) for v in gb]
            per.append(b - rank(ts)); pts += ts; tot_b += b
        rho = tot_b - rank(pts)
        cross = [s.ten(s.Tp[i][1], nf(cval(i, 0))) for i in range(s.n)]
        delta = s.n - (rank(pts + cross) - rank(pts))
        return per, rho, delta
    def local_k4_bad(s):
        """groups (c, P) whose map D_{c,P}: (A/P) (x) L_{c,P} -> F2^group is not injective"""
        bad = []
        for c in range(3):
            byg = {}
            for w in s.L[c]:
                i0 = (w & -w).bit_length() - 1
                byg.setdefault(s.Tp[i0][c], []).append(w)
            for P, ws in byg.items():
                if len(image_D(s.Tp, ws)) < 2 * len(span_basis(ws)):
                    bad.append((c, P))
        return bad
def nform(Tp, i, x):
    # n_i(x): the linear form on A with kernel the line of inactive i
    return 0 if (x == 0 or x in Tp[i]) else 1
def image_D(Tp, words):
    # span of N(a (x) lambda) = (n_i(a) lambda_i)_i over a in A, lambda in words
    vs = []
    for lam in words:
        for a in (1, 2, 4):
            vs.append(sum(1 << i for i in range(len(Tp)) if lam >> i & 1 and nform(Tp, i, a)))
    return span_basis(vs)
