#!/usr/bin/env python3
"""Independent local counter-check for C12 Nr. 7 (rank 3) and Nr. 8 over F2.

Written from the text of the reports (Helium, Opus, Dot); no code of their programs.
An Omega place is described by
    frame (alpha, beta)      A = s alpha + t beta           (42 ordered frames)
    g = j0(Q)                binary linear form in (s, t)
    tau = T5(Q)              binary linear form with values in F2^3
with the T5 identity   s (A x tau) = t (Y1(A) g, Y0(A) g, 0)   (coefficientwise),
and   E(A) g in {0, s t}   (E = Y0; colour 1: (E(A), g) = (s, t), colour 2: (t, s)).
H4 in F2[z] is defined by   tau(1,z) + z e2 g(1,z) = A(1,z) H4.
Forms in (s,t) are pairs (cs, ct); evaluated at (1, z) they are polynomials, stored as ints.
The Frobenius value F is computed directly as  sum_j R'_j(A^[2]) h_j  (no shortcut), and
kappa = F / (E(A) g)(1,z) = F / z on the support is kept as a reduced fraction.
"""
import itertools, sys
from collections import defaultdict

def dot(a, b): return bin(a & b).count("1") & 1
def cross(a, b):
    a0, a1, a2 = a & 1, a >> 1 & 1, a >> 2 & 1
    b0, b1, b2 = b & 1, b >> 1 & 1, b >> 2 & 1
    return ((a1 & b2) ^ (a2 & b1)) | (((a2 & b0) ^ (a0 & b2)) << 1) | (((a0 & b1) ^ (a1 & b0)) << 2)
def pmul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1; b >>= 1
    return r
def pdivmod(a, b):
    q = 0
    db = b.bit_length()
    while a.bit_length() >= db:
        sh = a.bit_length() - db
        q ^= 1 << sh; a ^= b << sh
    return q, a
def pgcd(a, b):
    while b: a, b = b, pdivmod(a, b)[1]
    return a
def frac(n, d):
    g = pgcd(n, d); return (pdivmod(n, g)[0], pdivmod(d, g)[0])
def pstr(p):
    if p == 0: return "0"
    t = []
    for i in range(p.bit_length()):
        if p >> i & 1: t.append("1" if i == 0 else ("z" if i == 1 else f"z^{i}"))
    return "+".join(t)
def fstr(fr):
    n, d = fr
    return pstr(n) if d == 1 else f"({pstr(n)})/({pstr(d)})"
def rank_F2z(rows):
    rows = [list(r) for r in rows]; rk = 0
    for col in range(len(rows[0]) if rows else 0):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col]), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]; p = rows[rk]
        for i in range(rk + 1, len(rows)):
            if rows[i][col]:
                q = rows[i][col]
                g = pgcd(p[col], q); pc = pdivmod(p[col], g)[0]; qc = pdivmod(q, g)[0]
                rows[i] = [pmul(x, pc) ^ pmul(y, qc) for x, y in zip(rows[i], p)]
        rk += 1
    return rk

Y0, Y1, Y2 = 1, 2, 4                 # covectors as bit masks; points likewise
EP = Y1 | Y2                         # E' = Y1 + Y2
E2 = 4                               # e2 = Q1 = (0,0,1)
FORM = {0: "0", 1: "s", 2: "t", 3: "s+t"}        # form (cs, ct) stored as cs | ct<<1 = value at (1,z)
CN = {1: "Y0", 2: "Y1", 3: "Y0+Y1", 4: "Y2", 5: "Y0+Y2", 6: "Y1+Y2", 7: "Y0+Y1+Y2", 0: "0"}
def ev(c, f):                        # covector c on frame f -> form as int (bit0 = s-coeff, bit1 = t-coeff)
    return dot(c, f[0]) | (dot(c, f[1]) << 1)

FRAMES = [(a, b) for a in range(1, 8) for b in range(1, 8) if a != b]

