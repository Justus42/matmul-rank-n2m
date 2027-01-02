"""Real binary algorithms for <3,2,m>: Brent check, Fable's counts, Lambda, S, rho,
Delta_Omega, six normals, ND, CF0, and the map C_H -> defect space on real data."""
import json, os, sys, itertools
import gf2
from fano import pdot, box, BOXES, POINTS
from zertifikat import build_L, build_R, fano_kernel_rows, same_space

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))


def mat_from_strings(M):
    """List of row ints (bit k = column k)."""
    return [sum(int(x) << k for k, x in enumerate(row)) for row in M]


def load_products(path):
    d = json.load(open(path))
    prods = d["products"] if isinstance(d, dict) else d
    m = len(prods[0]["v"][0])
    out = []
    for p in prods:
        A = mat_from_strings(p["u"])   # 3 rows, 2 cols
        B = mat_from_strings(p["v"])   # 2 rows, m cols
        C = mat_from_strings(p["w"])   # 3 rows, m cols
        out.append((A, B, C))
    return m, out


def load_terms(path, layout):
    d = json.load(open(path))
    m = d["m"]
    out = []
    for a, b, c in d["terms"]:
        if layout == "rowmajor":
            A = [(a >> (2 * i)) & 3 for i in range(3)]
            B = [(b >> (m * j)) & ((1 << m) - 1) for j in range(2)]
            C = [(c >> (m * i)) & ((1 << m) - 1) for i in range(3)]
        else:
            raise ValueError(layout)
        out.append((A, B, C))
    return m, out


def brent(m, prods):
    """Check sum_t A[i][j] B[j'][k] C[i'][k'] = [i=i'][j=j'][k=k'] over GF(2)."""
    T = {}
    for A, B, C in prods:
        ea = [(i, j) for i in range(3) for j in range(2) if (A[i] >> j) & 1]
        eb = [(j, k) for j in range(2) for k in range(m) if (B[j] >> k) & 1]
        ec = [(i, k) for i in range(3) for k in range(m) if (C[i] >> k) & 1]
        for x in ea:
            for y in eb:
                for z in ec:
                    key = (x, y, z)
                    if key in T:
                        del T[key]
                    else:
                        T[key] = 1
    target = {((i, j), (j, k), (i, k)) for i in range(3) for j in range(2) for k in range(m)}
    return set(T) == target


def tensor(l, x, m):
    v = 0
    for i in range(3):
        if (l >> i) & 1:
            v |= x << (i * m)
    return v


