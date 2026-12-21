#!/usr/bin/env python3
"""Independent counter-check for C12 Nr. 2 over F2 (report chatgpt-c12-nr2-grad2.md).

Written from the text of the report, without code of local.py / verify.py.
Differences to the report's programs:
  * no inner normalisation of the single-atom colour: all three colours 10, 01, 11
    are enumerated directly;
  * support rank over F2(z) by exact fraction-free elimination in F2[z]
    (no evaluation in a finite field, no determinants);
  * the same filter is also run for degree one (G, D, E constant) as a control:
    there it must NOT exclude everything (the degree-one case needs the lift).

Model (degree two).  P = e3, G = e1 + z e2.  Unknown D = D0 + z D1, E = E0 + z E1
with D_i, E_i in F2^3.  An Omega place has a frame (alpha, beta) (ordered, independent)
and a label; the two raw errors there are
    R = gR * G + h * D,   W = gW * G + h * E          (gR, gW, h bits)
and must equal (alpha x e, beta x e) for some e = e0 + z e1.
  single atom of colour (c, d): label (g, h), (gR, gW) = (c g, d g)
  triple atom:                  label (g1, g2, h), (gR, gW) = (g1, g2)
For every nonzero binary combination m of the label masks the vectors alpha + z beta of
all admissible places with m . label = 1 (plus P if the combination is nonzero on Y)
must span K^3, K = F2(z).
"""
import itertools, sys
from collections import Counter

VEC = range(1, 8)
def dot(a, b): return bin(a & b).count("1") & 1
def cross(a, b):
    a0, a1, a2 = a & 1, a >> 1 & 1, a >> 2 & 1
    b0, b1, b2 = b & 1, b >> 1 & 1, b >> 2 & 1
    return ((a1 & b2) ^ (a2 & b1)) | (((a2 & b0) ^ (a0 & b2)) << 1) | (((a0 & b1) ^ (a1 & b0)) << 2)

FRAMES = [(a, b) for a in VEC for b in VEC if a != b]
assert len(FRAMES) == 42
# image of e -> (alpha x e, beta x e), built directly from the cross product
IMG = {f: {(cross(f[0], e), cross(f[1], e)) for e in range(8)} for f in FRAMES}
assert all(len(s) == 8 for s in IMG.values())

# ---- exact rank over F2(z): polynomials are Python ints (bit i = coeff of z^i)
def pmul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1; b >>= 1
    return r
def rank_F2z(rows):
    rows = [list(r) for r in rows]
    rk = 0
    ncol = len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col]), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        p = rows[rk]
        for i in range(rk + 1, len(rows)):
            if rows[i][col]:
                q = rows[i][col]
                rows[i] = [pmul(x, p[col]) ^ pmul(y, q) for x, y in zip(rows[i], p)]
        rk += 1
    return rk
_rk_cache = {}
def span3(vecs):
    """vecs: frozenset of (alpha, beta) meaning alpha + z beta (beta = 0 allowed)."""
    if vecs not in _rk_cache:
        rows = [[(a >> i & 1) | ((b >> i & 1) << 1) for i in range(3)] for a, b in vecs]
        _rk_cache[vecs] = rank_F2z(rows) == 3
    return _rk_cache[vecs]
# self-test of the rank routine
assert rank_F2z([[1, 2, 0], [2, 4, 0]]) == 1 and rank_F2z([[1, 2, 0], [2, 1, 0], [0, 0, 3]]) == 3

P = 4
def run(kind, colour, degree):
    """kind 'single' or 'triple'; colour (c,d) for single; degree 1 or 2."""
    G = (1, 2) if degree == 2 else (1, 0)          # G0, G1
    if kind == "single":
        labels = [(g, h) for g in (0, 1) for h in (0, 1)]
        gRW = lambda lab: (colour[0] & lab[0], colour[1] & lab[0])
    else:
        labels = [(g1, g2, h) for g1 in (0, 1) for g2 in (0, 1) for h in (0, 1)]
        gRW = lambda lab: (lab[0], lab[1])
    nl = len(labels[0])
    masks = [m for m in itertools.product((0, 1), repeat=nl) if any(m)]
    umask = tuple([0] * (nl - 1) + [1])
    coeffs = range(8) if degree == 2 else (0,)
    realis = passU = passAll = 0
    hist = Counter()
    surv = []
    for D0, D1, E0, E1 in itertools.product(range(8), coeffs, range(8), coeffs):
        adm = []                                   # (frame, label)
        for f in FRAMES:
            img = IMG[f]
            for lab in labels:
                gR, gW = gRW(lab); h = lab[-1]
                R0 = (G[0] if gR else 0) ^ (D0 if h else 0)
                R1 = (G[1] if gR else 0) ^ (D1 if h else 0)
                W0 = (G[0] if gW else 0) ^ (E0 if h else 0)
                W1 = (G[1] if gW else 0) ^ (E1 if h else 0)
                if (R0, W0) in img and (R1, W1) in img:
                    adm.append((f, lab))
        if not any(lab[-1] for _, lab in adm):
            continue                               # v_* would be zero
        realis += 1
        ok = 0; okU = False
        for m in masks:
            vecs = {f for f, lab in adm if sum(x & y for x, y in zip(m, lab)) & 1}
            if any(m[:-1]):
                vecs.add((P, 0))
            good = span3(frozenset(vecs))
            ok += good
            if m == umask: okU = good
        hist[ok] += 1
        passU += okU
        if ok == len(masks):
            passAll += 1; surv.append((D0, D1, E0, E1))
    name = f"{kind}" + (f" colour {colour[0]}{colour[1]}" if kind == "single" else "")
    print(f"degree {degree}, {name}: tuples {8 ** (2 * degree)}, locally realisable {realis}, "
          f"pass U-test alone {passU}, histogram {dict(sorted(hist.items()))}, pass all {passAll}")
    return surv

print("== degree two (the claim of the report) ==")
tot = 0
for col in ((1, 0), (0, 1), (1, 1)):
    tot += len(run("single", col, 2))
tot += len(run("triple", None, 2))
print("degree two survivors in total:", tot)
print("== degree one (control: the local filter alone must not decide) ==")
for col in ((1, 0), (0, 1), (1, 1)):
    s = run("single", col, 1)
    print("   survivors with E0 = 0:", sum(1 for a, b, c, d in s if c == 0), "of", len(s))
s = run("triple", None, 1)
print("   survivors with E0 = 0:", sum(1 for a, b, c, d in s if c == 0), "of", len(s))
