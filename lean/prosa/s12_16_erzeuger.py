#!/usr/bin/env python3
"""S12-16: coefficient tables for lean/YangBounds/Upper3x2x8.lean from verfahren/3x2x8-r40-hk71.json.

Usage (from the repository root):

    python3 lean/prosa/s12_16_erzeuger.py tables   # print the three Lean definitions u, v, w
    python3 lean/prosa/s12_16_erzeuger.py check    # compare the tables in the Lean file with the JSON

`tables` reads the JSON file, checks its SHA-256 and prints the definitions `u`, `v`, `w`
in the layout used in the Lean file. `check` reads the Lean file back, parses the three tables
independently of the printer (every integer between `def u` and `def v`, and so on) and
compares them entry by entry with the JSON file; it also recomputes the tensor identity
over the integers with exact arithmetic. Standard library only. Exit code 0 on success, 1 otherwise.
"""

import hashlib
import json
import re
import sys
from fractions import Fraction

JSON_PATH = "verfahren/3x2x8-r40-hk71.json"
LEAN_PATH = "lean/YangBounds/Upper3x2x8.lean"
SHA256 = "ec9d78c303279d7e92496731f901c6c82985147d8c81ebe77c51d77572d35770"
N, K, M, R = 3, 2, 8, 40


def load():
    raw = open(JSON_PATH, "rb").read()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != SHA256:
        sys.exit(f"SHA-256 mismatch: {digest}")
    d = json.loads(raw)
    assert (d["n"], d["k"], d["m"], d["rank"], d["ring"]) == (N, K, M, R, "Z")
    assert len(d["products"]) == R

    def conv(mat, rows, cols):
        assert len(mat) == rows and all(len(row) == cols for row in mat)
        out = []
        for row in mat:
            r = []
            for x in row:
                f = Fraction(x)
                assert f.denominator == 1, x
                r.append(int(f))
            out.append(r)
        return out

    u = [conv(p["u"], N, K) for p in d["products"]]
    v = [conv(p["v"], K, M) for p in d["products"]]
    w = [conv(p["w"], N, M) for p in d["products"]]
    return u, v, w


def lean_table(name, doc, tab, a, b):
    lines = [f"/-- {doc} -/", f"def {name} : Fin {R} → Fin {a} → Fin {b} → ℤ :=", "  !["]
    for r, mat in enumerate(tab):
        body = ", ".join("![" + ", ".join(str(x) for x in row) + "]" for row in mat)
        end = "]]" if r == R - 1 else "],"
        lines.append(f"    ![{body}{end}  -- product {r + 1}")
    return "\n".join(lines)


def tables():
    u, v, w = load()
    print(lean_table("u", f"Coefficients `u` of the {R} products: `a_r = ∑ u r i j * A i j`.", u, N, K))
    print()
    print(lean_table("v", f"Coefficients `v` of the {R} products: `b_r = ∑ v r j l * B j l`.", v, K, M))
    print()
    print(lean_table("w", f"Coefficients `w` of the {R} products: `C i l += w r i l * a_r * b_r` "
                     "(not transposed).", w, N, M))


def parse_lean():
    text = open(LEAN_PATH, encoding="utf-8").read()
    out = {}
    for name, nxt, a, b in (("u", "def v", N, K), ("v", "def w", K, M), ("w", "theorem tensor_identity", N, M)):
        start = text.index(f"def {name} : Fin {R} → Fin {a} → Fin {b} → ℤ :=")
        start = text.index(":=", start) + 2
        stop = text.index(nxt, start)
        chunk = text[start:stop]
        chunk = re.sub(r"/--.*?-/", "", chunk, flags=re.S)  # drop the next doc comment
        chunk = re.sub(r"--[^\n]*", "", chunk)          # drop comments (product numbers)
        nums = [int(x) for x in re.findall(r"-?\d+", chunk)]
        assert len(nums) == R * a * b, (name, len(nums))
        it = iter(nums)
        out[name] = [[[next(it) for _ in range(b)] for _ in range(a)] for _ in range(R)]
    return out["u"], out["v"], out["w"]


def check():
    u, v, w = load()
    lu, lv, lw = parse_lean()
    ok = (u == lu) and (v == lv) and (w == lw)
    print("tables in Lean file equal JSON file:", ok)
    bad = 0
    for i in range(N):
        for j in range(K):
            for p in range(K):
                for q in range(M):
                    for s in range(N):
                        for t in range(M):
                            lhs = sum(lu[r][i][j] * lv[r][p][q] * lw[r][s][t] for r in range(R))
                            rhs = 1 if (i == s and j == p and q == t) else 0
                            bad += lhs != rhs
    print("index tuples:", N * K * K * M * N * M, "violations of the tensor identity:", bad)
    return 0 if ok and bad == 0 else 1


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("tables", "check"):
        sys.exit(__doc__)
    if sys.argv[1] == "tables":
        tables()
    else:
        sys.exit(check())
