# Außerhalb der Stufen, ungeprüft, kein Status.
"""Build the catalogue files of the B-043 report package from ../bausteine/.

Writes, next to this script:

  leaps/matmul-rank-2-3-{m}-upper-{r}.yml   for m = 13 .. 32, r = 5m - floor(2m/25):
      witness certificates in the format of Leaps in Bounds (certificates/README.md,
      family matmul-rank).
  schemes/2x3x{m}_m{r}_Q.json               for m = 13 .. 32, r = 5m - floor(2m/25):
      dense-rows layout of solven-eu/matmulcatalog (CONTRIBUTING.md), C
      column-major; also meant as the attachment for the Lille catalogue.
  schemes/matmulcatalog-index.json          index file (spec matmulcatalog-index/1).
  lille/2x3x{m}_tensor.mpl                  for m = 13 .. 32: the same decompositions in the
      Maple layout of the Lille catalogue (Tensor:=TriadSet([Triad([U, V, W]), ...]) with
      A.B = sum trace(U^T A) trace(V^T B) W^T), including its closing check line.

Every decomposition is checked here with exact rational arithmetic in the
convention of the file it is written to, before it is written.

Conversion. A building block in ../bausteine/ is a decomposition of <3,2,m>:
A (3x2) * B (2xm) = sum_t <U_t, A> <V_t, B> W_t. For <2,3,m> (A' 2x3, B' 3xm)
the terms (u, v, w) = (U^T, W, V^T) satisfy the Leaps convention
sum_t u_t[i][j] v_t[j'][k] w_t[k'][i'] = [j=j'][k=k'][i=i'] (see ../bericht.md).
In the matmulcatalog layout the product t is (sum u_t[i][j] A'_ij) *
(sum v_t[j][k] B'_jk) and adds w_t[k][i] times itself to C'_ik, stored at
position k*2 + i (column-major).

Composition for m = 13 .. 32 follows upper_bound_floor25 (PappusAsymptotic.lean)
on its branch for fields with 2 != 0 and 3 != 0 (variant f25-z6 of ../baue.py):
blocks of consecutive columns of B, left block first.

Usage: python3 erzeuge.py [--datum YYYY-MM-DD]
       python3 erzeuge.py --lies-mpl FILE   (read a Lille tensor file and check it exactly)
       --datum sets the date field of the Leaps certificates; Leaps wants the UTC day of
       submission there. Without --datum each certificate gets the placeholder line
       "DATUM_EINTRAGEN: JJJJ-MM-TT" instead of a date line, to be replaced in the browser by
       "date: YYYY-MM-DD" on the day of submission (texte/lib-anleitung-browser.md). A file
       that still has the placeholder has no date field, so the Leaps loader rejects it
       ("missing fields ['date']") instead of taking a wrong date.
       Also writes leaps-hochladen.zip with the 20 certificates, for the browser upload.
Standard library only.
"""

import hashlib
import json
import os
import re
import sys
import zipfile
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
PARENT = os.path.dirname(HERE)
sys.path.insert(0, PARENT)
import baue  # noqa: E402  (recipes and block loader of the export)

REPO = "https://github.com/Justus42/matmul-rank-n2m"
COMMIT = "0599b77ac64d9c50a2ed6e82860221038c405ffc"
PALOMAR = "PALOMAR-2026-12-16-000056"
DATE_PLACEHOLDER = "DATUM_EINTRAGEN: JJJJ-MM-TT"
PALOMAR_URL = "https://palomar-registry.org/entry.html?id=%s&version=1" % PALOMAR

# Wording taken from lean/palomarPappus/formalization.yaml (project.description).
PROVENANCE = (
    "The research and the formalization were carried out by AI systems, coordinated by "
    "Justus Jeserigk; no human wrote or reviewed the mathematical arguments or the Lean proofs. "
    "ChatGPT, Codex and GPT Astra (OpenAI) produced the coefficient certificates."
)

