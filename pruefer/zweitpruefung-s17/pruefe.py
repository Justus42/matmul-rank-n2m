#!/usr/bin/env python3
"""Second, independent checker for the rank-32 scheme of <2,4,5> (task S17-02).

Standard library only, exact rational arithmetic (fractions.Fraction), no floats.

Checks:
  1. SHA-256 of the JSON file (expected value fixed below); on mismatch nothing else is checked.
  2. Number domain of the JSON coefficients: exact fractions, largest denominator,
     whether all denominators are powers of two.
  3. Brent equations in the convention of the JSON field `convention`
     (tr(X Y Z), X: 2x4, Y: 4x5, Z: 5x2), all 8*20*10 = 1600 equations;
     plus rank == number of terms and format == [2, 4, 5].
  4. The integer tables u, v, w read as data from lines 83..190 of
     lean/YangBounds/Upper4x2x5.lean (branch stufe17):
       a_r = sum u r i j * A i j  (A: 4x2),  b_r = sum v r p q * B p q  (B: 2x5),
       C s t = sum_r w r s t * a_r * b_r / 8,
     checked against the ordinary product A*B as a polynomial identity over Q,
     coefficient by coefficient of the monomials A i j * B p q.
  5. Correspondence of the Lean products with the JSON terms after
     transposition <2,4,5> -> <4,2,5> and scaling.

Usage:
  python3 pruefe.py [--json PATH] [--lean-ref REF | --lean-file PATH]
Default: --json erkundung/n2n/lean/paket-425-obergrenze/scheme-2x4x5-r32.json
         --lean-ref origin/stufe17 (read via `git show REF:lean/YangBounds/Upper4x2x5.lean`)
Run from the repository root. Exit code 0 iff every check passes.
"""

import argparse
import ast
import hashlib
import json
import re
import subprocess
import sys
import time
from fractions import Fraction

EXPECTED_SHA256 = "0cf6a9cb56216e221938bde7a1be8e52a8453339a0ccbfd902c22c9734f7d0fa"
DEFAULT_JSON = "erkundung/n2n/lean/paket-425-obergrenze/scheme-2x4x5-r32.json"
LEAN_PATH = "lean/YangBounds/Upper4x2x5.lean"
LEAN_FIRST, LEAN_LAST = 83, 190  # 1-based, inclusive; only these lines are read

EXPECTED_CONVENTION = (
    "tr(X Y Z) = sum_t <U_t,X> <V_t,Y> <W_t,Z>, X: 2x4, Y: 4x5, Z: 5x2; "
    "U_t[i][j] = F1[i*4+j,t], V_t[j][k] = F2[j*5+k,t], W_t[k][i] = F3[k*2+i,t]"
)

# Expected doc comments and signatures of the three Lean tables (checked verbatim).
LEAN_HEADERS = {
    "u": (
        "/-- Coefficients `u` of the 32 products: `a_r = ∑ u r i j * A i j` (`A` of size `4 × 2`). -/",
        "def u : Fin 32 → Fin 4 → Fin 2 → ℤ :=",
        (32, 4, 2),
    ),
    "v": (
        "/-- Coefficients `v` of the 32 products: `b_r = ∑ v r p q * B p q` (`B` of size `2 × 5`). -/",
        "def v : Fin 32 → Fin 2 → Fin 5 → ℤ :=",
        (32, 2, 5),
    ),
    "w": (
        "/-- Coefficients `w` of the 32 products: `C s t += w r s t * a_r * b_r / 8` (not transposed). -/",
        "def w : Fin 32 → Fin 4 → Fin 5 → ℤ :=",
        (32, 4, 5),
    ),
}
LEAN_DIVISOR = 8

RATIONAL_RE = re.compile(r"^-?[0-9]+(/[0-9]+)?$")

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)
        print("  FAIL: " + msg)
    return cond


def is_power_of_two(n):
    return n >= 1 and (n & (n - 1)) == 0


# ---------------------------------------------------------------- JSON part

def parse_coeff(x, where):
    if isinstance(x, bool) or not isinstance(x, (str, int)):
        check(False, f"{where}: coefficient {x!r} is neither a string nor an integer")
        return None
    if isinstance(x, int):
        return Fraction(x)
    if not RATIONAL_RE.match(x):
        check(False, f"{where}: coefficient {x!r} is not of the form p or p/q")
        return None
    f = Fraction(x)
    if "/" in x:
        check(int(x.split("/")[1]) != 0, f"{where}: zero denominator")
    return f


