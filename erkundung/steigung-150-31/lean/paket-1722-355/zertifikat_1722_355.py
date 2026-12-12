"""Check (★), solve the zero-error LP by matching certificates, and recover the edge."""

from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path

# Reuse the exact row definitions without writing into the older package.
source = Path(__file__).resolve().parents[1] / "paket-354-73" / "zertifikat_354_73.py"
old = run_path(str(source))
ROWS = {name: (old["sub"](rhs, lhs), kind)
        for name, (lhs, rhs, kind) in old["ROWS"].items()}
VARS = sorted(set().union(*(row for row, _ in ROWS.values())))
RET = "RET-v (hypothesis)"
WEIGHTS = (-23, -6, 20, 15, 12, 19, 19, 49, 30, 4, 0, 4, 4, 4, 0, 5, 19, 11)
TARGET = dict(x=71, m=-18, v=-23, nu=-15, e=-136, h=-53, aS=-10, dT=4)


def certificate():
    """Return the constraints that must bind at the dual bound for m=1."""
    total = defaultdict(Q)
    binding = []
    for (name, (row, kind)), weight in zip(ROWS.items(), WEIGHTS, strict=True):
        if name == RET and weight != 0:
            raise ValueError(name)
        if kind == "le" and weight < 0:
            raise ValueError(name)
        if kind == "eq" or weight:
            binding.append(row)
        for var, coeff in row.items():
            total[var] += Q(weight) * coeff
    got = {v: c for v, c in sorted(total.items()) if c}
    if got != TARGET:
        raise ValueError(got)
    print("star:", " ".join(f"{v}={c}" for v, c in got.items()))
    return binding


def solve(rows, **fixed):
    """Solve a consistent full-column-rank system by exact Gauss-Jordan elimination."""
    matrix = [[Q(row.get(v, 0)) for v in VARS] + [Q(0)] for row in rows]
    matrix += [[Q(v == name) for v in VARS] + [Q(val)] for name, val in fixed.items()]
    for j, var in enumerate(VARS):
        pivot = next((i for i in range(j, len(matrix)) if matrix[i][j]), None)
        if pivot is None:
            raise ValueError(f"missing pivot for {var}")
        matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
        matrix[j] = [x / matrix[j][j] for x in matrix[j]]
        for i, row in enumerate(matrix):
            if i != j and row[j]:
                matrix[i] = [x - row[j] * y for x, y in zip(row, matrix[j])]
    if any(row[-1] for row in matrix[len(VARS):]):
        raise ValueError("inconsistent system")
    return {v: matrix[j][-1] for j, v in enumerate(VARS)}


def check(point, *, edge=False):
    if min(point.values()) < 0 or point["m"] != 1:
        raise ValueError(point)
    for name, (row, kind) in ROWS.items():
        if not edge and name == RET:
            continue
        slack = sum(c * point[v] for v, c in row.items())
        if slack < 0 or ((edge or kind == "eq") and slack):
            raise ValueError((name, slack))
    return (24 + point["x"]) / 5


def main():
    binding = certificate()
    # With dT=0, all other terms except x and m have nonpositive coefficients.
    lower = (24 - Q(TARGET["m"], TARGET["x"])) / 5
    # R <= aS and R >= 0 force R=0 even though this row has weight zero.
    point = solve(binding, m=1, dT=0, e=0, h=0, aS=0, R=0, v=0, nu=0)
    upper = check(point)
    if upper != lower:
        raise ValueError((upper, lower))
    print("primal:", " ".join(f"{v}={x}" for v, x in point.items()))
    print(f"without RET-v, delta=0: dual={lower}, primal={upper}, minimum={upper}")

    # On the old tight face, impose nu=0 as forced by the edge equation in §4.
    # All rows are affine in v. Intersect their solution with the nonnegative orthant.
    def edge(v):
        return solve([row for row, _ in ROWS.values()], m=1, v=v, e=0, h=0, aS=0, nu=0)

    a, b = edge(0), edge(1)
    end = min(a[v] / (a[v] - b[v]) for v in VARS if b[v] < a[v])
    for v in (Q(0), end):
        p = edge(v)
        if check(p, edge=True) != Q(354, 73) or 4*p["dT"] != Q(36, 73) + 23*v:
            raise ValueError(p)
        print(f"edge: v={v}, g={p['g']}, d={p['d']}, N={p['n']-p['B']}, delta={p['dT']}")
    print(f"edge: 0 <= v <= {end}, r=354/73, 4 delta=36/73+23 v (m=1)")


if __name__ == "__main__":
    main()
