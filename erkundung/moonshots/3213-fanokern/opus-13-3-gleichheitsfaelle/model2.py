# Außerhalb der Stufen, ungeprüft, kein Status.
"""Second model for beta = (5, 8, 8): coordinates fixed by the derived normal form.

Order of colours: a = 0 rigid (beta 5), b = 1, c = 2 with What_2 of dimension 8
(the equality colour).  Derived in the report (section 2):
  X = W_0 (+) What_2, W_0 = <e_0..e_4> the pure hull vectors of colour 0,
  the colour-0 package vectors r_1, r_2 lie in What_2,
  What_2 = <e_5..e_12> where e_5..e_{5+w-1} are pure basis vectors of colour 2.
Condition (exact, equivalent to E_Y + <classes> = E):
  (Mb) B_0, B_1, S project to a basis of A (x) (X/What_2)   [15 x 15]
  (Ma) B_2 and the n2(Omega) = l_0 (x) (rho_2 + sum_i t_{0,i} r_{i2}) span A (x) What_2 [24]
plus (redundant) the colour-0 form [21].
Points l_0 of the Omega are fixed by the counts m_P = 2 d_P + k_P.
"""
import itertools
from model import Circ, const_point

M = 13
W0 = list(range(5))
W2 = list(range(5, 13))
LINES = [frozenset(P for P in range(1, 8) if bin(f & P).count("1") % 2 == 0) for f in range(1, 8)]


