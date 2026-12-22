#!/usr/bin/env python3
"""Second, independent checker for order S18-03 (stage 18).

Checks, with exact integer arithmetic only (no floating point):
  1. SHA-256 of the three input files;
  2. all coefficients are integers, and their range;
  3. the JSON procedure verfahren/3x2x6-r30-hk71.json as <3,2,6> with 30 products
     (all Brent equations over Z, rank == number of products);
  4. the Lean tables u, v, w of Upper3x2x6.lean (lines 50..151) as data:
     polynomial identity sum_r w r i l * a_r * b_r == (A*B) i l over Z,
     and comparison with the JSON products;
  5. the <3,2,9> procedure with 45 products built as described in
     Upper3x2x9.lean (lines 17..52, 60..108): 30 products on columns 0..5,
     plus the first 15 products restricted to columns 0..2, shifted to
     columns 6..8; all Brent equations over Z; separately the 15-product
     block as <3,2,3>.

Usage (from the repository root, Lean files taken from a git revision):
    python3 pruefer/zweitpruefung-s18/pruefe.py \
        --rev 8eb2e64a4a8f6723b4b3778af101e0f9463a515d
or with explicit file paths:
    python3 pruefer/zweitpruefung-s18/pruefe.py --json J --lean6 L6 --lean9 L9

Only the Python standard library is used. Exit code 0 iff every check passes.
"""

import argparse
import ast
import hashlib
import itertools
import json
import re
import subprocess
import sys
import time

EXPECTED_SHA = {
    "json": "6c8fb92da3a05092040def6619c09798ee3352b65b6b869c1efe37622dd7ba16",
    "lean6": "1a8764c09690a2e0f71ee4dcc90f2eadf90dc0db3cf0b2ed79bcd3ce60c6717a",
    "lean9": "6cab3f21fc72953abb9a648d64672ed34b200b9b3b7dfc27fa92b7a3d89b96c7",
}
JSON_PATH = "verfahren/3x2x6-r30-hk71.json"
LEAN6_PATH = "lean/YangBounds/Upper3x2x6.lean"
LEAN9_PATH = "lean/YangBounds/Upper3x2x9.lean"

INT_RE = re.compile(r"^-?[0-9]+$")

FAILURES = []


def report(ok, msg):
    print(("  [ok]   " if ok else "  [FAIL] ") + msg)
    if not ok:
        FAILURES.append(msg)
    return ok


# ---------------------------------------------------------------- input

def load_bytes(args):
    out = {}
    if args.rev:
        out["json"] = subprocess.run(["git", "show", "%s:%s" % (args.json_rev, JSON_PATH)],
                                     check=True, capture_output=True).stdout
        out["lean6"] = subprocess.run(["git", "show", "%s:%s" % (args.rev, LEAN6_PATH)],
                                      check=True, capture_output=True).stdout
        out["lean9"] = subprocess.run(["git", "show", "%s:%s" % (args.rev, LEAN9_PATH)],
                                      check=True, capture_output=True).stdout
    else:
        for key, path in (("json", args.json), ("lean6", args.lean6), ("lean9", args.lean9)):
            with open(path, "rb") as fh:
                out[key] = fh.read()
    return out


def lines(data, first, last):
    """Lines first..last (1-based, inclusive) of a UTF-8 text."""
    return data.decode("utf-8").split("\n")[first - 1:last]


# ---------------------------------------------------------------- parsing

def parse_json_procedure(data):
    doc = json.loads(data.decode("utf-8"))
    raw = []
    nonint = []
    for r, prod in enumerate(doc["products"]):
        entry = {}
        for key in ("u", "v", "w"):
            mat = []
            for row in prod[key]:
                newrow = []
                for x in row:
                    s = x if isinstance(x, str) else repr(x)
                    if isinstance(x, bool) or not (isinstance(x, int) or
                                                   (isinstance(x, str) and INT_RE.match(x))):
                        nonint.append((r + 1, key, s))
                        newrow.append(None)
                    else:
                        newrow.append(int(x))
                mat.append(newrow)
            entry[key] = mat
        raw.append(entry)
    return doc, raw, nonint