LEAN_SOURCE = {
    13: ("lean/YangBounds/PappusData13.lean", "MatMulRank.Pappus.q13", "MatMulRank.ranks_13_to_15"),
    14: ("lean/YangBounds/PappusData14.lean", "MatMulRank.Pappus.q14", "MatMulRank.ranks_13_to_15"),
    15: ("lean/YangBounds/PappusDyadic.lean", "MatMulRank.Pappus.q15", "MatMulRank.ranks_13_to_15"),
    16: ("lean/YangBounds/PappusDyadic.lean", "MatMulRank.Pappus.q16", "MatMulRank.rank_16"),
    25: ("lean/YangBounds/PappusData25Q.lean", "MatMulRank.Pappus.q25", "MatMulRank.rank_25_bounds"),
}

# ---------------------------------------------------------------------------------


def frac(s):
    return Fraction(s)


def to_2_3_m(term):
    """(U 3x2, V 2xm, W 3xm) of <3,2,m> -> (u 2x3, v 3xm, w mx2) of <2,3,m>."""
    U, V, W = term["u"], term["v"], term["w"]
    m = len(V[0])
    u = [[frac(U[j][i]) for j in range(3)] for i in range(2)]
    v = [[frac(W[j][k]) for k in range(m)] for j in range(3)]
    w = [[frac(V[i][k]) for i in range(2)] for k in range(m)]
    return u, v, w


def compose(names):
    """Place the blocks side by side along the columns of B (left block first)."""
    terms = []
    offset = 0
    widths = []
    for name in names:
        data = baue.block(name)
        a = data["format"][2]
        widths.append(a)
        for t in data["summanden"]:
            u, v, w = to_2_3_m(t)
            terms.append((u, v, w, offset, a))
        offset += a
    m = offset
    out = []
    for u, v, w, off, a in terms:
        V = [[Fraction(0)] * m for _ in range(3)]
        Wm = [[Fraction(0)] * 2 for _ in range(m)]
        for j in range(3):
            for k in range(a):
                V[j][off + k] = v[j][k]
        for k in range(a):
            for i in range(2):
                Wm[off + k][i] = w[k][i]
        out.append((u, V, Wm))
    return m, out, widths


def check_leaps(terms, n, mm, p):
    """sum_t u[i][j] v[j'][k] w[k'][i'] = [j=j'][k=k'][i=i'], exactly."""
    total = {}
    for u, v, w in terms:
        nu = [(i, j, x) for i in range(n) for j in range(mm) if (x := u[i][j])]
        nv = [(j, k, y) for j in range(mm) for k in range(p) if (y := v[j][k])]
        nw = [(k, i, z) for k in range(p) for i in range(n) if (z := w[k][i])]
        for i, j, x in nu:
            for j2, k, y in nv:
                xy = x * y
                for k2, i2, z in nw:
                    key = (i, j, j2, k, k2, i2)
                    total[key] = total.get(key, 0) + xy * z
    bad = 0
    for i in range(n):
        for j in range(mm):
            for k in range(p):
                if total.pop((i, j, j, k, k, i), 0) != 1:
                    bad += 1
    bad += sum(1 for x in total.values() if x != 0)
    return bad


def check_mmc(rows_u, rows_v, rows_w, n, mm, p):
    """Evaluate the dense-rows scheme as matmulcatalog reads it, symbolically:
    coefficient of A_x B_y in C_z must be [x = (i,j), y = (j,k), z = (i,k)]."""
    total = {}
    for u, v, w in zip(rows_u, rows_v, rows_w):
        nu = [(x, c) for x, c in enumerate(u) if c]
        nv = [(y, c) for y, c in enumerate(v) if c]
        nw = [(z, c) for z, c in enumerate(w) if c]
        for x, a in nu:
            for y, b in nv:
                ab = a * b
                for z, c in nw:
                    total[(x, y, z)] = total.get((x, y, z), 0) + ab * c
    bad = 0
    for i in range(n):
        for j in range(mm):
            for k in range(p):
                key = (i * mm + j, j * p + k, k * n + i)  # A row-major, B row-major, C column-major
                if total.pop(key, 0) != 1:
                    bad += 1
    bad += sum(1 for x in total.values() if x != 0)
    return bad


def fmt(x):
    return str(x.numerator) if x.denominator == 1 else "%d/%d" % (x.numerator, x.denominator)


def json_coeff(x):
    return x.numerator if x.denominator == 1 else fmt(x)


def ring_of(terms):
    dens = set()
    for t in terms:
        for M in t:
            for row in M:
                for x in row:
                    dens.add(x.denominator)
    if dens == {1}:
        return "Z"
    primes = set()
    for d in dens:
        q = 2
        while d > 1:
            while d % q == 0:
                primes.add(q)
                d //= q
            q += 1
    return "Z[1/%d]" % eval("*".join(str(q) for q in sorted(primes)))