# ---- all local places (frame, g, tau) with the T5 identity -------------------------------
PLACES = []
for f in FRAMES:
    al, be = f
    y0, y1 = ev(Y0, f), ev(Y1, f)
    for g in range(4):
        gs, gt = g & 1, g >> 1
        e_g = pmul(y0, g)                       # E(A) g as polynomial at (1,z): 0, or z iff product = st
        # product as quadratic form: coefficients (s^2, st, t^2)
        q = ((y0 & 1) & gs, ((y0 & 1) & gt) ^ ((y0 >> 1) & gs), (y0 >> 1) & gt)
        if q not in ((0, 0, 0), (0, 1, 0)): continue
        supp = q == (0, 1, 0)
        colour = None
        if supp: colour = 1 if (y0, g) == (1, 2) else 2
        def quad(c):                            # (c(A) g) coefficients (s^2, st, t^2)
            return ((c & 1) & gs, ((c & 1) & gt) ^ ((c >> 1) & gs), (c >> 1) & gt)
        v1, v0 = quad(y1), quad(y0)             # V0 = (Y1(A) g, Y0(A) g, 0)
        def vec(k):                             # k-th coefficient of V0 as vector in F2^3
            return v1[k] | (v0[k] << 1)
        for ts in range(8):
            if cross(al, ts) != 0: continue                       # s^3
            for tt in range(8):
                if cross(al, tt) ^ cross(be, ts) != vec(0): continue   # s^2 t
                if cross(be, tt) != vec(1): continue                   # s t^2
                if vec(2) != 0: continue                               # t^3
                # H4: vector polynomial V = ts + z tt + z (gs + gt z) e2 must equal (al + z be) H4
                V = [(ts >> i & 1) | ((tt >> i & 1) << 1) ^ (pmul(2, g) if (E2 >> i & 1) else 0) for i in range(3)]
                c = next(c for c in range(1, 8) if dot(c, al) == 1 and dot(c, be) == 0)
                H4 = 0
                for i in range(3):
                    if c >> i & 1: H4 ^= V[i]
                Avec = [(al >> i & 1) | ((be >> i & 1) << 1) for i in range(3)]
                assert all(pmul(Avec[i], H4) == V[i] for i in range(3))
                PLACES.append(dict(f=f, g=g, ts=ts, tt=tt, H4=H4, supp=supp, colour=colour,
                                   N=cross(al, be), typ0=(y0 == 0 and g != 0)))
print(f"local places with T5 identity: {len(PLACES)}; frames {len({p['f'] for p in PLACES})}")
def tauform(c, p):                   # covector c applied to tau -> form
    return dot(c, p["ts"]) | (dot(c, p["tt"]) << 1)
def sq(x): return pmul(x, x)

def analyse(cands):
    """cands: list of (place, F, info). Returns per-colour kappa -> list, plus off-support admissible."""
    k = {1: defaultdict(list), 2: defaultdict(list)}; off = []
    for p, F, info in cands:
        if p["supp"]:
            if F == 0: continue
            k[p["colour"]][frac(F, 2)].append((p, info))
        elif F == 0:
            off.append((p, info))
    return k, off

# =============================== Nr. 8 and Unterfall I ===================================
print("\n== Nr. 8 / Nr. 7 Unterfall I: R' = (s, r4), r4 in <Y0,Y1>, g free, S = sigma(A) arbitrary ==")
for r4 in (Y0, Y1, Y0 | Y1):
    cands = []
    for p in PLACES:
        L = ev(r4, p["f"])
        for sig in range(8):
            S = ev(sig, p["f"])
            if tauform(r4, p) != S: continue
            assert pmul(L, p["H4"]) == S                       # R'(a).h = 0
            F = sq(S) ^ pmul(sq(L), p["H4"])
            cands.append((p, F, (L, sig)))
    k, off = analyse(cands)
    common = sorted(set(k[1]) & set(k[2]))
    print(f"  r4 = {CN[r4]}: kappa colour 1 {sorted(map(fstr, k[1]))}, colour 2 {sorted(map(fstr, k[2]))}, common {list(map(fstr, common))}")

