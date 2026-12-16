#!/usr/bin/env python3
"""Where do this repository's lower bounds move the known lower bounds, format by format?

Tensor rank R_K(<a,b,c>) of matrix multiplication, sorted formats a <= b <= c:
  2 <= a <= b <= c <= 12, and for a = 2 also c <= 20.
Three field classes: every field ("jeder Körper"), characteristic 0 ("Charakteristik 0"), F_2 ("F2").

Both sides (known bounds and our bounds) are closed under substitution:
  R(<u,v,w>) >= R(<u-1,v,w>) + max(v,w)   over every field K, for u >= 2,
together with the permutation invariance of the rank. For a sorted format (a,b,c) the
predecessors are (a-1,b,c) with gain c, sort(a,b-1,c) with gain c and sort(a,b,c-1) with gain b.

Known bounds are taken from the literature formulas named in
erkundung/auftrag-opus-grenzverschiebung.md and from the Leaps in Bounds catalogue.
The catalogue values below are third-party data:

  Leaps in Bounds, https://github.com/daniel-munro/leaps-in-bounds
  commit d169b4c651c6088ded4c33d45c1d2b1f414bfd3e (2026-12-15)
  file literature/bounds/matmul-rank.csv,
  SHA-256 1ec050d794a784c36d99233d4fe9d9806bf404f061f74a0fa5e4154145c80033
  MIT License, Copyright (c) 2025 Daniel Munro.
  (LICENSE SHA-256 d9cdf834feda9eba59b4fb50700a7ae8ba0c09d0dd6bfe461cdea4c03a1d8994)

Only the lower-bound rows (constant, lower_bound, source) are reproduced, as plain numbers.
With --leaps-csv PATH the script checks them against a local copy of that file.

Usage:
  python3 grenzverschiebung.py [--leaps-csv PATH] [--stand PATH] [--out CSV]
"""

import argparse
import csv
import hashlib
import sys
from fractions import Fraction
from itertools import permutations
from math import comb

CLASSES = ("jeder Körper", "Charakteristik 0", "F2")
ALL = frozenset(CLASSES)
C0 = frozenset({"Charakteristik 0"})
F2 = frozenset({"F2"})

NMAX = 20          # largest dimension handled internally
PSTAND = ("geprüft", "Lean in der Erkundung", "gegengelesen", "nur Prosa")
RANK = {s: i for i, s in enumerate(PSTAND)}

LEAPS_COMMIT = "d169b4c651c6088ded4c33d45c1d2b1f414bfd3e"
LEAPS_SHA256 = "1ec050d794a784c36d99233d4fe9d9806bf404f061f74a0fa5e4154145c80033"

