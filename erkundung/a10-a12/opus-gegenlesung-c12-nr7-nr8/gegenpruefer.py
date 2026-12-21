#!/usr/bin/env python3
"""Independent cross-check for the Helium reports on C12 Nr. 7 / Nr. 8 over F2.

Written from scratch (standard library only); it shares no code with the
Helium programs.  Field: K contains F2(z), z = zeta transcendental; a binary
linear form (cs, ct) in the inner variables (s, t) is evaluated at (1, z).

For every ordered binary frame A(s,t) = s*alpha + t*beta (alpha != beta) and
every value g of the binary right form j0 (resp. g0) on the frame, T5(Q(s,t))
ranges over all binary linear vectors with  s * (A x T5(Q)) = t * V0,
V0 = (Y1(A) g, Y0(A) g, 0)  (input from the reports, s | V0 included).

The value of the fourth H-coordinate h' (with T_{h'} = T5 + z*T4, T4 = e2 (x) g)
is read off from T_{h'}(q) = a * h'.  The Frobenius generator is evaluated
directly as U_F = R(a^[2]) . h  with binary h_1..h_3 on Omega, i.e. without the
determinant shortcut of the reports.  A support frame needs U_F = kappa*E(a)*g
with E(A) g(Q) = s t, the same kappa on every support frame.

Part A  Nr. 8:  R = (s_j + mu_j r4, r4), r4 = alpha.X binary, alpha2 = 0;
        U_F = S^2 + r4(a)^2 h~,  S = alpha . T5(Q),  h~ = h4 + sum mu_j h_j.
Part B  Nr. 7 Unterfall II: alpha = (a0, a1, 1);
        U_F = S^2 + z g^2 + r4(a)^2 h~.
Part C  Nr. 7 Unterfall III (E' = Y1 + Y2): relations E'.T5 = c_lam j0,
        beta.T5 = s'.T + j0;  R' = ((c_lam+z) s', (c_lam+z) beta + E');
        U_F = u (beta h' + g)^2 + (u beta^2 + E'^2) h',  u = c_lam + z.
"""

def v3(x): return (x & 1, (x >> 1) & 1, (x >> 2) & 1)
def ev(f, v): return sum(a & b for a, b in zip(f, v)) & 1
def lin(f, a, b): return (ev(f, a), ev(f, b))

# ---- F2[z] and F2(z) -------------------------------------------------------
def pm(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1; b >>= 1
    return r
def pdm(a, b):
    q, db = 0, b.bit_length()
    while a and a.bit_length() >= db:
        s = a.bit_length() - db; q ^= 1 << s; a ^= b << s
    return q, a
def pg(a, b):
    while b: a, b = b, pdm(a, b)[1]
    return a
class F:
    def __init__(s, n, d=1):
        assert d
        g = pg(n, d); s.n = pdm(n, g)[0]; s.d = pdm(d, g)[0]
    def __add__(s, o): return F(pm(s.n, o.d) ^ pm(o.n, s.d), pm(s.d, o.d))
    def __mul__(s, o): return F(pm(s.n, o.n), pm(s.d, o.d))
    def inv(s): return F(s.d, s.n)
    def __eq__(s, o): return pm(s.n, o.d) == pm(o.n, s.d)
    def __hash__(s): return hash((s.n, s.d))
    def is0(s): return s.n == 0
    def __repr__(s):
        def p(x):
            if x == 0: return "0"
            return "+".join(("1" if i == 0 else "z" if i == 1 else f"z^{i}")
                            for i in range(x.bit_length()) if (x >> i) & 1)
        return p(s.n) if s.d == 1 else f"({p(s.n)})/({p(s.d)})"
Z, ONE, ZERO = F(2), F(1), F(0)
def at(p): return F(p[0] | (p[1] << 1))
FORM = {(0, 0): "0", (1, 0): "s", (0, 1): "t", (1, 1): "s+t"}

# ---- frames and T5 ---------------------------------------------------------
FRAMES = [(v3(a), v3(b)) for a in range(1, 8) for b in range(1, 8) if a != b]
assert len(FRAMES) == 42
E1, E2, E3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)   # coordinate forms X0/Y0, X1/Y1, X2/Y2