def analyse(name, m, prods, H=(17, 34, 28), verbose=True):
    r = len(prods)
    k = 5 * m - r
    out = {"name": name, "m": m, "r": r, "k": k}
    ok = brent(m, prods)
    out["brent"] = ok
    full = (1 << m) - 1
    ells, rhos = [], []
    for A, B, C in prods:
        col0 = sum(((A[i] >> 0) & 1) << i for i in range(3))
        col1 = sum(((A[i] >> 1) & 1) << i for i in range(3))
        ell = (col0, col1, col0 ^ col1)              # colours 0,1,2 = v1, v2, v1+v2
        rho = (B[1], B[0], B[0] ^ B[1])              # B^T J v_c
        ells.append(ell)
        rhos.append(rho)
    paths = [[tensor(ells[t][c], rhos[t][c], m) for c in range(3)] for t in range(r)]
    D = [gf2.basis([paths[t][c] for t in range(r)]) for c in range(3)]
    V0 = gf2.basis(D[0] + D[1] + D[2])
    Vpath = gf2.basis([paths[t][0] | (paths[t][1] << (3 * m)) | (paths[t][2] << (6 * m)) for t in range(r)])
    Om = [t for t in range(r) if all(ells[t][c] for c in range(3))]
    Y = [[t for t in range(r) if ells[t][c] == 0] for c in range(3)]
    o = len(Om)
    codim = 3 * m - len(V0)
    s1 = o - codim
    s2 = sum(len(x) for x in D) - len(V0)
    s3 = sum(len(Vpath) - len(D[c]) - len(Y[c]) for c in range(3))
    out.update(o=o, dimV0=len(V0), dimD=[len(x) for x in D], dimVpath=len(Vpath),
               W1=(len(Vpath) == r - 3 * m), s=(s1, s2, s3), Y=[len(y) for y in Y])
    out["count_identity"] = (2 * r == 12 * m - 2 * o + s1 + s2 + s3)
    # classes
    V0piv = gf2.reduce_basis(V0)
    cls = [tensor(ells[t][0], rhos[t][1], m) for t in Om]
    out["class_rank"] = gf2.rank(V0 + cls) - len(V0)
    # frames and boxes
    normal = {}
    for t in Om:
        P0, P1, P2 = ells[t]
        ns = [n for n in POINTS if pdot(P0, n) == 0 and pdot(P1, n) == 0]
        assert len(ns) == 1
        normal[t] = ns[0]
    boxes = {B: [] for B in range(21)}
    for idx, t in enumerate(Om):
        for c in range(3):
            boxes[box(ells[t][c], c)].append((idx, t, c))
    G = [gf2.basis([rhos[t][c] for (_, t, c) in boxes[B]]) for B in range(21)]
    Xp = gf2.basis([rhos[t][c] for t in Om for c in range(3)])
    l = m - len(Xp)
    DOm = gf2.basis([paths[t][c] for t in Om for c in range(3)])
    dOm = sum(len(g) for g in G) - len(DOm)
    out.update(l=l, w=len(Xp), DeltaOmega=dOm, dimDOm=len(DOm))
    # split Delta_Omega = e_tot + eps_Omega (point defect per colour + colour overlap)
    rc = []
    etot = 0
    for c in range(3):
        sp = gf2.basis([paths[t][c] for t in Om])
        rc.append(len(sp))
        etot += sum(len(G[box(P, c)]) for P in POINTS) - len(sp)
    out["e_tot"] = etot
    out["eps_Omega"] = sum(rc) - len(DOm)
    # rectangle test: x with V (x) x inside V0
    sets = []
    for i in range(3):
        # x with e_i (x) x in V0: x in the preimage of V0 under x -> e_i (x) x
        gens = [1 << (i * m + kk) for kk in range(m)]
        inter = gf2.intersect(gens, V0)
        sets.append([(v >> (i * m)) & full for v in inter])
    rect = gf2.intersect(gf2.intersect(sets[0], sets[1]), sets[2]) if all(sets) else []
    out["rectangle_in_V0"] = len(rect)
    # Lambda
    rows = []
    for B in range(21):
        for bit in range(m):
            row = 0
            for (idx, t, c) in boxes[B]:
                if (rhos[t][c] >> bit) & 1:
                    row |= 1 << idx
            if row:
                rows.append(row)
    Lam = gf2.nullspace(rows, o)
    b = len(Lam)
    f = [sum(((Lam[i] >> idx) & 1) << i for i in range(b)) for idx in range(o)]
    U = [gf2.basis([f[idx] for (idx, _, _) in boxes[B]]) for B in range(21)]
    S = sum(len(u) for u in U)
    # group rank rho
    eqs = []
    for i in range(b):
        for B in range(21):
            e = 0
            for (idx, t, c) in boxes[B]:
                if (Lam[i] >> idx) & 1:
                    if c == 0:
                        e ^= 1 << (2 * idx)
                    elif c == 1:
                        e ^= 1 << (2 * idx + 1)
                    else:
                        e ^= (1 << (2 * idx)) | (1 << (2 * idx + 1))
            if e:
                eqs.append(e)
    rho = gf2.rank(eqs)
    out.update(b=b, S=S, rho=rho, rho_is_S_minus_b=(rho == S - b))
    # six normals: U_n + U_n' = Lambda^*
    Un = {n: gf2.basis([f[idx] for idx, t in enumerate(Om) if normal[t] == n]) for n in POINTS}
    out["six_normals"] = all(gf2.rank(Un[n] + Un[n2]) == b for n, n2 in itertools.combinations(POINTS, 2))
    # balance inequalities
    out["b_lower"] = 2 * k + s2 + s3 + 2 * l - dOm
    out["rho_upper"] = m + 2 * k + l + s1 + s2 + s3
    out["rho_le_2o_minus_w"] = rho <= 2 * o - len(Xp)
    out["GP"] = (S + dOm, 10 * b)
    out["ST16D_rhs"] = 16 * k + 17 * l + 8 * (s2 + s3) - 10 * (s1 + dOm)
    # ---------- ND on real data ----------
    off, tot = [], 0
    for B in range(21):
        off.append(tot)
        tot += 3 * len(U[B])
    ucoef = {}
    def uc(B, vec):
        key = (B, vec)
        if key not in ucoef:
            ucoef[key] = gf2.coords(U[B], vec) if vec else 0
        return ucoef[key]
    eqZ = []
    for idx, t in enumerate(Om):
        n = normal[t]
        Bs = [box(ells[t][c], c) for c in range(3)]
        if f[idx] == 0:
            continue
        for c in (1, 2):
            e = 0
            for B in (Bs[0], Bs[c]):
                cf = uc(B, f[idx])
                for i in range(len(U[B])):
                    if (cf >> i) & 1:
                        for j in range(3):
                            if (n >> j) & 1:
                                e ^= 1 << (off[B] + 3 * i + j)
            eqZ.append(e)
    Z = gf2.nullspace(eqZ, tot)
    out["dimZ"] = len(Z)
    out["ND"] = (len(Z) - S - 3 * b, dOm)
    # CF0 on a basis of Z
    def gval(g, B, vec):
        cf = uc(B, vec)
        x = 0
        for i in range(len(U[B])):
            if (cf >> i) & 1:
                x ^= (g >> (off[B] + 3 * i)) & 7
        return x
    def decompose(P0, P1, P2, gs):
        g0, g1, g2 = gs
        s_, t_ = g0 ^ g2, g1 ^ g2
        al = ga = be = ga2 = None
        for a in range(2):
            for gg in range(2):
                if ((P0 if a else 0) ^ (P2 if gg else 0)) == s_:
                    al, ga = a, gg
                if ((P1 if a else 0) ^ (P2 if gg else 0)) == t_:
                    be, ga2 = a, gg
        return al, be, ga, ga2
    cf0_ok = True
    for g in Z:
        for idx, t in enumerate(Om):
            if f[idx] == 0:
                continue
            Bs = [box(ells[t][c], c) for c in range(3)]
            gs = [gval(g, Bs[c], f[idx]) for c in range(3)]
            al, be, ga, ga2 = decompose(*ells[t], gs)
            if ga is None or ga2 is None or ga != ga2:
                cf0_ok = False
    out["CF0_on_Z"] = cf0_ok
    # ---------- C, C_H and the defect map on real data ----------
    M = [gf2.annihilator(U[B], b) if b else [] for B in range(21)]
    Lcols = build_L()
    R = build_R()
    Lpiv = gf2.reduce_basis(Lcols)
    # variables: coefficients of a_B in basis M[B]
    moff, mt = [], 0
    for B in range(21):
        moff.append(mt)
        mt += len(M[B])
    def a_of(x):
        """a_B in Lambda coordinates (b-bit ints) from variable vector x."""
        res = []
        for B in range(21):
            v = 0
            for i in range(len(M[B])):
                if (x >> (moff[B] + i)) & 1:
                    v ^= M[B][i]
            res.append(v)
        return res
    # syndrome condition via cokernel of L
    Q = gf2.nullspace(Lcols, 84)
    condC = []
    for q in Q:
        sq = [gf2.dot(q, R[B]) for B in range(21)]
        for j in range(b):
            row = 0
            for B in range(21):
                if sq[B]:
                    for i in range(len(M[B])):
                        if (M[B][i] >> j) & 1:
                            row ^= 1 << (moff[B] + i)
            condC.append(row)
    Cb = gf2.nullspace(condC, mt) if mt else []
    # same space with the (1,P) (x) C_c description
    condF = []
    for frow in fano_kernel_rows():
        for j in range(b):
            row = 0
            for B in range(21):
                if (frow >> B) & 1:
                    for i in range(len(M[B])):
                        if (M[B][i] >> j) & 1:
                            row ^= 1 << (moff[B] + i)
            condF.append(row)
    CF = gf2.nullspace(condF, mt) if mt else []
    out["C_forms_agree"] = same_space(Cb, CF) if (Cb or CF) else True
    out["dimC"] = (len(Cb), 13 * b - S)
    def CH_of(Hb):
        Hperp = gf2.nullspace(list(Hb), 6)
        zdef = []
        for i in range(3):
            P = 1 << i
            zdef.append((box(P, 0), box(P, 2)))
        for i in range(3):
            P = 1 << i
            zdef.append((box(P, 1), box(P, 2)))
        rows_ = []
        for phi in Hperp:
            for j in range(b):
                row = 0
                for i6 in range(6):
                    if (phi >> i6) & 1:
                        for B in zdef[i6]:
                            for i in range(len(M[B])):
                                if (M[B][i] >> j) & 1:
                                    row ^= 1 << (moff[B] + i)
                rows_.append(row)
        # restrict to C
        if not Cb:
            return []
        rr = []
        for row in rows_:
            rb = 0
            for ci, cvec in enumerate(Cb):
                if gf2.dot(row, cvec):
                    rb |= 1 << ci
            rr.append(rb)
        ker = gf2.nullspace(rr, len(Cb))
        res = []
        for x in ker:
            v = 0
            for ci in range(len(Cb)):
                if (x >> ci) & 1:
                    v ^= Cb[ci]
            res.append(v)
        return gf2.basis(res)
    def solveL(y):
        # find h with L h = y (columns Lcols), via augmented nullspace
        cols = Lcols + [y]
        rows_ = gf2.transpose(cols, 84)
        ker = gf2.nullspace(rows_, 64)
        piv = gf2.reduce_basis(ker)
        for v in piv.values():
            if (v >> 63) & 1:
                return v & ((1 << 63) - 1)
        raise ValueError("not in image")
    def defect(x):
        aB = a_of(x)
        hs = []
        for j in range(b):
            y = 0
            for B in range(21):
                if (aB[B] >> j) & 1:
                    y ^= R[B]
            hs.append(solveL(y))
        d = [0] * 21
        for idx, t in enumerate(Om):
            if f[idx] == 0:
                continue
            Bs = [box(ells[t][c], c) for c in range(3)]
            gs = []
            for c in range(3):
                x3 = 0
                for j in range(b):
                    if (f[idx] >> j) & 1:
                        x3 ^= (hs[j] >> (3 * Bs[c])) & 7
                gs.append(x3)
            n = normal[t]
            assert len({pdot(g_, n) for g_ in gs}) == 1, "not a normal solution"
            al, be, ga, ga2 = decompose(*ells[t], gs)
            assert ga == ga2, "CF0 violated"
            for c, coef in ((0, al), (1, be), (2, ga)):
                if coef:
                    d[Bs[c]] ^= rhos[t][c]
        # d lies in the defect space
        tot_ = 0
        for B in range(21):
            P, c = BOXES[B]
            tot_ ^= tensor(P, d[B], m)
        assert tot_ == 0
        return sum(d[B] << (B * m) for B in range(21))
    CH = CH_of(H)
    dvecs = [defect(x) for x in CH]
    out["C_H"] = (len(CH), 10 * b - S, gf2.rank(dvecs), dOm)
    out["_CH_of"] = CH_of
    out["_defect"] = defect
    if verbose:
        show(out)
    return out


