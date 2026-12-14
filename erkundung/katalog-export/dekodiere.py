# Außerhalb der Stufen, ungeprüft, kein Status.
"""Decode the rank-one decompositions stored as digit-packed lists in
lean/YangBounds/Pappus*.lean into JSON coefficient tables.

Nothing is searched or recomputed: every coefficient is the digit stored in
the Lean list, read with the `Arithmetic` of the Lean check, and the output
matrix is divided by the scale `d` of the `Sound` instance, exactly as
`MatMulRank.Pappus.algorithm` (lean/YangBounds/PappusCheck.lean) does:

    alpha t = form (u-digits),  beta t = form (v-digits),
    coeff t = (w-digits) / d.

Digit positions (PappusCheck.check): u at i*2+j (3x2), v at k*m+l (2xm),
w at p*m+q (3xm), least significant digit first.

For the blocks over Z, Z[1/2] and Z[1/6] it also writes a witness in the
Leaps in Bounds certificate format (constant matmul-rank-2-3-m, format
matmul; nothing is submitted). Leaps uses the trace form
<n,m,p> = sum a_ij b_jk c_ki with u (n x m), v (m x p), w (p x n). A
decomposition (U, V, W) of <3,2,m> in the convention of the JSON files gives
the witness (U^T, W, V^T) of <2,3,m>:
  sum_t U^T[a][b] W[b'][c] V^T[c'][a'] = sum_t U[b][a] V[a'][c'] W[b'][c]
                                        = [a=a'][b=b'][c=c'].

Usage: python3 dekodiere.py [repo-root] [json-dir] [yaml-dir]
Standard library only.
"""

import json
import os
import re
import sys
from fractions import Fraction

HINWEIS = "Außerhalb der Stufen, ungeprüft, kein Status."

# --- GF(2)[t] as Python ints (bit i = coefficient of t^i) -------------------

def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pdivmod(a, b):
    q = 0
    db = b.bit_length()
    while a and a.bit_length() >= db:
        s = a.bit_length() - db
        q ^= 1 << s
        a ^= b << s
    return q, a


def pgcd(a, b):
    while b:
        a, b = b, pdivmod(a, b)[1]
    return a


def pstr(a):
    if a == 0:
        return "0"
    parts = []
    for i in range(a.bit_length() - 1, -1, -1):
        if a >> i & 1:
            parts.append("1" if i == 0 else ("t" if i == 1 else "t^%d" % i))
    return "+".join(parts)


def ratfunc_str(num, den):
    """num/den in F2(t), reduced, as a string."""
    if num == 0:
        return "0"
    g = pgcd(num, den)
    num = pdivmod(num, g)[0]
    den = pdivmod(den, g)[0]
    if den == 1:
        return pstr(num)
    n = pstr(num)
    if "+" in n:
        n = "(" + n + ")"
    return n + "/(" + pstr(den) + ")"


def coeffs_to_poly(cs):
    """Lean coefficient list (ascending, natural numbers) -> GF(2) polynomial."""
    r = 0
    for i, c in enumerate(cs):
        if c % 2:
            r |= 1 << i
    return r

# --- readers matching the Lean `Arithmetic` instances -----------------------

def read_q(x):
    """qOps.read (PappusDyadic): even codes >= 0, odd codes negative."""
    return x // 2 if x % 2 == 0 else -(x // 2) - 1


def read_int5(x):
    """intOps.read (PappusHopcroftKerr): 0,1,2,3,4 -> 0,1,2,-2,-1."""
    return x if x <= 2 else x - 5


def digits(x, base, n):
    out = []
    for _ in range(n):
        out.append(x % base)
        x //= base
    return out, x  # x is the remainder above the n digits (should be 0)


# --- the building blocks ----------------------------------------------------
# name, file, Lean identifier, m, rank, ring, kind, scale
#  kind: "q" (qOps-type, base 256, sign code), "poly" (polyOps d, base 256),
#        "bin" (polyOps [1] specialised at t = 0), "gf3" (gf3Ops, base 3),
#        "int5" (intOps, base 5)