# (sorted format, lower bound over C, source key) -- every lower-bound row of the file.
LEAPS_LOWER = [
    ((2, 3, 3), 15, "yang-2026a"),
    ((2, 3, 4), 20, "yang-2026a"),
    ((2, 3, 5), 24, "yang-2026a"),
    ((2, 3, 5), 25, "tsyganov-et-al-2026"),
    ((2, 3, 6), 29, "yang-2026a"),
    ((2, 3, 6), 30, "yang-2026b"),
    ((2, 4, 4), 24, "yang-2026a"),
    ((2, 4, 4), 25, "yang-2026c"),
    ((2, 4, 4), 26, "jeserigk-2026"),
    ((2, 4, 5), 30, "yang-2026a"),
    ((2, 4, 5), 31, "yang-2026c"),
    ((2, 4, 6), 36, "yang-2026a"),
    ((2, 4, 6), 37, "yang-2026c"),
    ((2, 5, 5), 35, "yang-2026a"),
    ((2, 5, 5), 37, "yang-2026c"),
    ((2, 5, 6), 42, "yang-2026a"),
    ((2, 5, 6), 44, "yang-2026c"),
    ((2, 6, 6), 48, "yang-2026a"),
    ((2, 6, 6), 51, "yang-2026c"),
    ((2, 2, 2), 7, "winograd-1971"),
    ((2, 2, 3), 11, "alekseyev-1985"),
    ((2, 2, 3), 10, "brockett-dobkin-1978"),
    ((2, 2, 4), 13, "brockett-dobkin-1978"),
    ((2, 2, 4), 14, "shitov-2026"),
    ((2, 2, 5), 16, "brockett-dobkin-1978"),
    ((2, 2, 5), 18, "shitov-2026"),
    ((2, 2, 6), 19, "brockett-dobkin-1978"),
    ((2, 2, 6), 21, "shitov-2026"),
    ((2, 3, 3), 14, "brockett-dobkin-1978"),
    ((2, 3, 4), 18, "brockett-dobkin-1978"),
    ((2, 3, 5), 22, "brockett-dobkin-1978"),
    ((2, 3, 6), 26, "brockett-dobkin-1978"),
    ((2, 4, 4), 23, "brockett-dobkin-1978"),
    ((2, 4, 5), 28, "brockett-dobkin-1978"),
    ((2, 4, 6), 33, "brockett-dobkin-1978"),
    ((2, 5, 5), 34, "brockett-dobkin-1978"),
    ((2, 5, 6), 40, "brockett-dobkin-1978"),
    ((2, 6, 6), 47, "brockett-dobkin-1978"),
    ((3, 3, 3), 17, "brockett-dobkin-1978"),
    ((3, 3, 3), 18, "blaser-1999"),
    ((3, 3, 3), 19, "blaser-2003"),
    ((3, 3, 4), 22, "brockett-dobkin-1978"),
    ((3, 3, 4), 23, "blaser-1999"),
    ((3, 3, 4), 24, "blaser-2003"),
    ((3, 3, 5), 27, "brockett-dobkin-1978"),
    ((3, 3, 5), 28, "blaser-1999"),
    ((3, 3, 5), 29, "blaser-2003"),
    ((3, 3, 6), 32, "brockett-dobkin-1978"),
    ((3, 3, 6), 33, "blaser-1999"),
    ((3, 3, 6), 34, "blaser-2003"),
    ((3, 4, 4), 27, "brockett-dobkin-1978"),
    ((3, 4, 4), 28, "blaser-1999"),
    ((3, 4, 5), 33, "brockett-dobkin-1978"),
    ((3, 4, 5), 34, "blaser-1999"),
    ((3, 4, 6), 39, "brockett-dobkin-1978"),
    ((3, 4, 6), 40, "blaser-1999"),
    ((3, 5, 5), 39, "brockett-dobkin-1978"),
    ((3, 5, 5), 40, "blaser-1999"),
    ((3, 5, 6), 46, "brockett-dobkin-1978"),
    ((3, 5, 6), 47, "blaser-1999"),
    ((3, 6, 6), 53, "brockett-dobkin-1978"),
    ((3, 6, 6), 54, "blaser-1999"),
    ((4, 4, 4), 31, "brockett-dobkin-1978"),
    ((4, 4, 4), 33, "blaser-1999"),
    ((4, 4, 4), 34, "blaser-2003"),
    ((4, 4, 5), 38, "brockett-dobkin-1978"),
    ((4, 4, 5), 40, "blaser-1999"),
    ((4, 4, 5), 41, "blaser-2003"),
    ((4, 4, 6), 45, "brockett-dobkin-1978"),
    ((4, 4, 6), 47, "blaser-1999"),
    ((4, 4, 6), 48, "blaser-2003"),
    ((4, 5, 5), 44, "brockett-dobkin-1978"),
    ((4, 5, 5), 46, "blaser-1999"),
    ((4, 5, 6), 52, "brockett-dobkin-1978"),
    ((4, 5, 6), 54, "blaser-1999"),
    ((4, 6, 6), 59, "brockett-dobkin-1978"),
    ((4, 6, 6), 61, "blaser-1999"),
    ((5, 5, 5), 49, "brockett-dobkin-1978"),
    ((5, 5, 5), 52, "blaser-1999"),
    ((5, 5, 5), 53, "blaser-2003"),
    ((5, 5, 6), 58, "brockett-dobkin-1978"),
    ((5, 5, 6), 61, "blaser-1999"),
    ((5, 5, 6), 62, "blaser-2003"),
    ((5, 6, 6), 65, "brockett-dobkin-1978"),
    ((5, 6, 6), 68, "blaser-1999"),
    ((6, 6, 6), 71, "brockett-dobkin-1978"),
    ((6, 6, 6), 75, "blaser-1999"),
    ((6, 6, 6), 76, "blaser-2003"),
]

