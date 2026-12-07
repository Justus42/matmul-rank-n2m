"""Positive controls: completion-span dimensions for genuine HK71 procedures.

Tests genuine Brent-verified Hopcroft-Kerr algorithms for <3, 2, m>, m = 4..8:
  - Delta_A = 0, ell = m, r = 5m (direct HK71 over Z)
  - Delta_A = 1, ell = m, r = 5m + 1 (HK71 with one rank-2 term split A = (A+E) + (-E) over Z)
across K = F_2, F_3, F_10007. Also tests the 30 exact dim W_0 = 11 cores at m = 6, F_2.
"""

import ast
import json
import time
from fractions import Fraction
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import span_engine as se


def build_hk4_Z():
    """Construct and Brent-verify Hopcroft-Kerr <3, 2, 4> (r = 20) over Z."""
    M4 = [[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]]

    def make_u(row_comb, vec2):
        return [[row_comb[i] * vec2[j] for j in range(2)] for i in range(3)]

    def add_mat(A, B):
        return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

    def make_v(c1, c2, m):
        v = [[0] * m, [0] * m]
        for k, val in c1.items():
            v[0][k] = val
        for k, val in c2.items():
            v[1][k] = val
        return v

    uv4 = []
    m = 4
    for k, meth in enumerate((1, 2, 1, 2)):
        r = M4[k]
        if meth == 1:
            uv4.append((make_u(r, [0, 1]), make_v({k: 1}, {k: 1}, m)))
            uv4.append((make_u(r, [1, -1]), make_v({k: 1}, {}, m)))
        else:
            uv4.append((make_u(r, [1, -1]), make_v({}, {k: 1}, m)))
            uv4.append((make_u(r, [1, 0]), make_v({k: 1}, {k: 1}, m)))
    for k1, k2, pm in ((0, 1, (1, 2)), (1, 2, (2, 1)), (2, 3, (1, 2)), (3, 0, (2, 1))):
        r1, r2 = M4[k1], M4[k2]
        diff = [r1[i] - r2[i] for i in range(3)]
        if pm == (1, 2):
            uv4.append((add_mat(make_u(r1, [0, 1]), make_u(r2, [-1, 0])), make_v({k1: 1}, {k2: -1}, m)))
            uv4.append((make_u(diff, [0, 1]), make_v({}, {k1: 1, k2: 1}, m)))
            uv4.append((make_u(diff, [1, 0]), make_v({k1: 1, k2: 1}, {}, m)))
        else:
            uv4.append((make_u(diff, [0, 1]), make_v({}, {k1: 1, k2: -1}, m)))
            uv4.append((make_u(diff, [1, 0]), make_v({k1: 1, k2: -1}, {}, m)))
            uv4.append((add_mat(make_u(r1, [1, 0]), make_u(r2, [0, -1])), make_v({k2: 1}, {k1: 1}, m)))

    idx_list = list(product(range(3), range(2), range(2), range(m)))
    outputs = list(product(range(3), range(m)))
    aug = [
        [Fraction(u[i][a] * v[b][k]) for u, v in uv4]
        + [Fraction(1 if (i == h and a == b and k == s) else 0) for h, s in outputs]
        for i, a, b, k in idx_list
    ]
    r = 0
    for c in range(20):
        hit = next(i for i in range(r, len(aug)) if aug[i][c] != 0)
        aug[r], aug[hit] = aug[hit], aug[r]
        inv = Fraction(1) / aug[r][c]
        aug[r] = [x * inv for x in aug[r]]
        for i in range(len(aug)):
            if i != r and aug[i][c] != 0:
                f = aug[i][c]
                aug[i] = [x - f * y for x, y in zip(aug[i], aug[r])]
        r += 1
    hk4 = []
    for t in range(20):
        w = [[0] * m for _ in range(3)]
        for oi, (h, s) in enumerate(outputs):
            val = aug[t][20 + oi]
            assert val.denominator == 1
            w[h][s] = int(val)
        hk4.append((uv4[t][0], uv4[t][1], w))
    # Verify Brent equations over Z
    for i, a, b, k, h, s in product(range(3), range(2), range(2), range(m), range(3), range(m)):
        val = sum(A[i][a] * B[b][k] * G[h][s] for A, B, G in hk4)
        assert val == (1 if (a == b and i == h and k == s) else 0)
    return hk4