def mat_mpl(M):
    return "Matrix(%d, %d, [%s])" % (len(M), len(M[0]), ",".join(
        "[" + ",".join(fmt(x) for x in row) + "]" for row in M))


def lille_mpl(m, terms):
    n, k = 2, 3
    A = "A:=Matrix(2, 3, [%s]):" % ",".join(
        "[" + ",".join("A_%d_%d" % (i + 1, j + 1) for j in range(k)) + "]" for i in range(n))
    B = "B:=Matrix(3, %d, [%s]):" % (m, ",".join(
        "[" + ",".join("B_%d_%d" % (i + 1, j + 1) for j in range(m)) + "]" for i in range(k)))
    C = "C:=Matrix(%d, 2, [%s]):" % (m, ",".join(
        "[" + ",".join("C_%d_%d" % (i + 1, j + 1) for j in range(n)) + "]" for i in range(m)))
    T = "Tensor:=TriadSet([%s]):" % ", ".join(
        "Triad([%s, %s, %s])" % (mat_mpl(u), mat_mpl(v), mat_mpl(w)) for u, v, w in terms)
    check = ("map(expand,A.B-add(LinearAlgebra:-Trace(LinearAlgebra:-Transpose(op([1,i,1,1],Tensor)).A)"
             "*LinearAlgebra:-Trace(LinearAlgebra:-Transpose(op([1,i,1,2],Tensor)).B)"
             "*LinearAlgebra:-Transpose(op([1,i,1,3],Tensor)),i=1..%d));" % len(terms))
    return "\n".join([A, B, C, T, check]) + "\n"


def parse_mpl(text):
    """Read the Triads of a Lille tensor file: every Matrix(r, c, [[...], ...])
    after "TriadSet(", taken three at a time as (U, V, W). Entries are integers,
    fractions or simple integer expressions such as (-0+1) or 1*1, as they occur
    in the catalogue's files."""
    import ast
    body = text[text.index("TriadSet("):]
    mats = []
    pos = 0
    while True:
        i = body.find("Matrix(", pos)
        if i < 0:
            break
        head_end = body.index("[", i)
        r, c = (int(x) for x in body[i + len("Matrix("):head_end].split(",")[:2])
        depth, j = 0, head_end
        while True:
            if body[j] == "[":
                depth += 1
            elif body[j] == "]":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        inner = body[head_end + 1:j]
        rows = []
        k = 0
        while k < len(inner):
            if inner[k] == "[":
                e = inner.index("]", k)
                rows.append([evaluate(ast.parse(x.strip(), mode="eval").body)
                             for x in inner[k + 1:e].split(",")])
                k = e + 1
            else:
                k += 1
        if len(rows) != r or any(len(row) != c for row in rows):
            raise ValueError("matrix of the wrong size in tensor file")
        mats.append(rows)
        pos = j + 1
    if len(mats) % 3:
        raise ValueError("number of matrices is not a multiple of three")
    return [tuple(mats[t:t + 3]) for t in range(0, len(mats), 3)]


def evaluate(node):
    import ast
    if isinstance(node, ast.Constant) and isinstance(node.value, int):
        return Fraction(node.value)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        x = evaluate(node.operand)
        return -x if isinstance(node.op, ast.USub) else x
    if isinstance(node, ast.BinOp):
        a, b = evaluate(node.left), evaluate(node.right)
        if isinstance(node.op, ast.Add):
            return a + b
        if isinstance(node.op, ast.Sub):
            return a - b
        if isinstance(node.op, ast.Mult):
            return a * b
        if isinstance(node.op, ast.Div):
            return a / b
    raise ValueError("unexpected expression in tensor file")


def lies_mpl(path):
    with open(path, encoding="ascii") as f:
        terms = parse_mpl(f.read())
    u, v, w = terms[0]
    n, mm, p = len(u), len(v), len(v[0])
    bad = check_leaps(terms, n, mm, p)
    print("%s: <%d,%d,%d> terms %d, violated %d" % (path, n, mm, p, len(terms), bad))
    return bad


# ---------------------------------------------------------------------------------