def build2(S, pp, l0s, w=8, b1=8, threads=1, card=True, redundant=True, n1=True, time_limit=None):
    C = Circ(threads)
    if time_limit:
        from pycryptosat import Solver
        C.s = Solver(threads=threads, time_limit=time_limit)
    h = {"S": S, "pp": pp, "w": w}
    PP = [const_point(pp[0]), const_point(pp[1])]
    Pc = [const_point(x) for x in S]                    # points of e_0..e_4
    Pall_int = list(S) + list(pp)
    # colour-0 package vectors r_1, r_2 in What_2
    r0 = [[False] * 5 + C.vec(8) for _ in range(2)]
    hull = [[x == k for x in range(M)] for k in range(5)] + r0
    # colour 2: pure basis, first w fixed coordinate vectors
    R2 = [C.vec(3) for _ in range(8)]
    for v in R2:
        C.nonzero(v)
    V2 = []
    for j in range(8):
        if j < w:
            V2.append([x == 5 + j for x in range(M)])
        else:
            V2.append([False] * 5 + C.vec(w) + [False] * (8 - w))
    for j in range(w - 1):
        C.lex_le(R2[j][::-1], R2[j + 1][::-1])
    for j in range(w, 7):
        C.lex_le(R2[j][::-1] + V2[j][::-1], R2[j + 1][::-1] + V2[j + 1][::-1])
    r2 = [[False] * 5 + C.vec(8) for _ in range(2)]
    D2 = (R2 + PP, V2 + r2)
    # colour 1
    R1 = [C.vec(3) for _ in range(b1)]
    for v in R1:
        C.nonzero(v)
    V1 = [C.vec(M) for _ in range(b1)]
    for j in range(b1 - 1):
        C.lex_le(R1[j][::-1] + V1[j][::-1], R1[j + 1][::-1] + V1[j + 1][::-1])
    r1 = [C.vec(M) for _ in range(2)]
    D1 = (R1 + PP, V1 + r1)
    h.update(R2=R2, V2=V2, r2=r2, R1=R1, V1=V1, r1=r1, r0=r0)

    def member(D, l, rho):
        R, V = D
        g = C.vec(len(R))
        GR = [[C.AND(g[j], R[j][a]) for a in range(3)] for j in range(len(R))]
        for a in range(3):
            for x in range(M):
                terms = [C.AND(l[a], rho[x])] + [C.AND(GR[j][a], V[j][x]) for j in range(len(R))]
                C.xor_eq(terms, False)
        return g

    Om = []
    for o, P0 in enumerate(l0s):
        l0 = const_point(P0)
        l1 = C.vec(3)
        l2 = [C.XOR([l0[a], l1[a]]) for a in range(3)]
        C.nonzero(l1)
        C.nonzero(l2)
        cc = [C.var() if Pall_int[k] == P0 else False for k in range(7)]
        C.nonzero(cc)                                    # rho_0 != 0 (derived)
        rho0 = [C.XOR([C.AND(cc[k], hull[k][x]) for k in range(7)]) for x in range(M)]
        rho1 = [cc[x] for x in range(5)] + C.vec(8)
        rho2 = [C.XOR([rho0[x], rho1[x]]) for x in range(M)]
        g1 = member(D1, l1, rho1)
        g2 = member(D2, l2, rho2)
        t0 = [cc[5], cc[6]]
        t1 = [g1[b1], g1[b1 + 1]]
        t2 = [g2[8], g2[9]]
        for i in range(2):
            C.xor_eq([t0[i], t1[i], t2[i]], False)
        Om.append({"P0": P0, "l0": l0, "l1": l1, "c": cc, "rho0": rho0, "rho1": rho1,
                   "rho2": rho2, "t0": t0, "t1": t1, "t2": t2})
    for o in range(len(Om) - 1):
        a, b = Om[o], Om[o + 1]
        if a["P0"] == b["P0"]:
            C.lex_le(a["l1"][::-1] + a["c"][::-1], b["l1"][::-1] + b["c"][::-1])
    h["Om"] = Om

    # (Mb) A (x) (X / What_2), coordinates (a, x), x in W0
    Mb = []
    for k in range(5):
        Mb.append([Pc[k][a] if x == k else False for a in range(3) for x in W0])
    for j in range(b1):
        Mb.append([C.AND(R1[j][a], V1[j][x]) for a in range(3) for x in W0])
    for i in range(2):
        Mb.append([C.AND(PP[i][a], r1[i][x]) for a in range(3) for x in W0])
    C.full_column_rank(Mb, 15)
    # (Ma) A (x) What_2
    Ma = []
    for j in range(8):
        Ma.append([C.AND(R2[j][a], V2[j][x]) for a in range(3) for x in W2])
    for om in Om:
        y = [C.XOR([om["rho2"][x]] + [C.AND(om["t0"][i], r2[i][x]) for i in range(2)]) for x in W2]
        Ma.append([C.AND(om["l0"][a], y[xi]) for a in range(3) for xi in range(8)])
    C.full_column_rank(Ma, 24)
    if redundant:
        # colour-0 form in hull coordinates: B_0 and n0 = l_1 (x) c + sum t_{1,i} PP_i (x) eps_{5+i}
        Mc = []
        for k in range(5):
            Mc.append([Pc[k][a] if x == k else False for a in range(3) for x in range(7)])
        for om in Om:
            row = []
            for a in range(3):
                for k in range(7):
                    terms = [C.AND(om["l1"][a], om["c"][k])]
                    if k >= 5:
                        terms.append(C.AND(om["t1"][k - 5], PP[k - 5][a]))
                    row.append(C.XOR(terms))
            Mc.append(row)
        C.full_column_rank(Mc, 21)
    if n1:
        # (N1) A (x) r_i  in  PP_i (x) What_2 + B_2   (derived, report section 3)
        R2all = R2
        for i in range(2):
            for a0 in range(3):
                avec = [a == a0 for a in range(3)]
                v = [False] * 5 + C.vec(8)
                g = C.vec(8)
                GR = [[C.AND(g[j], R2[j][a]) for a in range(3)] for j in range(8)]
                for a in range(3):
                    for x in range(M):
                        terms = [C.AND(avec[a], r0[i][x]), C.AND(PP[i][a], v[x])] + \
                            [C.AND(GR[j][a], V2[j][x]) for j in range(8)]
                        C.xor_eq(terms, False)
    if card:
        mP = {P: l0s.count(P) for P in range(1, 8)}
        # indicator R2_j == P
        ind = {}
        for P in range(1, 8):
            for j in range(8):
                lits = [R2[j][a] if (P >> a) & 1 else C.neg(R2[j][a]) for a in range(3)]
                e = C.AND(C.AND(lits[0], lits[1]), lits[2])
                ind[P, j] = e
        for P in range(1, 8):
            bound = 8 - mP[P]
            if bound < 8:
                for sub in itertools.combinations(range(8), bound + 1):
                    C.clause([C.neg(ind[P, j]) for j in sub])
        for L in LINES:
            bound = 16 - sum(mP[P] for P in L)
            if bound < 8:
                for sub in itertools.combinations(range(8), bound + 1):
                    # not all of sub on L
                    onL = [C.XOR([ind[P, j] for P in L]) for j in sub]   # at most one P matches
                    C.clause([C.neg(x) for x in onL])
    return C, h


def bitsof(sol, v):
    return [int(b) if isinstance(b, bool) else int(bool(sol[b])) for b in v]


def toint(bs):
    return sum(b << i for i, b in enumerate(bs))


def extract2(sol, h, b1=8):
    """Translate into the format of checker.py (hull vectors become coordinates)."""
    S, pp = h["S"], h["pp"]
    r0 = [toint(bitsof(sol, v)) for v in h["r0"]]
    hull = [1 << k for k in range(5)] + r0
    cfg = {"m": M, "n0": 5, "b1": b1, "b2": 8, "pp": list(pp), "P": list(S) + list(pp),
           "hull": hull}
    cfg["D1"] = [[toint(bitsof(sol, R)), toint(bitsof(sol, V))] for R, V in zip(h["R1"], h["V1"])] + \
        [[pp[i], toint(bitsof(sol, h["r1"][i]))] for i in range(2)]
    cfg["D2"] = [[toint(bitsof(sol, R)), toint(bitsof(sol, V))] for R, V in zip(h["R2"], h["V2"])] + \
        [[pp[i], toint(bitsof(sol, h["r2"][i]))] for i in range(2)]
    cfg["Omega"] = [[om["P0"], toint(bitsof(sol, om["l1"])), toint(bitsof(sol, om["rho0"])),
                     toint(bitsof(sol, om["rho1"]))] for om in h["Om"]]
    return cfg