def pmul(p, q): return (p[0] & q[0], (p[0] & q[1]) ^ (p[1] & q[0]), p[1] & q[1])
def padd(p, q): return tuple(x ^ y for x, y in zip(p, q))

def t5_values(a, b, g):
    A = [lin(e, a, b) for e in (E1, E2, E3)]
    V0 = [pmul(A[1], g), pmul(A[0], g), (0, 0, 0)]
    if any(c[2] for c in V0):          # s must divide V0
        return []
    rhs = [(0, c[0], c[1]) for c in V0]
    out = []
    for x in range(64):
        T = [((x >> i) & 1, (x >> (i + 3)) & 1) for i in range(3)]
        cr = [padd(pmul(A[(c + 1) % 3], T[(c + 2) % 3]), pmul(A[(c + 2) % 3], T[(c + 1) % 3]))
              for c in range(3)]
        if cr == rhs:
            out.append(T)
    return out

def hprime(a, b, T, g):
    """h' with (T5 + z*g*e2)(q) = a*h'; asserts parallelity."""
    A = [lin(e, a, b) for e in (E1, E2, E3)]
    vals = [at(T[k]) + (Z * at(g) if k == 2 else ZERO) for k in range(3)]
    i = [k for k in range(3) if A[k] != (0, 0)][0]
    h = vals[i] * at(A[i]).inv()
    for k in range(3):
        assert vals[k] == h * at(A[k])
    return h

def comb(alpha, T):
    S = (0, 0)
    for k in range(3):
        if alpha[k]: S = (S[0] ^ T[k][0], S[1] ^ T[k][1])
    return S

COLOURS = (("C1", (1, 0), (0, 1)), ("C2", (0, 1), (1, 0)))   # (E(A), g(Q))

def support_frames():
    for col, EA, g in COLOURS:
        for a, b in FRAMES:
            if lin(E1, a, b) != EA: continue
            for T in t5_values(a, b, g):
                yield col, a, b, g, T

def report(title, table):
    print(title)
    for k in sorted(table, key=repr):
        cols = sorted(table[k])
        print(f"    kappa = {k!r:22s} frames: {cols}")

# ---- Part A: Nr. 8 ---------------------------------------------------------
print("== Part A: Nr. 8 (E = X0, f = X1 g0, g0 not in HP1) ==")
nr8_surv = 0
for name, r4 in (("X0", (1, 0, 0)), ("X1", (0, 1, 0)), ("X0+X1", (1, 1, 0))):
    tab = {}
    for col, a, b, g, T in support_frames():
        S = comb(r4, T)                       # alpha . T5 = sum s_j h_j  (alpha2 = 0, c_g = 0)
        ra = at(lin(r4, a, b))
        UF = at(S) * at(S) + ra * ra * hprime(a, b, T, g)
        if UF.is0(): continue                 # t not in supp(U)
        kap = UF * (at(lin(E1, a, b)) * at(g)).inv()
        tab.setdefault(kap, set()).add((col, FORM[lin(r4, a, b)]))
    common = [k for k, v in tab.items() if {c for c, _ in v} == {"C1", "C2"}]
    nr8_surv += len(common)
    print(f"  r4 = {name}: common kappa for both colours: {common or 'none'}")
print(f"  Nr. 8 survivors: {nr8_surv}")
assert nr8_surv == 0