def load_hk(m):
    if m == 4:
        return build_hk4_Z()
    root = Path(__file__).resolve().parents[3] / "verfahren"
    path = sorted(root.glob(f"3x2x{m}-*-hk71.json"))[0]
    data = json.loads(path.read_text())
    return [
        tuple([[int(x) for x in r] for r in t[k]] for k in ("u", "v", "w"))
        for t in data["products"]
    ]


def make_hk_delta1(terms):
    """Split first rank-2 term A = (A + E) + (-E) with rk(E)=1, rk(A+E)=2 over F_2, F_3, F_10007."""
    for idx, (A, B, G) in enumerate(terms):
        if se.rank_mod(A, 2, 10007) == 2:
            for i in range(3):
                for j in range(2):
                    E = [[1 if (r == i and c == j) else 0 for c in range(2)] for r in range(3)]
                    A1 = [[A[r][c] + E[r][c] for c in range(2)] for r in range(3)]
                    if all(se.rank_mod(A1, 2, p) == 2 for p in (2, 3, 10007)):
                        A2 = [[-E[r][c] for c in range(2)] for r in range(3)]
                        return terms[:idx] + [(A1, B, G), (A2, B, G)] + terms[idx + 1:]
    raise RuntimeError("No valid rank-2 split found")


def main():
    t0 = time.monotonic()
    print("=== POSITIVKONTROLLEN: Echte Hopcroft-Kerr-Verfahren (Delta_A = 0 und Delta_A = 1) ===")
    print(f"{'Verfahren':<20s} {'m':>2s} {'K':<7s} {'Delta':>5s} {'ell':>3s} {'dim_R0':>6s} {'dim_col':>7s} {'dim_adm':>7s} {'req':>4s} {'Status':>6s}")
    for m in (4, 5, 6, 7, 8):
        hk0 = load_hk(m)
        hk1 = make_hk_delta1(hk0)
        for label, terms in (("HK71", hk0), ("HK71-split", hk1)):
            for p in (2, 3, 10007):
                delta, A, B, C, U, V = se.extract_core_from_algorithm(m, terms, p)
                res = se.compute_completion_span(m, delta, A, B, C, U, V, p)
                assert res["dim_adm"] == res["req"], f"Mismatch on positive control {label} m={m} F_{p}!"
                print(
                    f"{label:<20s} {m:>2d} F_{p:<5d} {delta:>5d} {res['ell']:>3d} "
                    f"{res['dim_R0']:>6d} {res['dim_col']:>7d} {res['dim_adm']:>7d} {res['req']:>4d} {'OK':>6s}"
                )

    print("\n=== ZUSATZKONTROLLE: Alle 30 exakten dim W_0 = 11 Kerne (m=6, Delta_A=0, ell=6, F_2) ===")
    w0_path = Path(__file__).resolve().parent / "w0_m6_f2.txt"
    lines = w0_path.read_text().splitlines()
    cores = []
    i = 0
    while i < len(lines):
        if lines[i].startswith("dim W_0=11"):
            cores.append([ast.literal_eval(lines[i + 1 + k]) for k in range(6)])
            i += 7
        else:
            i += 1
    dims = {}
    for blocks in cores:
        As = [b[0] for b in blocks]
        Bs = [[list(r) for r in b[1]] for b in blocks]
        Cs = [b[2] for b in blocks]
        Us = [[[], []] for _ in range(6)]
        Vs = [[] for _ in range(6)]
        res = se.compute_completion_span(6, 0, As, Bs, Cs, Us, Vs, 2)
        key = (res["dim_R0"], res["dim_col"], res["dim_adm"])
        dims[key] = dims.get(key, 0) + 1
    print(f"Anzahl Kerne: {len(cores)}, (dim_R0, dim_col, dim_adm): {dims} (req=24)")
    print(f"Laufzeit: {time.monotonic() - t0:.2f} s")


if __name__ == "__main__":
    main()