OWN_LEAPS_SOURCES = {"jeserigk-2026"}   # B-034 of this repository; not counted as known


def ceil_frac(x):
    x = Fraction(x)
    return -((-x.numerator) // x.denominator)


def orients(fmt):
    return set(permutations(fmt))


# ---------------------------------------------------------------------------
# Sources. Each source: id, label, side ('bekannt' | 'eigen'), classes, flags, fn(fmt) -> int | None.
# fn gets the sorted format and returns the best direct value of that source for it.
# ---------------------------------------------------------------------------

SOURCES = []


def source(sid, label, side, classes, fn, *, pruef=None, anspruch=False, hand=""):
    """hand: how the statement was read; text starting with "zweite Hand" marks a formula
    that nobody in the project has read in the original source."""
    SOURCES.append(dict(id=sid, label=label, side=side, classes=frozenset(classes), fn=fn,
                        pruef=pruef, anspruch=anspruch, hand=hand,
                        zweite_hand=hand.startswith("zweite Hand") or anspruch))


def best(values):
    values = [v for v in values if v is not None]
    return max(values) if values else None


def fixed(table):
    return lambda fmt: table.get(fmt)


def n2m(fmt, cond, val):
    """Formula for <n,2,m> (any position of the 2), maximised over orientations."""
    return best(val(n, m) for (n, two, m) in orients(fmt) if two == 2 and cond(n, m))


# --- known: literature -------------------------------------------------------

def blaeser99_rect(fmt):
    # R(<l,m,n>) >= lm + mn + l - m + n - 3 for n >= l >= 2
    return best(l * m + m * n + l - m + n - 3 for (l, m, n) in orients(fmt) if n >= l >= 2)


def blaeser99_square(fmt):
    a, b, c = fmt
    return ceil_frac(Fraction(5, 2) * a * a - 3 * a) if a == b == c else None


def blaeser03(fmt):
    # R(<n,m,n>) >= 2mn + 2n - m - 2 for m >= n >= 3
    return best(2 * m * n + 2 * n - m - 2 for (n, m, n2) in orients(fmt) if n == n2 and m >= n >= 3)


def landsberg14(fmt):
    # over C: R(<n,n,m>) >= (2k+1)/(k+1) nm + n^2 - (1 + 2k binom(2k,k-1)) n, 1 <= k <= n-1
    vals = []
    for (n, n2, m) in orients(fmt):
        if n != n2:
            continue
        for k in range(1, n):
            vals.append(ceil_frac(Fraction(2 * k + 1, k + 1) * n * m + n * n
                                  - (1 + 2 * k * comb(2 * k, k - 1)) * n))
    return best(vals)


def yang_satz2(fmt):
    return n2m(fmt, lambda n, m: m >= n >= 4, lambda n, m: (n + 2) * m + n - 3)


def yang_n3(fmt):
    return n2m(fmt, lambda n, m: n == 3 and m >= 3, lambda n, m: ceil_frac(Fraction(24 * m + 2, 5)))


def tsyganov(fmt):
    return n2m(fmt, lambda n, m: n == 3 and m >= 3, lambda n, m: (24 * m) // 5 + 1)


def shitov(fmt):
    return n2m(fmt, lambda n, m: n == 2, lambda n, m: ceil_frac(Fraction(7 * m, 2)))


def stapleton_b(fmt):
    return best((n + p) * m + n - 2 for (n, p, m) in orients(fmt)
                if n >= 4 and p >= 3 and (p - 1) * m >= n - 1)


def stapleton_a(fmt):
    return best(6 * m + 1 for (x, y, m) in orients(fmt) if x == y == 3 and m >= 2)


def nazarov_f(K, n, s):
    if s == n >= 3:
        return Fraction((K ** s - 1) ** 2, K ** s - 2 * K + 1)
    if s > n >= 3:
        return Fraction((K ** (s - 1) - 1) * (K ** s - 1), K ** (s - 1) - K ** (s - n))
    if s == n == 2:
        return Fraction(K ** s + 3)
    if s > n == 2:
        return Fraction(K ** s + 1)
    return None


def nazarov_q2(fmt):
    vals = []
    for (n, s, m) in orients(fmt):
        if 2 <= n <= s:
            f = nazarov_f(2, n, s)
            vals.append(ceil_frac((n + s - 1) * (1 + 1 / (f - 1)) * m))
    return best(vals)


leaps_c0 = {}
for fmt, val, src in LEAPS_LOWER:
    if src in OWN_LEAPS_SOURCES:
        continue
    if val > leaps_c0.get(fmt, (0, ""))[0]:
        leaps_c0[fmt] = (val, src)


def leaps(fmt):
    return leaps_c0.get(fmt, (None, ""))[0]


source("blaeser99r", "Bläser 1999, rechteckig", "bekannt", ALL, blaeser99_rect,
       hand="zweite Hand (Bläser 2003, Gl. (1); Wang 2026, §1.1)")
source("blaeser99q", "Bläser 1999, quadratisch", "bekannt", ALL, blaeser99_square,
       hand="zweite Hand (Bläser 2003, §1; Landsberg 2014, S. 1)")
source("blaeser03", "Bläser 2003", "bekannt", ALL, blaeser03,
       hand="Satzformel im Original gesehen (Literaturwache 445)")
source("landsberg14", "Landsberg 2014, Satz 1.1 (über ℂ)", "bekannt", C0, landsberg14,
       hand="Original gelesen (arXiv:1206.1530v2)")
source("yang2", "Yang, Satz 2", "bekannt", ALL, yang_satz2,
       hand="Original (arXiv:2609.14393v3)")
source("yang1", "Yang, Satz 1 (n = 3)", "bekannt", ALL, yang_n3,
       hand="Original (arXiv:2609.14393v3)")
source("tsyganov", "Tsyganov–Parkina–Samsonov–Rakhuba", "bekannt", ALL, tsyganov,
       hand="Original (arXiv:2609.22054v1)")
source("shitov", "Shitov, ⌈7m/2⌉", "bekannt", ALL, shitov,
       hand="zweite Hand (Yang §2; Lean-Zertifikat bei Leaps)")
source("pengwu", "Peng–Wu", "bekannt", ALL,
       fixed({(3, 3, 4): 26, (3, 4, 4): 32, (4, 4, 4): 37}), hand="Original (TeX, Satz th:main)")
source("ivanov", "Ivanov, ⟨3,3,3⟩ ≥ 21", "bekannt", ALL, fixed({(3, 3, 3): 21}),
       hand="zweite Hand (Peng–Wu)")
source("stapletonB", "Stapleton, Satz B (Anspruch)", "bekannt", ALL, stapleton_b,
       anspruch=True, hand="Anspruch, nur Autorenbeschreibung gelesen")
source("stapletonA", "Stapleton, Satz A (Anspruch)", "bekannt", ALL, stapleton_a,
       anspruch=True, hand="Anspruch, nur Autorenbeschreibung gelesen")
source("wupeng", "Wu–Peng (𝔽₂)", "bekannt", F2,
       fixed({(3, 3, 3): 22, (3, 4, 4): 32, (4, 4, 4): 39}), hand="Abstract des Originals")
source("trr", "Tomar–Rousseau–Rudich (𝔽₂)", "bekannt", F2, fixed({(3, 3, 3): 23}),
       hand="Abstract und Einleitung des Originals")
source("tomar", "Tomar (𝔽₂)", "bekannt", F2, fixed({(3, 3, 4): 27, (4, 4, 4): 35}),
       hand="zweite Hand (Peng–Wu, MathWorld)")
source("sun", "Sun (𝔽₂)", "bekannt", F2, fixed({(3, 3, 4): 28}), hand="zweite Hand (Peng–Wu)")
source("wang", "Wang (𝔽₂)", "bekannt", F2,
       fixed({(3, 3, 3): 20, (2, 3, 4): 19, (3, 3, 4): 25, (3, 4, 4): 29}), hand="Original (§§1.1, 1.2, 7)")
source("nazarov", "Nazarov 2023 (𝔽_q, q = 2)", "bekannt", F2, nazarov_q2,
       hand="Volltext vom Begleitchat gelesen")
source("leaps", "Leaps in Bounds (ℂ)", "bekannt", C0, leaps, hand="Katalog, Rang über ℂ")


# --- ours ----------------------------------------------------------------------

def n32(fmt, cond, val):
    return n2m(fmt, lambda n, m: n == 3 and cond(m), lambda n, m: val(m))


def m0(n, p):
    d, a = n - 1, p - 1
    delta_max = max(0, d // a - a + 1)
    k_max = d + (d - 1) * delta_max
    return max(n, k_max // a + 1)


def kd(fmt):
    return best((n + p) * m + n for (n, p, m) in orients(fmt)
                if m >= n >= 5 and (n - 1) // 2 + 2 <= p <= n)


def kdg(fmt):
    return best((n + p) * m + n for (n, p, m) in orients(fmt)
                if ((p >= 4 and n >= 5) or (p == 3 and n >= 7)) and m >= m0(n, p))


def s_plus_one(fmt):
    return best((n + p) * m + n - 1 for (n, p, m) in orients(fmt)
                if n >= 4 and p >= 3 and m >= 4 and (p - 1) * m >= n - 1)


def satz_f_q2(fmt):
    return best(ceil_frac(Fraction(2097 * m, 349)) for (x, y, m) in orients(fmt)
                if x == y == 3 and m >= 1)


source("B-034", "B-034, ⟨4,2,4⟩ = 26", "eigen", ALL, fixed({(2, 4, 4): 26}), pruef="geprüft")
source("B-035", "B-035, ⟨3,2,7⟩ = 35", "eigen", ALL, lambda f: n32(f, lambda m: m == 7, lambda m: 35),
       pruef="geprüft")
source("B-036", "B-036, ⟨3,2,5k+2⟩ ≥ 24k+11", "eigen", ALL,
       lambda f: n32(f, lambda m: m >= 7 and m % 5 == 2, lambda m: 24 * ((m - 2) // 5) + 11), pruef="geprüft")
source("B-037", "B-037, ⟨3,2,5k+3⟩ ≥ 24k+16", "eigen", ALL,
       lambda f: n32(f, lambda m: m >= 13 and m % 5 == 3, lambda m: 24 * ((m - 3) // 5) + 16), pruef="geprüft")
source("B-038", "B-038, ⟨3,2,8⟩ = 40", "eigen", ALL, lambda f: n32(f, lambda m: m == 8, lambda m: 40),
       pruef="geprüft")
source("B-039", "B-039, 83R ≥ 402m", "eigen", ALL,
       lambda f: n32(f, lambda m: m >= 3, lambda m: ceil_frac(Fraction(402 * m, 83))), pruef="geprüft")
source("B-040", "B-040, 5R ≥ 24m+7 (m ≥ 12)", "eigen", ALL,
       lambda f: n32(f, lambda m: m >= 12, lambda m: ceil_frac(Fraction(24 * m + 7, 5))), pruef="geprüft")
source("B-041", "B-041, 340R ≥ 1647m", "eigen", ALL,
       lambda f: n32(f, lambda m: m >= 3, lambda m: ceil_frac(Fraction(1647 * m, 340))), pruef="geprüft")
source("B-042", "B-042, 13R ≥ 63m", "eigen", ALL,
       lambda f: n32(f, lambda m: m >= 3, lambda m: ceil_frac(Fraction(63 * m, 13))), pruef="geprüft")
source("B-043a", "B-043, 34R ≥ 165m", "eigen", ALL,
       lambda f: n32(f, lambda m: m >= 3, lambda m: ceil_frac(Fraction(165 * m, 34))), pruef="geprüft")
source("B-043r16", "B-043, ⟨3,2,16⟩ = 79", "eigen", ALL, lambda f: n32(f, lambda m: m == 16, lambda m: 79),
       pruef="geprüft")
source("B-043ne2", "B-043, 335R ≥ 1626m (2 ≠ 0)", "eigen", C0,
       lambda f: n32(f, lambda m: m >= 3, lambda m: ceil_frac(Fraction(1626 * m, 335))), pruef="geprüft")
source("A9", "⟨3,2,9⟩ = 45 (A₉)", "eigen", ALL, lambda f: n32(f, lambda m: m == 9, lambda m: 45),
       pruef="Lean in der Erkundung")
source("Y+1", "Yang + 1 (yang_plus_one_all)", "eigen", ALL,
       lambda f: n2m(f, lambda n, m: m >= n >= 4, lambda n, m: (n + 2) * m + n - 2),
       pruef="Lean in der Erkundung")
source("4m+3", "⟨4,2,m⟩ ≥ 6m + 3 (m ≥ 8)", "eigen", ALL,
       lambda f: n2m(f, lambda n, m: n == 4 and m >= 8, lambda n, m: 6 * m + 3), pruef="gegengelesen")
source("525", "⟨5,2,5⟩ ≥ 39", "eigen", ALL, fixed({(2, 5, 5): 39}), pruef="gegengelesen")
source("S+1", "Stapleton + 1", "eigen", ALL, s_plus_one, pruef="gegengelesen")
source("KD", "Stapleton + 2 (KD)", "eigen", ALL, kd, pruef="gegengelesen")
source("K-DG", "Stapleton + 2 (K-DG)", "eigen", ALL, kdg, pruef="gegengelesen")
source("445", "⟨4,4,5⟩ ≥ 44", "eigen", ALL, fixed({(4, 4, 5): 44}), pruef="gegengelesen")
source("F", "Satz F (𝔽₂)", "eigen", F2, satz_f_q2, pruef="gegengelesen")

SRC = {s["id"]: s for s in SOURCES}


# ---------------------------------------------------------------------------
# Closure under substitution
# ---------------------------------------------------------------------------

def all_formats(nmax=NMAX):
    return [(a, b, c) for a in range(1, nmax + 1) for b in range(a, nmax + 1) for c in range(b, nmax + 1)]


def predecessors(fmt):
    a, b, c = fmt
    out = []
    if a >= 2:
        out.append(((a - 1, b, c), c))
    if b >= 2:
        out.append((tuple(sorted((a, b - 1, c))), c))
    if c >= 2:
        out.append((tuple(sorted((a, b, c - 1))), b))
    return [(p, g) for p, g in out if p[0] >= 1]


def key(entry, side):
    """Order on candidate bounds: larger value first; then better standing."""
    v, sid, base, steps = entry
    s = SRC[sid]
    if side == "eigen":
        tie = -RANK[s["pruef"]]
    else:
        tie = (0 if s["anspruch"] else 1) * 2 + (0 if s["zweite_hand"] else 1)
    return (v, tie, -len(steps))


def hull(sources, cls, side, closure=True):
    formats = sorted(all_formats(), key=lambda f: (sum(f), f))
    H = {}
    for fmt in formats:
        cands = []
        for s in sources:
            if cls not in s["classes"]:
                continue
            v = s["fn"](fmt)
            if v is not None:
                cands.append((v, s["id"], fmt, ()))
        for p, g in (predecessors(fmt) if closure else []):
            if p in H:
                v, sid, base, steps = H[p]
                cands.append((v + g, sid, base, steps + (g,)))
        if cands:
            H[fmt] = max(cands, key=lambda e: key(e, side))
    return H


def fmt_str(f):
    return "⟨%d,%d,%d⟩" % f


def describe(entry):
    v, sid, base, steps = entry
    s = SRC[sid]
    txt = s["label"]
    if sid == "leaps":
        txt += " [" + leaps_c0[base][1] + "]"
    if steps:
        txt += " an %s, Substitution %s" % (fmt_str(base), " ".join("+%d" % g for g in steps))
    return txt


def marks(entry):
    return SRC[entry[1]]["hand"]


def requested_formats():
    out = []
    for a in range(2, NMAX + 1):
        for b in range(a, NMAX + 1):
            for c in range(b, NMAX + 1):
                if c <= 12 or (a == 2 and c <= 20):
                    out.append((a, b, c))
    return out


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------

def check_leaps_csv(path):
    data = open(path, "rb").read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != LEAPS_SHA256:
        print("WARNING: SHA-256 of %s is %s, expected %s" % (path, digest, LEAPS_SHA256), file=sys.stderr)
    rows = []
    upper = {}
    for r in csv.DictReader(data.decode("utf-8").splitlines()):
        fmt = tuple(int(x) for x in r["constant"].split("-")[2:5])
        if r["lower_bound"]:
            rows.append((fmt, int(r["lower_bound"]), r["source"]))
        if r["upper_bound"]:
            upper[fmt] = min(upper.get(fmt, 10 ** 9), int(r["upper_bound"]))
    assert sorted(rows) == sorted(LEAPS_LOWER), "embedded Leaps rows differ from the file"
    return upper


def check_upper(H_own, upper, what):
    bad = []
    for fmt, ub in upper.items():
        fmt = tuple(sorted(fmt))
        if fmt in H_own and H_own[fmt][0] > ub:
            bad.append((fmt, H_own[fmt][0], ub))
    if bad:
        print("UPPER-BOUND CONFLICT (%s): %s" % (what, bad), file=sys.stderr)
    return not bad


def stand_upper(path):
    """Upper bounds from erkundung/stand.yml (raenge) that hold over every field."""
    try:
        import yaml
    except ImportError:
        return {}
    data = yaml.safe_load(open(path, encoding="utf-8"))
    out = {}
    for r in data.get("raenge", []):
        if r.get("koerper") == "jeder Körper" and r.get("oben") is not None:
            fmt = tuple(sorted((r["n"], r["k"], r["m"])))
            out[fmt] = min(out.get(fmt, 10 ** 9), int(r["oben"]))
    return out


def three_two_upper(m):
    # B-043, upper_floor16: R(<3,2,m>) <= 5m - floor(m/16), every field, m >= 3
    return 5 * m - m // 16


# ---------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--leaps-csv")
    ap.add_argument("--stand")
    ap.add_argument("--out", default="grenzverschiebung.csv")
    args = ap.parse_args()

    known = [s for s in SOURCES if s["side"] == "bekannt"]
    known_nc = [s for s in known if not s["anspruch"]]
    own = [s for s in SOURCES if s["side"] == "eigen"]
    levels = {
        "geprüft": [s for s in own if RANK[s["pruef"]] <= 0],
        "bis Lean": [s for s in own if RANK[s["pruef"]] <= 1],
        "bis Lean, S+1 mit E6": [s for s in own if RANK[s["pruef"]] <= 1 or s["id"] == "S+1"],
        "alle": own,
    }

    H = {}
    for cls in CLASSES:
        H[("bekannt", cls)] = hull(known, cls, "bekannt")
        H[("bekannt_nc", cls)] = hull(known_nc, cls, "bekannt")
        for lv, srcs in levels.items():
            H[(lv, cls)] = hull(srcs, cls, "eigen")

    # sanity: every all-field known value is at least the catalogue value of an all-field source
    for fmt, val, src in LEAPS_LOWER:
        if src.startswith(("blaser", "yang", "shitov", "tsyganov")):
            assert H[("bekannt_nc", "jeder Körper")][fmt][0] >= val, (fmt, val, src)

    ok = True
    if args.leaps_csv:
        upper = check_leaps_csv(args.leaps_csv)
        ok &= check_upper(H[("alle", "Charakteristik 0")], upper, "Leaps, über ℂ")
    if args.stand:
        up = stand_upper(args.stand)
        for cls in CLASSES:
            ok &= check_upper(H[("alle", cls)], up, "stand.yml, " + cls)
    up32 = {(2, 3, m): three_two_upper(m) for m in range(3, NMAX + 1)}
    for cls in CLASSES:
        ok &= check_upper(H[("alle", cls)], up32, "B-043 upper_floor16, " + cls)

    fields = ["format", "a", "b", "c", "koerperklasse",
              "bekannt", "bekannt_quelle", "bekannt_markierung",
              "bekannt_ohne_anspruch", "bekannt_ohne_anspruch_quelle", "bekannt_ohne_anspruch_markierung",
              "unser", "unser_satz", "unser_pruefstand", "unser_herkunft",
              "differenz", "differenz_ohne_anspruch",
              "unser_nur_geprueft", "differenz_nur_geprueft",
              "unser_bis_lean", "differenz_bis_lean",
              "unser_bis_lean_mit_e6", "differenz_bis_lean_mit_e6"]
    rows = []
    for fmt in requested_formats():
        for cls in CLASSES:
            kb = H[("bekannt", cls)].get(fmt)
            kn = H[("bekannt_nc", cls)].get(fmt)
            ow = H[("alle", cls)].get(fmt)
            row = {f: "" for f in fields}
            row.update(format=fmt_str(fmt), a=fmt[0], b=fmt[1], c=fmt[2], koerperklasse=cls)
            row["bekannt"] = kb[0] if kb else ""
            row["bekannt_quelle"] = describe(kb) if kb else ""
            row["bekannt_markierung"] = marks(kb) if kb else ""
            row["bekannt_ohne_anspruch"] = kn[0] if kn else ""
            row["bekannt_ohne_anspruch_quelle"] = describe(kn) if kn else ""
            row["bekannt_ohne_anspruch_markierung"] = marks(kn) if kn else ""
            if ow:
                row["unser"] = ow[0]
                row["unser_satz"] = describe(ow)
                row["unser_pruefstand"] = SRC[ow[1]]["pruef"]
                row["unser_herkunft"] = "Hülle" if ow[3] else "direkt"
                row["differenz"] = ow[0] - kb[0] if kb else ""
                row["differenz_ohne_anspruch"] = ow[0] - kn[0] if kn else ""
            for lv, col in (("geprüft", "nur_geprueft"), ("bis Lean", "bis_lean"),
                            ("bis Lean, S+1 mit E6", "bis_lean_mit_e6")):
                e = H[(lv, cls)].get(fmt)
                row["unser_" + col] = e[0] if e else ""
                row["differenz_" + col] = (e[0] - kb[0]) if (e and kb) else ""
            rows.append(row)

    with open(args.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    # summary: formats with a real improvement, per field class and standing
    req = requested_formats()
    print("formats:", len(req), "rows:", len(rows), "checks:", "ok" if ok else "FAILED")
    print("\nFormate mit echter Verbesserung (unser > bekannt), kumulativ nach Prüfstand der eigenen Sätze")
    print("%-18s %-22s %10s %10s %10s %10s" % ("Klasse", "eigene Sätze", "> inkl.A", "= inkl.A", "> ohne A", "= ohne A"))
    for cls in CLASSES:
        for lv in levels:
            own_h = H[(lv, cls)]
            def cmp(kind, op):
                kh = H[(kind, cls)]
                return sum(1 for f in req if f in own_h and f in kh and op(own_h[f][0], kh[f][0]))
            print("%-18s %-22s %10d %10d %10d %10d" % (
                cls, lv, cmp("bekannt", lambda u, k: u > k), cmp("bekannt", lambda u, k: u == k),
                cmp("bekannt_nc", lambda u, k: u > k), cmp("bekannt_nc", lambda u, k: u == k)))
    print("\nNur direkte Werte (ohne Substitution) der Sätze mit Prüfstand geprüft oder Lean in der Erkundung")
    for cls in CLASSES:
        d = hull(levels["bis Lean"], cls, "eigen", closure=False)
        for kind, name in (("bekannt", "inkl.A"), ("bekannt_nc", "ohne A")):
            kh = H[(kind, cls)]
            imp = [f for f in req if f in d and f in kh and d[f][0] > kh[f][0]]
            print("  %-18s gegen bekannt %s: %d Formate" % (cls, name, len(imp)))
    print("\nVerbesserungen nach Prüfstand des besten eigenen Werts (gegen bekannt inkl. Anspruch)")
    for cls in CLASSES:
        rs = [r for r in rows if r["koerperklasse"] == cls and r["differenz"] != "" and r["differenz"] > 0]
        print("  %-18s" % cls, ", ".join("%s %d" % (st, sum(1 for r in rs if r["unser_pruefstand"] == st))
                                         for st in PSTAND),
              "| direkt %d, Hülle %d" % (sum(1 for r in rs if r["unser_herkunft"] == "direkt"),
                                         sum(1 for r in rs if r["unser_herkunft"] == "Hülle")))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
