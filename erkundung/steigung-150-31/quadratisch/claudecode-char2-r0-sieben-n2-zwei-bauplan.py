# Außerhalb der Stufen, ungeprüft, kein Status.
#
# Counting overview for the plan "N2 = 2, characteristic 2, <3,2,9>, case A, r0 = 7"
# (file claudecode-char2-r0-sieben-n2-zwei-bauplan.md).  Standard library only.
#
# Run (in this directory):   python3 -I -B claudecode-char2-r0-sieben-n2-zwei-bauplan.py
#
# What it does.  For every position ("Lage") of the configuration
#   E* in {diag3, jordan2+1 (P2-eigenpoint = Jordan point J or simple point s), jordan3},
#   p* general / on an invariant line through the P2-eigenpoint q / on the opposite side,
# it lists the candidate polynomials vanishing on S that the N2 = 3 chain uses
# (2x2 minors of degree 6 and comparison polynomials of degree 7, built from
# u_F = F(A) v2 and w_F = F(A) v1 for linear forms F), with LOWER bounds for their
# (weighted) orders at the special points q, the other eigenpoints and p*.
# It then evaluates the Bezout bound
#     deg1*deg2 - sum_x I_x                         (GCD degree d = 0)
# and, for the best pair, a crude profile for d = 1..4 (allgemeine G, no line component
# through two special points, on(G) via a third candidate assumed coprime to G).
#
# Order rules used (plan section 1.3; derived from C_w = (E P).Q*, A3 0.2, A8 4 and C33 2.2):
#   cubic C_{u_F}, C_{w_F} in I3*: order >= 1 at every eigenpoint (weighted >= 2 at J of
#   jordan2+1 with weights (1,2), >= 3 at J of jordan3 with weights (1,3) in X, T = Y + X^2/Z);
#   one more at the P2-eigenpoint q if F(q) = 0 (the fibre vector vanishes there);
#   C_{u_F}(p*) = 0 always (v2|p* = 0); C_{w_F}(p*) = 0 iff F(p*) = 0.
#   Local intersection at an ordinary point >= a*b, at J >= ceil(a*b/2) resp. ceil(a*b/3).
#   Collinear: if an invariant line L passes through q and p*, then L | C_{u_F} for F(q) = 0
#   and L | C_{w_F} for F(q) = F(p*) = 0 (4 zeros of a cubic on L); the factor is divided out
#   and the points of S on L are counted separately (bL).
#
# The finite numbers are necessary-condition arithmetic only, never an argument by themselves.

import itertools
import math
import time

T0 = time.time()

ORD, J2, J3 = "o", "J2", "J3"


def inter(kind, a, b):
    if a <= 0 or b <= 0:
        return 0
    if kind == ORD:
        return a * b
    if kind == J2:
        return math.ceil(a * b / 2)
    return math.ceil(a * b / 3)


def make_lage(name, pts, q, forms, Lcol, nP1, bL_max):
    """pts: {point: kind}; q: the P2 eigenpoint; forms: {name: {point: order}};
    Lcol: name of the invariant line through q and p* (or None); nP1: number of eigenpoints
    other than q lying in P1; bL_max: Hilfssatz-2(1) bound for S on Lcol."""
    S = 13 - nP1
    return dict(name=name, pts=pts, q=q, forms=forms, L=Lcol, S=S, allowed=S - 1, bL=bL_max)


def cubic_orders(lg, F, fam):
    """lower bounds of orders of C_{u_F} (fam 'u') or C_{w_F} (fam 'w') at special points,
    and the exponent of Lcol dividing it."""
    pts, q, fo = lg["pts"], lg["q"], lg["forms"][F]
    o = {}
    for x, kind in pts.items():
        if x == "p":
            o[x] = 1 if (fam == "u" or fo.get("p", 0) > 0) else 0
            continue
        base = {ORD: 1, J2: 2, J3: 3}[kind]
        if x == q and fo.get(q, 0) > 0:
            base += 1
        o[x] = base
    div = 0
    if lg["L"] is not None and fo.get(q, 0) > 0 and (fam == "u" or fo.get("p", 0) > 0):
        div = 1
        Lo = lg["forms"][lg["L"]]
        o = {x: max(0, o[x] - Lo.get(x, 0)) for x in o}
    return o, div