# =============================== Unterfall II ============================================
def run_II(r4, p3, s3):
    cands = []
    for p in PLACES:
        f = p["f"]; L = ev(r4, f)
        for h in range(8):
            g = 0; S = 0
            for j in range(3):
                if h >> j & 1: g ^= ev(p3[j], f); S ^= ev(s3[j], f)
            if g != p["g"] or tauform(r4, p) != S: continue
            assert pmul(L, p["H4"]) == S ^ pmul(2, g)          # L H4 = S + z g
            F = sq(S) ^ pmul(2, sq(g)) ^ pmul(sq(L), p["H4"])   # sum_j (s_j(A)^2 + z p_j(A)^2) h_j + L^2 H4
            cands.append((p, F, dict(h=h, L=L, S=S)))
    return analyse(cands)

def proj_span(mats):
    """F2-span of 2x2 matrices x (x) y given as pairs of forms; returns True if it contains an invertible one."""
    vs = set()
    for x, y in mats:
        if x and y:
            m = 0
            for i in range(2):
                for j in range(2):
                    if (x >> i & 1) and (y >> j & 1): m |= 1 << (2 * i + j)
            vs.add(m)
    span = {0}
    for v in vs: span |= {w ^ v for w in span}
    return any(((m & 1) & (m >> 3 & 1)) ^ ((m >> 1 & 1) & (m >> 2 & 1)) for m in span)

print("\n== Unterfall IIa: p = (E',0,0) (derived by hand), r4 != E', all 512 triples s ==")
for r4 in (Y2, Y0 | Y2, Y0 | Y1 | Y2):
    stat = defaultdict(int); kset = set(); c1frames = set(); typ0 = 0; fall_by = defaultdict(int)
    rel3 = True
    for s3 in itertools.product(range(8), repeat=3):
        k, off = run_II(r4, (EP, 0, 0), s3)
        common = set(k[1]) & set(k[2])
        if not common: stat["no common kappa"] += 1; continue
        for kap in common:
            kset.add(kap)
            c1 = k[1][kap]; c2 = k[2][kap]
            t0 = [x for x in off if x[0]["typ0"]]
            typ0 += len(t0)
            for p, info in c1: c1frames.add((p["f"], FORM[info["L"]]))
            # projection (Lf, j0): Omega contributions Lf(A) (x) g on support and typ-0, atom x (x) s
            dead = []
            for Lf in (Y0, Y1, Y0 | Y1):
                mats = [(ev(Lf, p["f"]), p["g"]) for p, _ in c1 + c2 + t0]
                if dot(Lf, 2): mats += [(1, 1), (2, 1)]        # atom at P0 = (0,1,0): x (x) s, x in {s, t}
                if not proj_span(mats): dead.append(CN[Lf])
            if dead: stat["falls at projection (L, j0)"] += 1; fall_by[tuple(dead)] += 1
            else: stat["passes projection (L, j0)"] += 1
            # Dot's relation: with c* = constant coefficient of kappa, det(L, S + c* g) = 0 on all admissible places
            if r4 == (Y0 | Y1 | Y2):
                cst = kap[0] & 1 if kap[1] == 1 else None
                for p, info in c1 + c2 + off:
                    Sx = info["S"] ^ (p["g"] if cst else 0)
                    d = ((info["L"] & 1) & (Sx >> 1)) ^ ((info["L"] >> 1) & (Sx & 1))
                    if cst is None or d: rel3 = False
    print(f"  r4 = {CN[r4]}: {dict(stat)}; common kappa values {sorted(map(fstr, kset))}; "
          f"colour-1 frames (alpha,beta; r4(A)) {sorted(c1frames)}; typ-0 places summed over all s {typ0}; L that kill: {dict(fall_by)}"
          + (f"; relation det(L, S + c* g) = 0 on all admissible places for every s: {rel3}" if r4 == 7 else ""))