def parse_matrix(m, rows, cols, where):
    ok = check(isinstance(m, list) and len(m) == rows
               and all(isinstance(r, list) and len(r) == cols for r in m),
               f"{where}: expected a {rows}x{cols} matrix")
    if not ok:
        return None
    return [[parse_coeff(m[i][j], f"{where}[{i}][{j}]") for j in range(cols)] for i in range(rows)]


def load_json(path):
    raw = open(path, "rb").read()
    digest = hashlib.sha256(raw).hexdigest()
    return raw, digest


def json_checks(data):
    print("[2]/[3] JSON structure")
    check(data.get("format") == [2, 4, 5], f"format is {data.get('format')!r}, expected [2, 4, 5]")
    terms = data.get("terms")
    check(isinstance(terms, list), "terms is not a list")
    check(data.get("rank") == len(terms), f"rank {data.get('rank')!r} != number of terms {len(terms)}")
    print(f"  format = {data.get('format')}, rank = {data.get('rank')}, number of terms = {len(terms)}")
    check(data.get("convention") == EXPECTED_CONVENTION,
          "convention field differs from the convention this program implements")
    print(f"  convention = {data.get('convention')}")

    T = []
    for t, term in enumerate(terms):
        U = parse_matrix(term.get("U"), 2, 4, f"term {t+1} U")
        V = parse_matrix(term.get("V"), 4, 5, f"term {t+1} V")
        W = parse_matrix(term.get("W"), 5, 2, f"term {t+1} W")
        T.append((U, V, W))

    # [2] number domain
    print("[2] number domain of the JSON coefficients")
    dens = set()
    count = 0
    for U, V, W in T:
        for M in (U, V, W):
            if M is None:
                continue
            for row in M:
                for c in row:
                    if c is None:
                        continue
                    count += 1
                    dens.add(c.denominator)
    maxden = max(dens) if dens else None
    allpow2 = all(is_power_of_two(d) for d in dens)
    print(f"  coefficients read: {count} (expected 32*(8+20+10) = {32*38})")
    check(count == 32 * 38, "not all coefficients could be read as exact fractions")
    print(f"  denominators occurring: {sorted(dens)}")
    print(f"  largest denominator: {maxden}")
    print(f"  all denominators powers of 2 (coefficients in Z[1/2]): {allpow2}")
    return T, maxden, allpow2


def brent_json(T):
    """tr(X Y Z) = sum_{i,j,k} X[i][j] Y[j][k] Z[k][i] must equal
    sum_t <U_t,X><V_t,Y><W_t,Z> as a trilinear form, i.e. for all
    (i,j), (j2,k), (k2,i2):  sum_t U_t[i][j] V_t[j2][k] W_t[k2][i2] = [j==j2][k==k2][i==i2]."""
    print("[3] Brent equations, JSON convention")
    n_eq = 0
    bad = []
    for i in range(2):
        for j in range(4):
            for j2 in range(4):
                for k in range(5):
                    for k2 in range(5):
                        for i2 in range(2):
                            s = Fraction(0)
                            for U, V, W in T:
                                s += U[i][j] * V[j2][k] * W[k2][i2]
                            target = Fraction(1 if (j == j2 and k == k2 and i == i2) else 0)
                            n_eq += 1
                            if s != target:
                                bad.append(((i, j), (j2, k), (k2, i2), s, target))
    print(f"  equations checked: {n_eq} (8*20*10 = 1600)")
    print(f"  equations violated: {len(bad)}")
    for b in bad[:10]:
        print(f"    X{b[0]} Y{b[1]} Z{b[2]}: got {b[3]}, expected {b[4]}")
    check(n_eq == 1600, "wrong number of Brent equations")
    check(not bad, "Brent equations violated")
    return n_eq, len(bad)


# ---------------------------------------------------------------- Lean part

def read_lean_lines(args):
    if args.lean_file:
        text = open(args.lean_file, encoding="utf-8").read()
        src = args.lean_file
    else:
        text = subprocess.run(["git", "show", f"{args.lean_ref}:{LEAN_PATH}"],
                              check=True, capture_output=True).stdout.decode("utf-8")
        rev = subprocess.run(["git", "rev-parse", args.lean_ref],
                             check=True, capture_output=True).stdout.decode().strip()
        src = f"{args.lean_ref} ({rev}):{LEAN_PATH}"
    lines = text.split("\n")[LEAN_FIRST - 1:LEAN_LAST]
    block = "\n".join(lines)
    return src, lines, hashlib.sha256(block.encode("utf-8")).hexdigest()


def strip_comment(line):
    # remove a Lean line comment `-- ...` (the tables contain no strings)
    idx = line.find("--")
    return line if idx < 0 else line[:idx]