def add(o1, o2):
    return {x: o1[x] + o2[x] for x in o1}


def mn(o1, o2):
    return {x: min(o1[x], o2[x]) for x in o1}


def pair_key(lg, F, G):
    """M(F,G), Phi_u(F,G), Phi_w(F,G) depend (up to a scalar, by the semilinearity (33.1))
    only on span{F, G}, i.e. on the intersection point of the lines F = 0, G = 0.  Two forms
    with a common special point meet exactly there; otherwise the point is not special."""
    fF, fG = lg["forms"][F], lg["forms"][G]
    common = [x for x in lg["pts"] if fF.get(x, 0) > 0 and fG.get(x, 0) > 0]
    assert len(common) <= 1, (F, G, common)
    return common[0] if common else ("gen", F, G)


def raw_candidates(lg):
    fs = list(lg["forms"])
    Lo = lg["forms"][lg["L"]] if lg["L"] else {}
    out = []
    for F, G in itertools.combinations(fs, 2):
        key = pair_key(lg, F, G)
        uF, duF = cubic_orders(lg, F, "u")
        uG, duG = cubic_orders(lg, G, "u")
        wF, dwF = cubic_orders(lg, F, "w")
        wG, dwG = cubic_orders(lg, G, "w")
        # undivided lower bounds (re-adding the L-factors of the cubics), and L-exponent
        und = lambda o, dv: {x: o[x] + dv * Lo.get(x, 0) for x in o}
        t1 = add(und(uF, duF), und(wG, dwG))
        t2 = add(und(uG, duG), und(wF, dwF))
        out.append(("M", key, mn(t1, t2), min(duF + dwG, duG + dwF), 6))
        for fam, (oF, dF), (oG, dG) in (("u", (uF, duF), (uG, duG)), ("w", (wF, dwF), (wG, dwG))):
            fF, fG = lg["forms"][F], lg["forms"][G]
            lF = 1 if F == lg["L"] else 0
            lG = 1 if G == lg["L"] else 0
            t1 = {x: fG.get(x, 0) + 2 * und(oF, dF)[x] for x in oF}
            t2 = {x: fF.get(x, 0) + 2 * und(oG, dG)[x] for x in oG}
            out.append(("Phi_" + fam, key, mn(t1, t2), min(lG + 2 * dF, lF + 2 * dG), 7))
    return out


def candidates(lg):
    """merge representations of the same polynomial; divide out the collinear line."""
    Lo = lg["forms"][lg["L"]] if lg["L"] else {}
    merged = {}
    for fam, key, und, c, deg in raw_candidates(lg):
        k = (fam, key)
        if k in merged:
            o0, c0, _ = merged[k]
            merged[k] = ({x: max(o0[x], und[x]) for x in und}, max(c0, c), deg)
        else:
            merged[k] = (und, c, deg)
    out = []
    for (fam, key), (und, c, deg) in merged.items():
        red = {x: max(0, und[x] - c * Lo.get(x, 0)) for x in und}
        kname = key if isinstance(key, str) else "gen[%s,%s]" % (key[1], key[2])
        out.append(("%s_%s" % (fam, kname), deg - c, red, c > 0))
    return out


def bez(lg, A, B):
    _, dA, oA, rA = A
    _, dB, oB, rB = B
    val = dA * dB - sum(inter(lg["pts"][x], oA[x], oB[x]) for x in lg["pts"])
    return val, (rA or rB)