BLOCKS = [
    ("3x2x3-r15-z-hk3", "PappusHopcroftKerr.lean", "hk3", 3, 15, "Z", "int5", 1),
    ("3x2x4-r20-z-hk4", "PappusHopcroftKerr.lean", "hk4", 4, 20, "Z", "int5", 1),
    ("3x2x5-r25-z-hk5", "PappusHopcroftKerr.lean", "hk5", 5, 25, "Z", "int5", 1),
    ("3x2x13-r64-z2-q13", "PappusData13.lean", "q13", 13, 64, "Z[1/2]", "q", 16),
    ("3x2x13-r64-f2t-terms13", "PappusData13.lean", "terms13", 13, 64, "F2(t)", "poly",
     [0, 0, 1, 0, 0, 0, 1]),           # denom13 = t^2 (t+1)^4
    ("3x2x14-r69-z2-q14", "PappusData14.lean", "q14", 14, 69, "Z[1/2]", "q", 8),
    ("3x2x14-r69-f2t-terms14", "PappusData14.lean", "terms14", 14, 69, "F2(t)", "poly",
     [0, 0, 0, 1, 0, 1]),              # denom = t^3 (t+1)^2
    ("3x2x15-r74-z2-q15", "PappusDyadic.lean", "q15", 15, 74, "Z[1/2]", "q", 8),
    ("3x2x15-r74-f2t-terms15", "PappusData15.lean", "terms15", 15, 74, "F2(t)", "poly",
     [0, 0, 0, 1, 0, 1]),
    ("3x2x16-r79-z2-q16", "PappusDyadic.lean", "q16", 16, 79, "Z[1/2]", "q", 8),
    ("3x2x16-r79-f2t-terms16", "PappusData16.lean", "terms16", 16, 79, "F2(t)", "poly",
     [0, 0, 0, 1, 0, 1]),
    ("3x2x16-r79-gf2-binaryTerms16", "PappusBinary16.lean", "binaryTerms16", 16, 79, "GF(2)",
     "bin", 1),
    ("3x2x17-r84-gf2-terms17", "PappusData17.lean", "terms17", 17, 84, "GF(2)", "bin", 1),
    ("3x2x18-r89-gf2-binaryTerms18", "PappusData18.lean", "binaryTerms18", 18, 89, "GF(2)",
     "bin", 1),
    ("3x2x25-r123-z6-q25", "PappusData25Q.lean", "q25", 25, 123, "Z[1/6]", "q", 6),
    ("3x2x25-r123-f2t-poly25", "PappusData25Poly.lean", "poly25", 25, 123, "F2(t)", "poly",
     [0, 0, 1, 0, 1]),                 # denom25 = t^2 (t+1)^2
    ("3x2x25-r123-gf3-gf3_25", "PappusData25Three.lean", "gf3_25", 25, 123, "GF(3)", "gf3", 1),
]

GUELTIG = {
    "Z": "jeder Körper",
    "Z[1/2]": "jeder Körper mit 2 ≠ 0",
    "Z[1/6]": "jeder Körper mit 2 ≠ 0 und 3 ≠ 0",
    "F2(t)": "jeder Körper der Charakteristik 2 mit t ∉ {0, 1} (Nenner nur t^a (t+1)^b)",
    "GF(2)": "jeder Körper der Charakteristik 2",
    "GF(3)": "jeder Körper der Charakteristik 3",
}

KODIERUNG = {
    "q": "qOps (PappusDyadic.lean): Basis 256, gerade Ziffer c -> c/2, ungerade c -> -(c div 2)-1",
    "poly": "polyOps (PappusPolynomial.lean): Basis 256, Ziffer = Polynom über GF(2), Bit i = Koeffizient von t^i",
    "bin": "polyOps [1] (PappusPolynomial.lean) mit t = 0: Basis 256, Ziffer 0 oder 1",
    "gf3": "gf3Ops (PappusCheck.lean): Basis 3, Ziffer = Element von GF(3)",
    "int5": "intOps (PappusHopcroftKerr.lean): Basis 5, Ziffern 0,1,2,3,4 -> 0,1,2,-2,-1",
}

LEAN_SCALE = {
    "q": "Sound mit d = {d} (dyadic_sound, dyadic13_sound bzw. q25_sound)",
    "poly": "poly_sound mit d = {d}",
    "bin": "poly_sound (0 : K) [1], d = 1",
    "gf3": "three_cast_sound, d = 1",
    "int5": "int_sound, d = 1",
}


def extract(path, ident):
    text = open(path, encoding="utf-8").read()
    m = re.search(r"def " + re.escape(ident) + r" : List Term := \[(.*?)\]", text, re.S)
    if not m:
        raise ValueError("list %s not found in %s" % (ident, path))
    return [tuple(int(x) for x in t)
            for t in re.findall(r"\((\d+),\s*(\d+),\s*(\d+)\)", m.group(1))]