def shape_of(x):
    if isinstance(x, list):
        inner = {shape_of(y) for y in x}
        if len(inner) != 1:
            return None
        return (len(x),) + inner.pop()
    return ()


def parse_lean_tables(lines):
    print("[4] Lean tables (read as data)")
    tables = {}
    for name, (doc, sig, shape) in LEAN_HEADERS.items():
        try:
            di = lines.index(doc)
        except ValueError:
            check(False, f"doc comment of `{name}` not found verbatim in lines {LEAN_FIRST}..{LEAN_LAST}")
            continue
        check(di + 1 < len(lines) and lines[di + 1] == sig, f"signature of `{name}` differs")
        # collect the body until the brackets balance
        body = []
        depth = 0
        started = False
        for ln in lines[di + 2:]:
            code = strip_comment(ln)
            body.append(code)
            depth += code.count("[") - code.count("]")
            if "[" in code:
                started = True
            if started and depth == 0:
                break
        expr = " ".join(body).strip()
        check(re.fullmatch(r"[!\[\]0-9,\-\s]*", expr) is not None,
              f"table `{name}` contains unexpected characters")
        val = ast.literal_eval(expr.replace("![", "["))
        check(all(isinstance(x, int) for x in _flatten(val)), f"table `{name}` is not integer")
        check(shape_of(val) == shape, f"table `{name}` has shape {shape_of(val)}, expected {shape}")
        print(f"  `{name}`: doc comment and signature as expected, shape {shape_of(val)}, integer entries")
        tables[name] = val
    return tables


def _flatten(x):
    if isinstance(x, list):
        for y in x:
            yield from _flatten(y)
    else:
        yield x


def lean_identity(u, v, w):
    """Expand C s t = sum_r w r s t * a_r * b_r / 8 as a polynomial in the
    80 indeterminates A i j (4x2) and B p q (2x5); compare with (A*B) s t
    = sum_k A s k * B k t monomial by monomial."""
    print("[4] polynomial identity C = A*B over Q")
    n_eq = 0
    bad = []
    for s in range(4):
        for t in range(5):
            poly = {}
            for r in range(32):
                if w[r][s][t] == 0:
                    continue
                c = Fraction(w[r][s][t], LEAN_DIVISOR)
                for i in range(4):
                    for j in range(2):
                        if u[r][i][j] == 0:
                            continue
                        for p in range(2):
                            for q in range(5):
                                if v[r][p][q] == 0:
                                    continue
                                key = ((i, j), (p, q))
                                poly[key] = poly.get(key, Fraction(0)) + c * u[r][i][j] * v[r][p][q]
            # a_r * b_r is bilinear, so only monomials A i j * B p q occur; check all 8*10 of them
            for i in range(4):
                for j in range(2):
                    for p in range(2):
                        for q in range(5):
                            got = poly.get(((i, j), (p, q)), Fraction(0))
                            target = Fraction(1 if (i == s and j == p and q == t) else 0)
                            n_eq += 1
                            if got != target:
                                bad.append((s, t, (i, j), (p, q), got, target))
    print(f"  monomial coefficient equations checked: {n_eq} (20 entries of C * 80 monomials A i j B p q = 1600)")
    print(f"  equations violated: {len(bad)}")
    for b in bad[:10]:
        print(f"    C[{b[0]}][{b[1]}], A{b[2]} B{b[3]}: got {b[4]}, expected {b[5]}")
    check(n_eq == 1600, "wrong number of monomial equations")
    check(not bad, "Lean tables do not give A*B")
    return n_eq, len(bad)


# ---------------------------------------------------------------- correspondence

def transpose(M):
    return [list(col) for col in zip(*M)]


def proportional(L, J):
    """Return alpha with L == alpha * J (entrywise), alpha != 0, or None."""
    alpha = None
    for rl, rj in zip(L, J):
        for a, b in zip(rl, rj):
            a = Fraction(a)
            if b == 0:
                if a != 0:
                    return None
                continue
            q = a / b
            if alpha is None:
                alpha = q
            elif q != alpha:
                return None
    if alpha is None or alpha == 0:
        return None
    return alpha