def leaps_yaml(m, r, terms, names, widths, datum):
    ring = ring_of(terms)
    lines = []
    for u, v, w in terms:
        part = [" ".join(fmt(x) for row in M for x in row) for M in (u, v, w)]
        lines.append("    " + " ; ".join(part))
    char = "2 != 0 and 3 != 0" if ring == "Z[1/6]" else "2 != 0"
    if m in LEAN_SOURCE:
        path, ident, theorem = LEAN_SOURCE[m]
        exact = {
            13: "R(<3,2,13>) = 64 over fields with an element other than 0 and 1",
            14: "R(<3,2,14>) = 69 over fields with an element other than 0 and 1",
            15: "R(<3,2,15>) = 74 over fields with an element other than 0 and 1",
            16: "R(<3,2,16>) = 79 over every field",
            25: "122 <= R(<3,2,25>) <= 123 over fields with an element other than 0 and 1",
        }[m]
        how = (
            "The terms are the coefficient certificate %s in %s of %s at commit %s, with each "
            "rank-one term of <3,2,%d> mapped to <2,3,%d> by (u, v, w) -> (u^T, w, v^T). Lean 4 with "
            "Mathlib checks this certificate by kernel computation (decide +kernel) and uses it, for "
            "fields in which %s, in the proof of %s, which states %s."
            % (ident, path, REPO, COMMIT, m, m, char, theorem, exact)
        )
    else:
        parts = []
        for name, a in zip(names, widths):
            if name.startswith("hk"):
                parts.append("%s (<3,2,%d> with %d terms, Hopcroft and Kerr 1971, as formalized in "
                             "lean/YangBounds/PappusHopcroftKerr.lean)" % (name, a, 5 * a))
            else:
                parts.append("%s (<3,2,%d> with %d terms, %s)" % (
                    name, a, len(baue.block(name)["summanden"]), LEAN_SOURCE[a][0]))
        how = (
            "Direct sum along the columns of B (left block first) of the decompositions %s, all from "
            "%s at commit %s, each rank-one term of <3,2,%d> mapped to <2,3,%d> by (u, v, w) -> "
            "(u^T, w, v^T). This is the construction in the Lean proof of MatMulRank.upper_floor25, "
            "which states R(<3,2,m>) <= 5m - floor(2m/25) for every m >= 3 over fields with an "
            "element other than 0 and 1; the blocks are checked in Lean by kernel computation, the "
            "assembled table only by this certificate's checker."
            % ("; ".join(parts), REPO, COMMIT, m, m)
        )
    notes = (
        "Coefficients in %s. %s Registered on Palomar as %s v1 (%s). %s"
        % (ring, how, PALOMAR, PALOMAR_URL, PROVENANCE)
    )
    text = (
        "constant: matmul-rank-2-3-%d\n"
        "bound: upper\n"
        "value: %d\n"
        "kind: witness\n"
        "witness:\n"
        "  format: matmul\n"
        "  data: |\n"
        "%s\n"
        "submitted_by: Justus42\n"
        "%s\n"
        "notes: >-\n"
        "%s\n"
    ) % (m, r, "\n".join(lines), DATE_PLACEHOLDER if datum is None else "date: " + datum,
         wrap(notes, "  "))
    return text


def wrap(text, indent, width=100):
    out, line = [], indent
    for word in text.split():
        if len(line) + len(word) + 1 > width and line.strip():
            out.append(line.rstrip())
            line = indent
        line += word + " "
    out.append(line.rstrip())
    return "\n".join(out)