def decode_block(spec, root):
    name, fname, ident, m, rank, ring, kind, scale = spec
    path = os.path.join(root, "lean", "YangBounds", fname)
    terms = extract(path, ident)
    if len(terms) != rank:
        raise ValueError("%s: %d terms, expected %d" % (ident, len(terms), rank))
    base = {"q": 256, "poly": 256, "bin": 256, "gf3": 3, "int5": 5}[kind]
    rest_nonzero = 0
    if kind == "poly":
        dpoly = coeffs_to_poly(scale)
        scale_str = pstr(dpoly)
    else:
        scale_str = str(scale)

    def conv_in(c):
        if kind == "q":
            return str(read_q(c))
        if kind == "int5":
            return str(read_int5(c))
        if kind == "gf3":
            return str(c)
        if kind == "bin":
            if c > 1:
                raise ValueError("%s: non-constant digit %d" % (ident, c))
            return str(c)
        return pstr(c)  # poly

    def conv_out(c):
        if kind == "q":
            return str(Fraction(read_q(c), scale))
        if kind == "poly":
            return ratfunc_str(c, dpoly)
        return conv_in(c)

    summanden = []
    for (xu, xv, xw) in terms:
        du, ru = digits(xu, base, 6)
        dv, rv = digits(xv, base, 2 * m)
        dw, rw = digits(xw, base, 3 * m)
        rest_nonzero += (ru != 0) + (rv != 0) + (rw != 0)
        u = [[conv_in(du[i * 2 + j]) for j in range(2)] for i in range(3)]
        v = [[conv_in(dv[k * m + l]) for l in range(m)] for k in range(2)]
        w = [[conv_out(dw[p * m + q]) for q in range(m)] for p in range(3)]
        summanden.append({"u": u, "v": v, "w": w})
    data = {
        "hinweis": HINWEIS,
        "format": [3, 2, m],
        "rang": rank,
        "ring": ring,
        "gueltig_fuer": GUELTIG[ring],
        "konvention": ("A (3x2) * B (2x%d) = Summe über die Summanden von "
                       "<u,A> * <v,B> * w, mit <u,A> = Summe_ij u[i][j] A[i][j]; "
                       "u ist 3x2, v ist 2x%d, w ist 3x%d (Lage des Ergebnisses), "
                       "alle Matrizen zeilenweise" % (m, m, m)),
        "quelle": {
            "datei": "lean/YangBounds/" + fname,
            "bezeichner": "MatMulRank.Pappus." + ident,
            "kodierung": KODIERUNG[kind],
            "skala": scale_str,
            "skala_herkunft": LEAN_SCALE[kind].format(d=scale_str),
            "umrechnung": "u, v = gelesene Ziffern; w = gelesene Ziffer / Skala "
                          "(wie coeff in MatMulRank.Pappus.algorithm)",
        },
        "summanden": summanden,
    }
    return data, rest_nonzero


def dump(data, path):
    """JSON with the note on the first line and one summand per line."""
    head = {k: v for k, v in data.items() if k not in ("hinweis", "summanden")}
    lines = ['{"hinweis": ' + json.dumps(data["hinweis"], ensure_ascii=False) + ","]
    for k, v in head.items():
        lines.append(" " + json.dumps(k) + ": " + json.dumps(v, ensure_ascii=False) + ",")
    lines.append(' "summanden": [')
    s = data["summanden"]
    for i, t in enumerate(s):
        lines.append("  " + json.dumps(t, ensure_ascii=False, separators=(",", ":"))
                     + ("," if i + 1 < len(s) else ""))
    lines.append(" ]")
    lines.append("}")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def transpose(M):
    return [list(r) for r in zip(*M)]


def dump_leaps_yaml(data, path):
    n, k, m = data["format"]
    lines = []
    for t in data["summanden"]:
        u, v, w = transpose(t["u"]), t["w"], transpose(t["v"])  # 2x3, 3xm, mx2
        lines.append(" ; ".join(" ".join(x for r in M for x in r) for M in (u, v, w)))
    q = data["quelle"]
    text = [
        "# " + HINWEIS,
        "# Nicht eingereicht. Zeugenformat von Leaps in Bounds (certificates/README.md,",
        "# Abschnitt matmul-rank-{n}-{m}-{p}); submitted_by und date sind Platzhalter.",
        "# Herkunft: %s, %s, Ring %s." % (q["datei"], q["bezeichner"], data["ring"]),
        "# Umrechnung von <3,2,%d> (u 3x2, v 2x%d, w 3x%d wie in der JSON-Datei) auf"
        % (m, m, m),
        "# <2,3,%d>: (u, v, w) -> (u^T, w, v^T); u^T ist 2x3, w ist 3x%d, v^T ist %dx2."
        % (m, m, m),
        "constant: matmul-rank-2-3-%d" % m,
        "bound: upper",
        "value: %d" % data["rang"],
        "kind: witness",
        "witness:",
        "  format: matmul",
        "  data: |",
    ] + ["    " + l for l in lines] + [
        "submitted_by: '<github-username>'",
        "date: '<yyyy-mm-dd>'",
        "notes: 'Decoded from %s (%s). Rank-one terms of <3,2,%d> mapped to <2,3,%d> by "
        "(u, v, w) -> (u^T, w, v^T). Provenance of the construction to be stated before "
        "any submission.'" % (q["datei"], q["bezeichner"], m, m),
    ]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(text) + "\n")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "..", "..")
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, "bausteine")
    yout = sys.argv[3] if len(sys.argv) > 3 else os.path.join(here, "leaps-yaml")
    os.makedirs(out, exist_ok=True)
    os.makedirs(yout, exist_ok=True)
    for spec in BLOCKS:
        data, rest = decode_block(spec, root)
        path = os.path.join(out, spec[0] + ".json")
        dump(data, path)
        if spec[5] in ("Z", "Z[1/2]", "Z[1/6]"):
            dump_leaps_yaml(data, os.path.join(
                yout, "matmul-rank-2-3-%d-upper-%d.yml" % (spec[3], spec[4])))
        print("%-32s %-24s r=%3d  Ziffern über der Matrixgröße: %d"
              % (spec[0], spec[2], spec[4], rest))


if __name__ == "__main__":
    main()