def parse_lean_table(block_lines, name, expected_shape):
    """Parse `def NAME : ... := ![ ... ]` from the given lines into nested int lists."""
    text = "\n".join(block_lines)
    m = re.search(r"def %s\s*:[^\n]*:=\s*\n" % re.escape(name), text)
    if not m:
        raise ValueError("definition of %s not found" % name)
    rest = text[m.end():]
    body_lines = []
    comments = []
    depth = 0
    started = False
    for ln in rest.split("\n"):
        code, _, comment = ln.partition("--")
        body_lines.append(code)
        if comment.strip():
            comments.append(comment.strip())
        depth += code.count("[") - code.count("]")
        if "[" in code:
            started = True
        if started and depth == 0:
            break
    body = "\n".join(body_lines).replace("![", "[")
    if re.search(r"[^\[\]\s,0-9\-]", body):
        raise ValueError("unexpected characters in table %s" % name)
    value = ast.literal_eval(body.strip())
    # shape check
    def shape(x):
        return (len(x),) + shape(x[0]) if isinstance(x, list) else ()
    def all_int(x):
        return all(all_int(y) for y in x) if isinstance(x, list) else type(x) is int
    sh = shape(value)
    if sh != expected_shape:
        raise ValueError("table %s has shape %s, expected %s" % (name, sh, expected_shape))
    def rect(x, s):
        if not s:
            return type(x) is int
        return isinstance(x, list) and len(x) == s[0] and all(rect(y, s[1:]) for y in x)
    if not rect(value, expected_shape) or not all_int(value):
        raise ValueError("table %s is not a rectangular integer array" % name)
    return value, comments


def flat(x):
    if isinstance(x, list):
        for y in x:
            yield from flat(y)
    else:
        yield x


# ---------------------------------------------------------------- checks

def brent(products, n, k, m):
    """All Brent equations for <n,k,m>, reading a_r = sum u[i][j] A[i][j],
    b_r = sum v[p][q] B[p][q], C[s][t] += w[s][t] a_r b_r.
    Equation (i,j,p,q,s,t): sum_r u[i][j] v[p][q] w[s][t] = [i==s][j==p][q==t].
    Returns (number of equations, list of violated equations)."""
    bad = []
    count = 0
    for i, j, p, q, s, t in itertools.product(range(n), range(k), range(k), range(m),
                                              range(n), range(m)):
        count += 1
        lhs = 0
        for pr in products:
            a = pr["u"][i][j]
            if a == 0:
                continue
            b = pr["v"][p][q]
            if b == 0:
                continue
            lhs += a * b * pr["w"][s][t]
        rhs = 1 if (i == s and j == p and q == t) else 0
        if lhs != rhs:
            bad.append(((i, j, p, q, s, t), lhs, rhs))
    return count, bad


def polynomial_identity(products, n, k, m):
    """Expand sum_r w[i][l] * a_r * b_r symbolically as a polynomial in the
    entries A[i][j], B[j][l] (dict monomial -> integer coefficient) and compare
    with (A*B)[i][l] = sum_j A[i][j] B[j][l]. This is done independently of
    `brent` (monomial expansion instead of tensor slices).
    Returns (number of compared coefficients, list of mismatches)."""
    mism = []
    compared = 0
    for i in range(n):
        for l in range(m):
            poly = {}
            for pr in products:
                c = pr["w"][i][l]
                if c == 0:
                    continue
                aform = [((ii, jj), pr["u"][ii][jj]) for ii in range(n) for jj in range(k)
                         if pr["u"][ii][jj] != 0]
                bform = [((jj, ll), pr["v"][jj][ll]) for jj in range(k) for ll in range(m)
                         if pr["v"][jj][ll] != 0]
                for (ax, ac) in aform:
                    for (bx, bc) in bform:
                        key = (ax, bx)
                        poly[key] = poly.get(key, 0) + c * ac * bc
            target = {((i, j), (j, l)): 1 for j in range(k)}
            # all n*k * k*m possible monomials A_xy B_zw
            for ax in itertools.product(range(n), range(k)):
                for bx in itertools.product(range(k), range(m)):
                    compared += 1
                    got = poly.get((ax, bx), 0)
                    want = target.get((ax, bx), 0)
                    if got != want:
                        mism.append(((i, l), ax, bx, got, want))
    return compared, mism