def show(o):
    print("== %s: m=%d r=%d k=%d Brent=%s" % (o["name"], o["m"], o["r"], o["k"], o["brent"]))
    print("   |Omega|=%d, |Y_c|=%s, dim D_c=%s, dim V0=%d, dim V_path=%d (W1: %s)" % (
        o["o"], o["Y"], o["dimD"], o["dimV0"], o["dimVpath"], o["W1"]))
    print("   sigma1,2,3=%s; identity 2r = 12m - 2o + sigma: %s; class rank %d" % (
        o["s"], o["count_identity"], o["class_rank"]))
    print("   Delta_Omega = e_tot + eps_Omega = %d + %d (eps_Omega <= sigma2 = %d); rectangles V(x)x in V0: dim %d" % (
        o["e_tot"], o["eps_Omega"], o["s"][1], o["rectangle_in_V0"]))
    print("   l=%d (w=%d), Delta_Omega=%d, b=%d, S=%d, rho=%d, rho=S-b: %s, six normals: %s" % (
        o["l"], o["w"], o["DeltaOmega"], o["b"], o["S"], o["rho"], o["rho_is_S_minus_b"], o["six_normals"]))
    print("   b >= 2k+s2+s3+2l-DOm: %d >= %d ; rho <= m+2k+l+s: %d <= %d ; rho <= 2o-w: %s" % (
        o["b"], o["b_lower"], o["rho"], o["rho_upper"], o["rho_le_2o_minus_w"]))
    print("   GP: S + DOm = %d >= 10b = %d ; ST16Delta: m = %d >= rhs %d" % (
        o["GP"][0], o["GP"][1], o["m"], o["ST16D_rhs"]))
    print("   ND: dim Z = %d, dim Z - S - 3b = %d <= DOm = %d ; CF0 on all of Z: %s" % (
        o["dimZ"], o["ND"][0], o["ND"][1], o["CF0_on_Z"]))
    print("   C: dim %d (lower bound 13b-S = %d), two descriptions agree: %s" % (
        o["dimC"][0], o["dimC"][1], o["C_forms_agree"]))
    print("   C_H (H=<17,34,28>): dim %d (lower bound 10b-S = %d), rank of defect map %d, DOm = %d" % o["C_H"])


def inputs():
    pf = os.path.join(REPO, "erkundung", "steigung-fuenf", "pappus")
    mrd = os.path.join(REPO, "erkundung", "char2-allgemein", "chatgpt-sechzehner-fano-mrd")
    res = []
    for fn in ("3x2x16-r79-gf2.json", "3x2x17-r84-gf2.json", "3x2x18-r89-gf2.json"):
        m, p = load_products(os.path.join(pf, fn))
        res.append((fn, m, p))
    m, p = load_products(os.path.join(mrd, "s0.json"))
    res.append(("s0.json (79, report input)", m, p))
    m, p = load_terms(os.path.join(mrd, "k4-actual.json"), "rowmajor")
    res.append(("k4-actual.json (109, report construction)", m, p))
    return res


if __name__ == "__main__":
    for name, m, p in inputs():
        analyse(name, m, p)