print("\n== IIa-3 normal form s = (0, Y1, Y2): counts and rank of the projected normal matrix ==")
k, off = run_II(7, (EP, 0, 0), (0, Y1, Y2))
common = sorted(set(k[1]) & set(k[2]))
for kap in common:
    c1, c2 = k[1][kap], k[2][kap]
    t0 = [x for x in off if x[0]["typ0"]]; rest = [x for x in off if not x[0]["typ0"]]
    rows = set()
    for p, info in c1 + c2 + off:
        hv = [info["h"] & 1, info["h"] >> 1 & 1, info["h"] >> 2 & 1, p["H4"]]
        rows.add(tuple(hv[j] if (p["N"] >> i & 1) else 0 for i in range(3) for j in range(4)))
    cst = kap[0] & 1
    viol = 0
    for p, info in c1 + c2 + off:
        N = p["N"]; h = info["h"]
        val = (cst & dot(Y1 | Y2, N) & (h & 1)) ^ (dot(Y0 | Y2, N) & (h >> 1 & 1)) ^ (dot(Y0 | Y1, N) & (h >> 2 & 1))
        viol += val
    print(f"  kappa = {fstr(kap)}: places colour1 {len(c1)}, colour2 {len(c2)}, typ0 {len(t0)}, g=0 {len(rest)}; "
          f"rank of N (x) (h1,h2,h3,H4) over F2(z): {rank_F2z(sorted(rows))} (12 columns); violations of (3): {viol}")

print("\n== Unterfall IIb (r4 = E') ==")
print("  rank 0: p = (E',0,0), all 512 s")
st = defaultdict(int)
for s3 in itertools.product(range(8), repeat=3):
    k, off = run_II(EP, (EP, 0, 0), s3)
    st[(bool(k[1]), bool(k[2]), bool(set(k[1]) & set(k[2])))] += 1
print("    (colour 1 possible, colour 2 possible, common kappa) -> number of s:", dict(st))
for name, p3, s3 in (("rank 2, c = 0 (Opus representative)", (Y2, Y1, Y0), (0, 0, 0)),
                     ("rank 2, c = 1 (Opus representative)", (Y2, Y1, Y0), (Y2, Y2, Y0)),
                     ("rank 2, c = 1 (Helium normal form)", (Y0 | Y2, Y2, EP), (Y0 | Y2, Y2, 0))):
    k, off = run_II(EP, p3, s3)
    print(f"  {name}:")
    for col in (1, 2):
        for kap in sorted(k[col]):
            print(f"    colour {col}, kappa = {fstr(kap)}: E'(A) in {sorted({FORM[i['L']] for _, i in k[col][kap]})}")
    for kap in sorted(set(k[1]) & set(k[2])):
        vals = sorted({FORM[i['L']] for _, i in k[1][kap] + k[2][kap]})
        print(f"    common kappa = {fstr(kap)}: E'(A) on the support takes {vals}")
    if not set(k[1]) & set(k[2]): print("    no common kappa")

# =============================== Unterfall III ===========================================
print("\n== Unterfall III: R' = ((c+z) s', (c+z) beta + E'), S' = sigma(A) arbitrary covector ==")
for cl in (0, 1):
    for beta in (Y0, Y1, Y0 | Y1):
        cands = []
        for p in PLACES:
            f = p["f"]; L = ev(EP, f); B = ev(beta, f); g = p["g"]
            if tauform(EP, p) != (g if cl else 0): continue
            for sig in range(8):
                S = ev(sig, f)
                if tauform(beta, p) != S ^ g: continue
                u = 2 | cl                                         # c + z
                assert pmul(L, p["H4"]) == pmul(u, g) and pmul(B, p["H4"]) == S ^ g
                F = pmul(u, sq(S)) ^ pmul(pmul(u, sq(B)) ^ sq(L), p["H4"])
                k0 = dot(Y0, p["ts"]) | (dot(Y0, p["tt"]) << 1)    # k0(Q) = T_{5,0}(Q)
                cands.append((p, F, dict(L=L, k0=k0)))
        k, off = analyse(cands)
        print(f"  c = {cl}, beta = {CN[beta]}:")
        for col in (1, 2):
            for kap in sorted(k[col]):
                print(f"    colour {col}, kappa = {fstr(kap)}: (E'(A), k0(Q)) in "
                      f"{sorted({(FORM[i['L']], FORM[i['k0']]) for _, i in k[col][kap]})}")
        com = sorted(set(k[1]) & set(k[2]))
        print("    common kappa:", [fstr(x) for x in com] or "none")