def coeff_range(values):
    vals = list(values)
    return min(vals), max(vals), sorted(set(vals))


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rev", help="git revision for the two Lean files (read via git show)")
    ap.add_argument("--json-rev", default="origin/main",
                    help="git revision for the JSON file when --rev is used (default origin/main)")
    ap.add_argument("--json", default=JSON_PATH)
    ap.add_argument("--lean6", default=LEAN6_PATH)
    ap.add_argument("--lean9", default=LEAN9_PATH)
    args = ap.parse_args()

    t0 = time.perf_counter()
    data = load_bytes(args)

    # 1. SHA-256 -----------------------------------------------------------
    print("1. SHA-256")
    sha_ok = True
    for key, label in (("json", JSON_PATH), ("lean6", LEAN6_PATH), ("lean9", LEAN9_PATH)):
        h = hashlib.sha256(data[key]).hexdigest()
        sha_ok &= report(h == EXPECTED_SHA[key], "%s  %s" % (h, label))
    if not sha_ok:
        print("SHA-256 mismatch: no further checks are run.")
        return 2

    # 2. number range ------------------------------------------------------
    print("2. Number range")
    doc, jprod, nonint = parse_json_procedure(data["json"])
    report(not nonint, "JSON: all coefficients are integer strings (non-integer: %d)" % len(nonint))
    if nonint:
        return 1
    shape_ok = all(len(p["u"]) == 3 and all(len(r) == 2 for r in p["u"]) and
                   len(p["v"]) == 2 and all(len(r) == 6 for r in p["v"]) and
                   len(p["w"]) == 3 and all(len(r) == 6 for r in p["w"]) for p in jprod)
    report(shape_ok, "JSON: every product has u 3x2, v 2x6, w 3x6")
    lo, hi, vals = coeff_range(x for p in jprod for key in "uvw" for x in flat(p[key]))
    print("       JSON coefficient range: min %d, max %d, values %s" % (lo, hi, vals))

    l6 = lines(data["lean6"], 50, 151)
    tables = {}
    for name, shp in (("u", (30, 3, 2)), ("v", (30, 2, 6)), ("w", (30, 3, 6))):
        val, comments = parse_lean_table(l6, name, shp)
        tables[name] = val
        numbering = [c for c in comments if c.startswith("product")]
        report(numbering == ["product %d" % (r + 1) for r in range(30)],
               "Lean table %s: shape %s, integer entries, rows commented product 1..30" % (name, shp))
    lo6, hi6, vals6 = coeff_range(x for t in tables.values() for x in flat(t))
    print("       Lean coefficient range: min %d, max %d, values %s" % (lo6, hi6, vals6))
    doc_u = any("a_r = ∑ u r i j * A i j" in s for s in l6)
    doc_v = any("b_r = ∑ v r j l * B j l" in s for s in l6)
    doc_w = any("C i l += w r i l * a_r * b_r" in s and "not transposed" in s for s in l6)
    report(doc_u and doc_v and doc_w,
           "Lean doc comments state a_r = sum u r i j A i j, b_r = sum v r j l B j l, "
           "C i l += w r i l a_r b_r (not transposed)")

    # 3. <3,2,6> from JSON -----------------------------------------------
    print("3. JSON procedure as <3,2,6>")
    report((doc["n"], doc["k"], doc["m"]) == (3, 2, 6), "n, k, m = %s, %s, %s" % (doc["n"], doc["k"], doc["m"]))
    report(doc["rank"] == len(jprod) == 30,
           "rank = %s, number of products = %d" % (doc["rank"], len(jprod)))
    n_eq, bad = brent(jprod, 3, 2, 6)
    report(not bad, "Brent equations over Z: %d checked, %d violated" % (n_eq, len(bad)))
    for b in bad[:10]:
        print("         violated:", b)

    # 4. Lean tables -------------------------------------------------------
    print("4. Lean tables u, v, w (Upper3x2x6.lean, lines 50..151)")
    lprod = [{"u": tables["u"][r], "v": tables["v"][r], "w": tables["w"][r]} for r in range(30)]
    n_coef, mism = polynomial_identity(lprod, 3, 2, 6)
    report(not mism, "polynomial identity C = A*B over Z: %d monomial coefficients "
                     "(18 entries x 72 monomials) compared, %d mismatches" % (n_coef, len(mism)))
    for x in mism[:10]:
        print("         mismatch:", x)
    n_eq4, bad4 = brent(lprod, 3, 2, 6)
    report(not bad4, "Brent equations over Z (cross-check): %d checked, %d violated" % (n_eq4, len(bad4)))
    same_order = all(lprod[r] == jprod[r] for r in range(30))
    report(same_order, "Lean product r equals JSON product r for r = 1..30 (same order, same coefficients)")
    if not same_order:
        key = lambda p: json.dumps(p, sort_keys=True)
        report(sorted(map(key, lprod)) == sorted(map(key, jprod)),
               "same multiset of products up to order")

    # 5. <3,2,9> -----------------------------------------------------------
    print("5. <3,2,9> with 45 products (Upper3x2x9.lean, lines 17..52 and 60..108)")
    l9a = "\n".join(lines(data["lean9"], 17, 52))
    l9b = "\n".join(lines(data["lean9"], 60, 108))
    markers = [
        (l9a, "toFun B := Matrix.of fun i j => B i (f j)"),
        (l9a, "alpha := Fin.addCases L.alpha R.alpha"),
        (l9a, "(fun r => (L.beta r).comp (restrictColumns (Fin.castAdd m₂)))"),
        (l9a, "(fun r => (R.beta r).comp (restrictColumns (Fin.natAdd m₁)))"),
        (l9a, "(fun r => Matrix.of fun i => Fin.addCases (L.coeff r i) (fun _ => 0))"),
        (l9a, "(fun r => Matrix.of fun i => Fin.addCases (fun _ => 0) (R.coeff r i))"),
        (l9b, "private def u₃ (r : Fin 15) := Upper3x2x6.u (Fin.castAdd 15 r)"),
        (l9b, "Upper3x2x6.v (Fin.castAdd 15 r) j (Fin.castAdd 3 t)"),
        (l9b, "Upper3x2x6.w (Fin.castAdd 15 r) i (Fin.castAdd 3 t)"),
        (l9b, "alpha r := intForm (u₃ r)"),
        (l9b, "beta r := intForm (v₃ r)"),
        (l9b, "coeff r := Matrix.of fun s t => (w₃ r s t : K)"),
        (l9b, "(Upper3x2x6.algorithm K).appendColumns (algorithmThree K)"),
    ]
    missing = [s for (blk, s) in markers if s not in blk]
    report(not missing, "construction lines in Upper3x2x9.lean match the reading used here "
                        "(%d of %d marker lines found)" % (len(markers) - len(missing), len(markers)))
    for s in missing:
        print("         missing:", s)

    # 15-product block: products 1..15, columns 0..2 of v and w
    block = [{"u": [row[:] for row in tables["u"][r]],
              "v": [row[0:3] for row in tables["v"][r]],
              "w": [row[0:3] for row in tables["w"][r]]} for r in range(15)]
    n_eq3, bad3 = brent(block, 3, 2, 3)
    report(not bad3, "block of 15 as <3,2,3>, Brent equations over Z: %d checked, %d violated"
           % (n_eq3, len(bad3)))
    n_c3, mism3 = polynomial_identity(block, 3, 2, 3)
    report(not mism3, "block of 15 as <3,2,3>, polynomial identity: %d coefficients, %d mismatches"
           % (n_c3, len(mism3)))
    # Note: columns 3..5 of v and w for products 1..15 are dropped by the restriction.
    # Record whether they are zero (informational, the Lean construction does not need it).
    dropped = [x for r in range(15) for key in ("v", "w") for row in tables[key][r] for x in row[3:6]]
    print("       info: products 1..15 have only zeros in columns 3..5 of v and w: %s"
          % all(x == 0 for x in dropped))

    # appendColumns(L = 6-column algorithm, R = 3-column block), m1 = 6, m2 = 3
    full = []
    for r in range(30):     # left part: B restricted to columns 0..5, C columns 0..5, zero on 6..8
        full.append({"u": tables["u"][r],
                     "v": [row + [0, 0, 0] for row in tables["v"][r]],
                     "w": [row + [0, 0, 0] for row in tables["w"][r]]})
    for r in range(15):     # right part: B columns 6..8, C columns 6..8, zero on 0..5
        full.append({"u": block[r]["u"],
                     "v": [[0] * 6 + row for row in block[r]["v"]],
                     "w": [[0] * 6 + row for row in block[r]["w"]]})
    report(len(full) == 45, "number of products: %d" % len(full))
    n_eq9, bad9 = brent(full, 3, 2, 9)
    report(not bad9, "<3,2,9>, Brent equations over Z: %d checked, %d violated" % (n_eq9, len(bad9)))
    for b in bad9[:10]:
        print("         violated:", b)
    n_c9, mism9 = polynomial_identity(full, 3, 2, 9)
    report(not mism9, "<3,2,9>, polynomial identity: %d coefficients, %d mismatches" % (n_c9, len(mism9)))
    lo9, hi9, vals9 = coeff_range(x for p in full for key in "uvw" for x in flat(p[key]))
    print("       <3,2,9> coefficient range: min %d, max %d, values %s" % (lo9, hi9, vals9))

    dt = time.perf_counter() - t0
    print()
    print("Runtime: %.3f s" % dt)
    if FAILURES:
        print("RESULT: %d check(s) FAILED" % len(FAILURES))
        return 1
    print("RESULT: all checks passed. All coefficients are integers, so the identities hold "
          "over Z and hence over every commutative ring, in particular every field.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
