"""Checks the binary dictionary of the report on known binary algorithms.

For an algorithm sum_t alpha_t (x) beta_t (x) C_t of <3,2,m> over GF(2) with
left matrices A_t (3x2) and right matrices B_t (2xm) put, for the three
nonzero inner vectors v_c ("colours" c = 0, 1, 2):
    l_c(t) = A_t v_c,   rho_c(t) = (J v_c)^T B_t,   J = [[0,1],[1,0]].
Path vector z(t) = (l_c(t) (x) rho_c(t))_c in E^3, E = F2^3 (x) F2^m.

Checked statements (report, section 2):
  (W1) rank(products) - rank(path vectors) = 3m   (equivalent to Brent);
  (W2) for every colour c the path vectors of the left rank one terms with
       l_c = 0 are linearly independent and lie in V^(c) = ker(pi_c | V);
  (W3) codim of V0 = D_0 + D_1 + D_2 in E is at most |Omega| and the classes
       [l_0 (x) rho_1] of the Omega terms span E / V0;
  (W4) slack identity  r = 6m - |Omega| + (s1 + s2 + s3) / 2.
Only the input factors are read; output factors are never used.
"""
import json
import sys
from pathlib import Path

from gf2 import rank, tensor, echelon, reduce

ROOT = Path(__file__).resolve().parents[3]
COLOURS = ((1, 0), (0, 1), (1, 1))


def bits(row):
    return sum((int(x) & 1) << i for i, x in enumerate(row))


def load(name):
    data = json.loads((ROOT / name).read_text())
    terms = []
    for prod in data.get("products") or data["summanden"]:
        cols = [bits(col) for col in zip(*prod["u"])]      # two columns in F2^3
        rows = [bits(row) for row in prod["v"]]            # two rows in F2^m
        terms.append((cols, rows))
    return data.get("m") or data["format"][2], terms


def blocks(m, terms, copies):
    """Direct sum over disjoint column blocks: <3,2,m*copies>."""
    out = []
    for k in range(copies):
        for cols, rows in terms:
            out.append((cols, [x << (k * m) for x in rows]))
    return m * copies, out


def colour_values(cols, rows):
    left = [cols[0], cols[1], cols[0] ^ cols[1]]           # v = e1, e2, e1+e2
    right = [rows[1], rows[0], rows[0] ^ rows[1]]          # w = J v
    return left, right


def analyse(label, m, terms):
    r = len(terms)
    width = 3 * m
    products, paths, omega, ycls = [], [], [], {0: [], 1: [], 2: []}
    values = {0: [], 1: [], 2: []}
    classes = []
    for cols, rows in terms:
        left, right = colour_values(cols, rows)
        vals = [tensor(left[c], right[c], m) for c in range(3)]
        z = vals[0] | vals[1] << width | vals[2] << 2 * width
        paths.append(z)
        prod = 0
        for i in range(2):
            for j in range(2):
                prod |= tensor(cols[i], rows[j], m) << ((2 * i + j) * width)
        products.append(prod)
        for c in range(3):
            if vals[c]:
                values[c].append(vals[c])
        zero = [c for c in range(3) if left[c] == 0]
        if zero:
            ycls[zero[0]].append(z)
        else:
            omega.append(z)
            classes.append(tensor(left[0], right[1], m))
    dimV = rank(paths)
    ok1 = rank(products) - dimV == 3 * m
    dimD = [rank(values[c]) for c in range(3)]
    allvals = values[0] + values[1] + values[2]
    dimV0 = rank(allvals)
    ok2 = all(rank(ycls[c]) == len(ycls[c]) <= dimV - dimD[c] for c in range(3))
    basis = echelon(allvals)
    ok3 = rank([reduce(x, basis) for x in classes]) == 3 * m - dimV0 <= len(omega)
    s1 = len(omega) - (3 * m - dimV0)
    s2 = sum(dimD) - dimV0
    s3 = sum(dimV - dimD[c] - len(ycls[c]) for c in range(3))
    ok4 = 2 * r == 12 * m - 2 * len(omega) + s1 + s2 + s3 and rank(products) == r
    print(f"{label}: m={m} r={r} dimV={dimV} dimD={dimD} dimV0={dimV0} "
          f"Omega={len(omega)} Y={[len(ycls[c]) for c in range(3)]} "
          f"slacks=({s1},{s2},{s3}) W1={ok1} W2={ok2} W3={ok3} W4={ok4}")
    return ok1 and ok2 and ok3 and ok4


def main():
    good = True
    for name in ("verfahren/3x2x5-r25-hk71.json", "verfahren/3x2x6-r30-hk71.json",
                 "verfahren/3x2x7-r35-hk71.json", "verfahren/3x2x8-r40-hk71.json"):
        m, terms = load(name)
        good &= analyse(name.split("/")[-1], m, terms)
        if m == 5:
            good &= analyse("  two blocks", *blocks(m, terms, 2))
        if m == 6:
            good &= analyse("  two blocks", *blocks(m, terms, 2))
    base = "erkundung/katalog-export/bausteine/"
    for name in ("3x2x16-r79-gf2-binaryTerms16.json", "3x2x17-r84-gf2-terms17.json",
                 "3x2x18-r89-gf2-binaryTerms18.json"):
        m, terms = load(base + name)
        good &= analyse(name, m, terms)
    print("all checks passed" if good else "CHECK FAILED")
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