def main():
    if "--lies-mpl" in sys.argv:
        sys.exit(1 if lies_mpl(sys.argv[sys.argv.index("--lies-mpl") + 1]) else 0)
    datum = None
    if "--datum" in sys.argv:
        datum = sys.argv[sys.argv.index("--datum") + 1]
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", datum), datum

    os.makedirs(os.path.join(HERE, "leaps"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "schemes"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "lille"), exist_ok=True)

    print("== <2,3,m>, m = 13 .. 32: Leaps certificate, matmulcatalog scheme, Lille tensor file")
    print("   (exact checks: Leaps convention / as matmulcatalog reads it / Lille file read back)")
    index = {
        "spec": "matmulcatalog-index/1",
        "name": "Bilinear algorithms below 5m products for <2,3,m> (B-043 of matmul-rank-n2m)",
        "authors": ["Justus Jeserigk <https://orcid.org/0000-0002-4796-075X>"],
        "licence": "Apache-2.0",
        "citation": "Justus Jeserigk (coordinator; research and formalization by AI systems), "
                    "matmul-rank-n2m, %s v1, %s, commit %s" % (PALOMAR, REPO, COMMIT),
        "layout": "dense-rows",
        "c_order": "column-major",
        "schemes": [],
    }
    leaps_names = []
    for m in range(13, 33):
        names = baue.floor25(m, baue.DYADIC)
        mm, terms, widths = compose(names)
        assert mm == m
        r = len(terms)
        bound = 5 * m - (2 * m) // 25
        assert r == bound, (m, r, bound)
        bad_l = check_leaps(terms, 2, 3, m)
        rows_u = [[x for row in u for x in row] for u, _, _ in terms]
        rows_v = [[x for row in v for x in row] for _, v, _ in terms]
        # C'_ik at k*2 + i gets w[k][i]
        rows_w = [[w[k][i] for k in range(m) for i in range(2)] for _, _, w in terms]
        bad_m = check_mmc(rows_u, rows_v, rows_w, 2, 3, m)
        assert bad_l == 0 and bad_m == 0, (m, bad_l, bad_m)
        ring = ring_of(terms)
        doc = {
            "n": [2, 3, m],
            "m": r,
            "ring": ring,
            "c_order": "column-major",
            "construction": "+".join(names) + " (column blocks of widths %s)" % ",".join(map(str, widths)),
            "source": "%s, %s at commit %s" % (PALOMAR, REPO, COMMIT),
            "u": [[json_coeff(x) for x in row] for row in rows_u],
            "v": [[json_coeff(x) for x in row] for row in rows_v],
            "w": [[json_coeff(x) for x in row] for row in rows_w],
        }
        lname = "matmul-rank-2-3-%d-upper-%d.yml" % (m, r)
        leaps_names.append(lname)
        with open(os.path.join(HERE, "leaps", lname), "w", encoding="ascii", newline="\n") as f:
            f.write(leaps_yaml(m, r, terms, names, widths, datum))
        name = "2x3x%d_m%d_Q.json" % (m, r)
        body = json.dumps(doc, separators=(",", ":")) + "\n"
        with open(os.path.join(HERE, "schemes", name), "w", encoding="ascii", newline="\n") as f:
            f.write(body)
        index["schemes"].append({
            "path": "erkundung/katalog-export/meldung-b043/schemes/" + name,
            "format": [2, 3, m],
            "rank": r,
            "class": "Q",
            "sha256": hashlib.sha256(body.encode("ascii")).hexdigest(),
            "construction": "column blocks " + "+".join(names),
            "claim": "new",
            "note": "ring %s; blocks from the Lean certificates of %s" % (ring, PALOMAR),
        })
        mpl = lille_mpl(m, terms)
        back = parse_mpl(mpl)
        bad_p = check_leaps(back, 2, 3, m)
        assert len(back) == r and bad_p == 0, (m, len(back), bad_p)
        with open(os.path.join(HERE, "lille", "2x3x%d_tensor.mpl" % m), "w", encoding="ascii", newline="\n") as f:
            f.write(mpl)
        print("  %-22s rank %3d = 5m - floor(2m/25)  ring %-7s  blocks %-28s violated %d / %d / %d"
              % (name, r, ring, "+".join(names), bad_l, bad_m, bad_p))
    with open(os.path.join(HERE, "schemes", "matmulcatalog-index.json"), "w", encoding="ascii", newline="\n") as f:
        json.dump(index, f, indent=1)
        f.write("\n")
    # Zip of the 20 certificates for the browser upload; fixed timestamps, so the bytes
    # depend only on the files.
    with zipfile.ZipFile(os.path.join(HERE, "leaps-hochladen.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for lname in sorted(leaps_names, key=lambda s: int(s.split("-")[3])):
            info = zipfile.ZipInfo(lname, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            with open(os.path.join(HERE, "leaps", lname), "rb") as f:
                z.writestr(info, f.read())
    print("leaps-hochladen.zip: %d certificates, date %s"
          % (len(leaps_names), "placeholder" if datum is None else datum))
    print("all OK")


if __name__ == "__main__":
    main()