def mult_cap(kind, d):
    return {ORD: d, J2: 2 * d, J3: (3 * d) // 2}[kind]


def profile(lg, A, B, cands):
    """crude bound per GCD degree d = 0..4 for the pair (A, B)."""
    pts = lg["pts"]
    names = list(pts)
    res = []
    others = [C for C in cands if C[0] not in (A[0], B[0])]
    for d in range(0, 5):
        if d > min(A[1], B[1]):
            res.append(None)
            continue
        best = None
        ranges = [range(0, min(mult_cap(pts[x], d), max(A[2][x], B[2][x])) + 1) for x in names]
        for m in itertools.product(*ranges):
            mm = dict(zip(names, m))
            # ordinary multiplicity at weighted points: >= ceil(weight / maxweight)
            om = {x: (mm[x] if pts[x] == ORD else math.ceil(mm[x] / (2 if pts[x] == J2 else 3))) for x in names}
            if d >= 1 and any(om[x] + om[y] > d for x, y in itertools.combinations(names, 2)):
                continue  # would force a line component through two special points
            off = (A[1] - d) * (B[1] - d) - sum(
                inter(pts[x], max(0, A[2][x] - mm[x]), max(0, B[2][x] - mm[x])) for x in names)
            if off < 0:
                continue
            if d == 0:
                on = 0
            else:
                on = min(C[1] * d - sum(inter(pts[x], C[2][x], mm[x]) for x in names) for C in others)
                on = max(on, 0)
            tot = off + on
            best = tot if best is None else max(best, tot)
        res.append(best)
    return res


def lagen():
    L = []
    o = ORD
    # ---- diag3, q = q1 = [1:0:0], e2 = [0:1:0], e3 = [0:0:1]; sides Y'(q,e2), X'(q,e3), Z'(e2,e3)
    for nP1 in (0, 1, 2):
        pts = {"q": o, "e2": o, "e3": o, "p": o}
        base = {"Y'": {"q": 1, "e2": 1}, "X'": {"q": 1, "e3": 1}, "Z'": {"e2": 1, "e3": 1}, "N": {}}
        f = dict(base, L0={"q": 1, "p": 1}, Lpe2={"p": 1, "e2": 1}, Lpe3={"p": 1, "e3": 1})
        L.append(make_lage("diag, p* allgemein, %d weitere Eigenpunkte in P1" % nP1, pts, "q", f, None, nP1, 4))
        f = {"Y'": {"q": 1, "e2": 1, "p": 1}, "X'": {"q": 1, "e3": 1}, "Z'": {"e2": 1, "e3": 1}, "N": {},
             "Lpe3": {"p": 1, "e3": 1}}
        bl = 4 - (1 if nP1 == 2 else 0)  # Hilfssatz 2(1): 8 - 2*2; minus e2 if e2 is surely in P1
        L.append(make_lage("diag, p* auf Seite q-e2 (kollinear), %d weitere in P1" % nP1, pts, "q", f, "Y'", nP1, bl))
        f = {"Y'": {"q": 1, "e2": 1}, "X'": {"q": 1, "e3": 1}, "Z'": {"e2": 1, "e3": 1, "p": 1}, "N": {},
             "L0": {"q": 1, "p": 1}}
        L.append(make_lage("diag, p* auf Gegenseite e2-e3, %d weitere in P1" % nP1, pts, "q", f, None, nP1, 4))
    # ---- jordan2+1: J = [1:0:0] (weights X:1, Y:2), s = [0:0:1]; invariant lines X (J,s), Y (tangent at J)
    for qn in ("J", "s"):
        for nP1 in (0, 1):
            pts = {"J": J2, "s": o, "p": o}
            # forms: X through J (w1) and s; Y through J (w2); Z through s
            gen = {"X": {"J": 1, "s": 1}, "Y": {"J": 2}, "Z": {"s": 1}, "N": {}}
            f = dict(gen, LpJ={"J": 1, "p": 1}, Lps={"s": 1, "p": 1})
            L.append(make_lage("jordan2+1, q = %s, p* allgemein, %d weitere in P1" % (qn, nP1), pts, qn, f, None, nP1, 4))
            f = {"X": {"J": 1, "s": 1, "p": 1}, "Y": {"J": 2}, "Z": {"s": 1}, "N": {}}
            L.append(make_lage("jordan2+1, q = %s, p* auf X (J-s), %d weitere in P1" % (qn, nP1), pts, qn, f,
                               "X", nP1, 4 - (1 if nP1 else 0)))
            f = {"X": {"J": 1, "s": 1}, "Y": {"J": 2, "p": 1}, "Z": {"s": 1}, "N": {}, "Lps": {"s": 1, "p": 1}}
            Lc = "Y" if qn == "J" else None
            if qn == "s":
                f["LpJ"] = {"J": 2, "p": 1}  # = Y
                del f["LpJ"]
            L.append(make_lage("jordan2+1, q = %s, p* auf Y (Tangente in J), %d weitere in P1" % (qn, nP1), pts, qn, f,
                               Lc, nP1, 4))
    # ---- jordan3: single eigenpoint J (weights X:1, T:3), q = J; invariant line Y (tangent)
    pts = {"J": J3, "p": o}
    f = {"X": {"J": 1}, "Y": {"J": 2}, "N": {}, "LpJ": {"J": 1, "p": 1}}
    L.append(make_lage("jordan3, q = J, p* allgemein", pts, "J", f, None, 0, 4))
    f = {"X": {"J": 1}, "Y": {"J": 2, "p": 1}, "N": {}}
    L.append(make_lage("jordan3, q = J, p* auf Y (Tangente)", pts, "J", f, "Y", 0, 4))
    return L


# ---------------------------------------------------------------------------------------
# Control of the order rules on explicit cubics C = (E P).Q* over GF(2^8) (random E).
# ---------------------------------------------------------------------------------------
import random

def gmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 0x100:
            a ^= 0x11B
    return r

def ginv(a):
    r, e = 1, 254
    while e:
        if e & 1:
            r = gmul(r, a)
        a = gmul(a, a)
        e >>= 1
    return r

def padd(A, B):
    C = dict(A)
    for k, v in B.items():
        C[k] = C.get(k, 0) ^ v
        if C[k] == 0:
            del C[k]
    return C

def pmul(A, B):
    C = {}
    for (a, b, c), u in A.items():
        for (d, e, f), v in B.items():
            k = (a + d, b + e, c + f)
            C[k] = C.get(k, 0) ^ gmul(u, v)
            if C[k] == 0:
                del C[k]
    return C

Zp, Xp, Yp = {(1, 0, 0): 1}, {(0, 1, 0): 1}, {(0, 0, 1): 1}

def cubic(Q, E):
    P = (Zp, Xp, Yp)
    C = {}
    for i in range(3):
        row = {}
        for j in range(3):
            if E[i][j]:
                row = padd(row, {k: gmul(E[i][j], v) for k, v in P[j].items()})
        C = padd(C, pmul(row, Q[i]))
    return C

def peval(C, pt):
    s = 0
    for (a, b, c), v in C.items():
        t = v
        for base, e in zip(pt, (a, b, c)):
            for _ in range(e):
                t = gmul(t, base)
        s ^= t
    return s

def worder(C, wx, wy):  # at [1:0:0], weights of X, Y
    return min(wx * b + wy * c for (a, b, c) in C) if C else 99

def subst_T(C):  # Z = 1, Y = T + X^2: returns dict (x, t) -> coef
    out = {}
    for (a, b, c), v in C.items():
        # (T + X^2)^c = sum_k binom(c,k) T^k X^(2(c-k)) mod 2
        for k in range(c + 1):
            if math.comb(c, k) % 2:
                key = (b + 2 * (c - k), k)
                out[key] = out.get(key, 0) ^ v
                if out[key] == 0:
                    del out[key]
    return out

def order_rule_check(trials=300):
    rnd = random.Random(20261204)
    mu = 0x57
    Qd = ({(0, 1, 1): mu ^ 1}, {(1, 0, 1): mu}, {(1, 1, 0): 1})
    Qj2 = ({(0, 1, 1): 1}, {(0, 1, 1): 1, (1, 0, 1): 1}, {(0, 2, 0): 1})
    Qj3 = ({(0, 0, 2): 1}, {(0, 1, 1): 1}, {(1, 0, 1): 1, (0, 2, 0): 1})
    bad = 0
    for _ in range(trials):
        for name, Qs, rule in (("diag", Qd, "o"), ("j2", Qj2, "J2"), ("j3", Qj3, "J3")):
            for van in (False, True):
                E = [[rnd.randrange(256) for _ in range(3)] for _ in range(3)]
                if van:
                    E[1][0] = E[2][0] = 0
                C = cubic(Qs, E)
                if rule == "o":
                    o = worder(C, 1, 1)
                    need = 2 if van else 1
                elif rule == "J2":
                    o = worder(C, 1, 2)
                    need = 3 if van else 2
                else:
                    T = subst_T(C)
                    o = min(x + 3 * t for (x, t) in T) if T else 99
                    need = 4 if van else 3
                if o < need:
                    bad += 1
        # collinear divisibility (diag): vanishing at q1, C(p*) = 0 for p* = [1:1:0] on Y' = 0
        E = [[rnd.randrange(256) for _ in range(3)] for _ in range(3)]
        E[1][0] = E[2][0] = 0
        pt = (1, 1, 0)
        c0 = peval(cubic(Qd, E), pt)
        E2 = [r[:] for r in E]
        E2[2][1] ^= 1
        c1 = peval(cubic(Qd, E2), pt) ^ c0  # linear in E[2][1]
        if c1:
            E[2][1] ^= gmul(c0, ginv(c1))
            C = cubic(Qd, E)
            if peval(C, pt) != 0 or any(c == 0 for (a, b, c) in C):
                bad += 1
    print("order rules on %d random cubics per type (diag, jordan2+1, jordan3; with and without "
          "vanishing at q) and collinear divisibility by Y': violations %d" % (trials, bad))
    if bad:
        raise SystemExit("FAIL: order rule violated")


def main():
    rows = []
    for lg in lagen():
        cands = candidates(lg)
        pairs = []
        for A, B in itertools.combinations(cands, 2):
            v, red = bez(lg, A, B)
            extra = lg["bL"] if red else 0
            pairs.append((v + extra, v, red, A, B))
        pairs.sort(key=lambda t: (t[0], t[3][0], t[4][0]))
        best = pairs[0]
        prof = profile(lg, best[3], best[4], cands)
        prof_b = [None if p is None else p + (lg["bL"] if best[2] else 0) for p in prof]
        rows.append((lg, best, prof_b))
        print("%-62s |S|=%2d allowed %2d" % (lg["name"], lg["S"], lg["allowed"]))
        print("    best pair: %s (deg %d, %s) x %s (deg %d, %s)" % (
            best[3][0], best[3][1], best[3][2], best[4][0], best[4][1], best[4][2]))
        tag = (" + bL=%d on the divided line" % lg["bL"]) if best[2] else ""
        print("    d=0 bound: %d%s -> %d ; d=0..4 crude profile: %s" % (best[1], tag, best[0], prof_b))
        top = sorted({(t[0]) for t in pairs})[:3]
        print("    three smallest d=0 values over all pairs: %s" % top)
    print()
    print("summary (Lage, |S|, allowed, d=0 bound incl. bL, max of crude profile, margin d=0):")
    worst = None
    for lg, best, prof in rows:
        mx = max(p for p in prof if p is not None)
        margin = lg["allowed"] - best[0]
        worst = margin if worst is None else min(worst, margin)
        print("  %-62s %2d %2d %3d %3d %+d" % (lg["name"], lg["S"], lg["allowed"], best[0], mx, margin))
    print("smallest margin at d=0 over all Lagen: %+d" % worst)
    order_rule_check()
    print("runtime %.1f s" % (time.time() - T0))


if __name__ == "__main__":
    main()