# ---- Part B: Nr. 7, Unterfall II -----------------------------------------
print("\n== Part B: Nr. 7 Unterfall II (alpha . Q1 = 1) ==")
for r4 in [(a0, a1, 1) for a0 in (0, 1) for a1 in (0, 1)]:
    tab = {}
    for col, a, b, g, T in support_frames():
        S = comb(r4, T)
        ra = at(lin(r4, a, b))
        UF = at(S) * at(S) + Z * at(g) * at(g) + ra * ra * hprime(a, b, T, g)
        if UF.is0(): continue
        kap = UF * (at(lin(E1, a, b)) * at(g)).inv()
        tab.setdefault(kap, set()).add((col, FORM[lin(r4, a, b)]))
    common = {k: v for k, v in tab.items() if {c for c, _ in v} == {"C1", "C2"}}
    assert list(common) == [Z + ONE]
    report(f"  r4 = {r4}: common kappa and r4(A) on support frames", common)
    forms = sorted({f for c, f in common[Z + ONE] if c == "C2"})
    print(f"    colour-2 values of r4(A): {forms}")

# ---- Part C: Nr. 7, Unterfall III ----------------------------------------
print("\n== Part C: Nr. 7 Unterfall III (E' = Y1 + Y2) ==")
Ep = (0, 1, 1)
for cl in (0, 1):
    for bname, beta in (("Y0", (1, 0, 0)), ("Y1", (0, 1, 0)), ("Y0+Y1", (1, 1, 0))):
        tab = {}
        for col, a, b, g, T in support_frames():
            if comb(Ep, T) != (g if cl else (0, 0)):     # E'.T5(Q) = c_lam * j0(Q)
                continue
            e = at(lin(Ep, a, b)); u = F(cl) + Z; j = at(g); bb = at(lin(beta, a, b))
            if e.is0(): continue                          # U_F = E' k would vanish
            h = u * j * e.inv()                           # E'(a) h' = (c_lam + z) j0
            assert h == hprime(a, b, T, g)
            UF = u * (bb * h + j) * (bb * h + j) + (u * bb * bb + e * e) * h
            if UF.is0(): continue
            kap = UF * (at(lin(E1, a, b)) * j).inv()
            tab.setdefault(kap, set()).add((col, FORM[lin(Ep, a, b)]))
        common = {k: v for k, v in tab.items() if {c for c, _ in v} == {"C1", "C2"}}
        if not common:
            print(f"  c_lam = {cl}, beta = {bname}: no common kappa -> excluded")
        else:
            report(f"  c_lam = {cl}, beta = {bname}: common kappa, E'(A) on support frames", common)
            ep_forms = {f for v in common.values() for _, f in v}
            print(f"    E'(A) takes the values {sorted(ep_forms)}"
                  + ("  -> one rank-one type only (projection on (E', t0))" if len(ep_forms) == 1 else ""))

# ---- Part D: frames dropped by the Helium filters -------------------------
print("\n== Part D: support frames compatible with the exact equations but dropped by the filters ==")
for r4 in [(a0, a1, 1) for a0 in (0, 1) for a1 in (0, 1)]:
    dropped = set()
    for col, a, b, g, T in support_frames():
        S = comb(r4, T); rp = lin(r4, a, b)
        ct = (S[0] & rp[1]) ^ (S[1] & rp[0]); dt = (g[0] & rp[1]) ^ (g[1] & rp[0])
        if rp != (ct, dt): continue
        helium_ok = (rp == (1, 1)) if col == "C1" else (rp in ((0, 0), (1, 1)))
        if not helium_ok: dropped.add((col, a, b, FORM[rp]))
    print(f"  II, r4 = {r4}: {len(dropped)} frames dropped by check_ii.cpp, r4(A) in "
          f"{sorted({d[3] for d in dropped})}")
for cl in (0, 1):
    dropped = set()
    for col, a, b, g, T in support_frames():
        if comb(Ep, T) != (g if cl else (0, 0)): continue
        ep = lin(Ep, a, b)
        helium_ok = (ep == (0, 1)) if col == "C1" else (ep == (cl, 1))
        if not helium_ok: dropped.add((col, a, b, FORM[ep]))
    print(f"  III, c_lam = {cl}: {len(dropped)} frames dropped by check_iii.cpp: "
          f"{sorted((d[0], d[3]) for d in dropped)}")