def correspondence(T, u, v, w):
    """Translation: <4,2,5> with A (4x2), B (2x5), C = A*B (4x5).
    tr(X Y Z) = tr(Z^T Y^T X^T) = tr(X^T Z^T Y^T), so A = X^T, B = Z^T and the
    output pairing is sum_{s,t} (A B)[s][t] * Y[s][t].  Hence
      <U_t, X> = sum U_t[j][i] A[i][j]   ->  u_r ~ U_t^T  (4x2)
      <W_t, Z> = sum W_t[q][p] B[p][q]   ->  v_r ~ W_t^T  (2x5)
      <V_t, Y> pairs with C = A*B       ->  w_r ~ V_t    (4x5, not transposed)
    A Lean product r equals the JSON term t (as a trilinear form) iff
    u_r = alpha U_t^T, v_r = beta W_t^T, w_r = gamma V_t with alpha*beta*gamma/8 = 1."""
    print("[5] correspondence Lean products <-> JSON terms")
    cand = {}
    for r in range(32):
        cand[r] = []
        for t, (U, V, W) in enumerate(T):
            al = proportional(u[r], transpose(U))
            if al is None:
                continue
            be = proportional(v[r], transpose(W))
            if be is None:
                continue
            ga = proportional(w[r], V)
            if ga is None:
                continue
            if al * be * ga == LEAN_DIVISOR:
                cand[r].append((t, al, be, ga))
    # bijection
    ok = all(len(cand[r]) >= 1 for r in range(32))
    unique = all(len(cand[r]) == 1 for r in range(32))
    match = {}
    if unique:
        used = [c[0][0] for c in (cand[r] for r in range(32))]
        ok = ok and len(set(used)) == 32
        for r in range(32):
            match[r] = cand[r][0]
    else:
        # simple augmenting-path matching
        owner = {}

        def try_assign(r, seen):
            for c in cand[r]:
                t = c[0]
                if t in seen:
                    continue
                seen.add(t)
                if t not in owner or try_assign(owner[t], seen):
                    owner[t] = r
                    return True
            return False
        for r in range(32):
            if not try_assign(r, set()):
                ok = False
        for t, r in owner.items():
            match[r] = next(c for c in cand[r] if c[0] == t)
    print(f"  every Lean product has a matching JSON term: {all(cand[r] for r in range(32))}")
    print(f"  matches unique: {unique}; bijection found: {ok and len(match) == 32}")
    scales = {}
    for r in sorted(match):
        t, al, be, ga = match[r]
        scales.setdefault((al, be, ga), []).append(r + 1)
    perm = [match[r][0] + 1 for r in range(32)] if len(match) == 32 else None
    print(f"  Lean product r -> JSON term t: {perm}")
    print("  scale factors (alpha, beta, gamma) -> Lean products:")
    for k, rs in sorted(scales.items()):
        print(f"    ({k[0]}, {k[1]}, {k[2]}): {rs}")
    # independent cross-check: the full tensors agree
    diff = 0
    for i in range(4):
        for j in range(2):
            for p in range(2):
                for q in range(5):
                    for s in range(4):
                        for tt in range(5):
                            lean_val = sum(Fraction(u[r][i][j] * v[r][p][q] * w[r][s][tt], LEAN_DIVISOR)
                                           for r in range(32))
                            json_val = sum(U[j][i] * W[q][p] * V[s][tt] for U, V, W in T)
                            if lean_val != json_val:
                                diff += 1
    print(f"  full-tensor comparison (1600 entries) after translation: {diff} differences")
    check(ok and len(match) == 32, "no bijection between Lean products and JSON terms")
    check(diff == 0, "translated tensors differ")
    return ok and len(match) == 32 and diff == 0, perm, scales


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default=DEFAULT_JSON)
    ap.add_argument("--lean-ref", default="origin/stufe17")
    ap.add_argument("--lean-file", default=None)
    args = ap.parse_args()

    t0 = time.perf_counter()
    print(f"[1] SHA-256 of {args.json}")
    raw, digest = load_json(args.json)
    print(f"  computed: {digest}")
    print(f"  expected: {EXPECTED_SHA256}")
    if digest != EXPECTED_SHA256:
        print("  FAIL: SHA-256 differs; nothing else is checked.")
        return 2
    print("  OK")
    data = json.loads(raw.decode("utf-8"))

    T, maxden, allpow2 = json_checks(data)
    if failures:
        print("JSON could not be read completely; stopping.")
        return 1
    brent_json(T)

    src, lines, block_sha = read_lean_lines(args)
    print(f"  Lean source: {src}, lines {LEAN_FIRST}..{LEAN_LAST}, SHA-256 of these lines: {block_sha}")
    tables = parse_lean_tables(lines)
    if set(tables) == {"u", "v", "w"} and not failures:
        u, v, w = tables["u"], tables["v"], tables["w"]
        lean_identity(u, v, w)
        correspondence(T, u, v, w)
    else:
        check(False, "Lean tables could not be read; points 4 and 5 not checked")

    dt = time.perf_counter() - t0
    print(f"runtime: {dt:.2f} s")
    if failures:
        print(f"RESULT: {len(failures)} check(s) failed")
        return 1
    print("RESULT: all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
