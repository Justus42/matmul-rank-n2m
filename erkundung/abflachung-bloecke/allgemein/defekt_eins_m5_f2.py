"""Complete exhaustive classification of Delta_A = 1, ell = 7 cores at m = 5 over F_2.

Extends defekt_eins.py (m = 4, F_2) to m = 5 using the binary compatibility test
from ../m5/binaertest.c. Checks all 240 exact orbits of length 5 for both rank-2
and rank-1 anchors, enumerates all 354,240 rank-one-corrected rank-two cores, and
measures (dim_R0, dim_col, dim_adm) for every core.
"""

import argparse
import runpy
import subprocess
import time
from collections import Counter
from itertools import product
from pathlib import Path


def analyze_f2_fast(de, m, core):
    frames, cs, ps, qs = core
    n = 3 * m
    row_bases = []
    for y in range(1, 4):
        rows = []
        for (a, b), q in zip(frames, qs):
            for j, r in enumerate(de["rows_for"](a, de["change"](b, (y,)), m)):
                rows.append(r | (((q >> j) & 1) << n))
        row_bases.append((y, de["kernel_basis"](rows, n + 1)))

    width = 6 * m + 1
    piv_r0, piv_col, piv_adm = {}, {}, {}
    hqc = hqa = False
    bmask = (1 << (2 * m)) - 1
    mmask = (1 << m) - 1

    for x in range(1, 8):
        rows, rows_q0 = [], []
        for c, p in zip(cs, ps):
            v = de["image"](c, x, m)
            rows.extend((v | ((p & 1) << (2 * m)), (v << m) | ((p >> 1) << (2 * m))))
            rows_q0.append(v)
        for b_vec in de["solutions"](de["grow"]({}, rows_q0, m), m):
            if b_vec:
                col3 = sum(b_vec << (m * i) for i in range(3) if x & (1 << i))
                piv_r0 = de["grow"](piv_r0, (col3,), 3 * m)
        for value in de["solutions"](de["grow"]({}, rows, 2 * m + 1), 2 * m + 1):
            b_weight = value & bmask
            if not b_weight:
                continue
            q = value >> (2 * m)
            column = (q << (6 * m)) | sum(b_weight << (2 * m * i) for i in range(3) if x & (1 << i))
            if q:
                hqc = True
            piv_col = de["grow"](piv_col, (column,), width)
            b = b_weight & mmask, b_weight >> m
            for y, basis in row_bases:
                (functional,) = de["rows_for"]((x,), de["change"](b, (y,)), m)
                functional |= q << n
                if any(de["dot"](functional, vector) for vector in basis):
                    if q:
                        hqa = True
                    piv_adm = de["grow"](piv_adm, (column,), width)
                    break
    return len(piv_r0), len(piv_col), len(piv_adm), hqc, hqa


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binaertest", type=Path, default=Path("/tmp/bloecke-m5-f2.so"))
    args = parser.parse_args()

    here = Path(__file__).resolve().parent
    c_src = here.parent / "m5" / "binaertest.c"
    if not args.binaertest.exists():
        subprocess.run(
            ["cc", "-std=c99", "-O3", "-Wall", "-Wextra", "-Werror", "-fPIC", "-shared", str(c_src), "-o", str(args.binaertest)],
            check=True,
        )

    bs = runpy.run_path(str(here.parent / "blocksuche.py"))
    de = runpy.run_path(str(here / "defekt_eins.py"))
    w0s = runpy.run_path(str(here / "w0_suche.py"))

    t0 = time.monotonic()
    solver5 = bs["Solver"](5, 2)
    ext5 = w0s["binary_extensions"](solver5, args.binaertest)
    parents = [((), tuple(solver5.left.generators), tuple(solver5.right.generators))]
    for st in range(1, 6):
        nxt = []
        for pref, ga, gb in parents:
            _, pos = ext5(pref, solver5.left.children(ga), solver5.right.children(gb))
            nxt.extend(pos)
        parents = nxt
    orbits5 = [p for p, _, _ in parents]

    left_bases = [tuple(de["bits"](solver5.left.points[i]) for i in line) for line in solver5.left.lines]
    right_bases = [tuple(de["bits"](solver5.right.points[i]) for i in line) for line in solver5.right.lines]
    rk2_cnt = len(right_bases)
    right_bases_all = right_bases + [(de["bits"](pt), 0) for pt in solver5.right.points]
    all_pairs = tuple(product(range(len(left_bases)), range(len(right_bases_all))))
    forms = {pair: de["rows_for"](left_bases[pair[0]], right_bases_all[pair[1]], 5) for pair in all_pairs}
    invertible = {a | (b << 2) for a, b in de["FRAMES"]}

    def frames_fn(pair, matrix, role):
        return tuple(de["options"](left_bases[pair[0]], right_bases_all[pair[1]], matrix, role, 5))

    stats5 = Counter()
    adm_hist5 = Counter()
    col_hist5 = Counter()
    profiles5 = Counter()
    total_cores5 = 0
    max_adm5 = 0
    orbit_with_rk1 = 0
    rk2_new_cnt = 0

    for base_pairs in orbits5:
        base_set = set(base_pairs)
        c_opts = []
        for t, pair in enumerate(base_pairs):
            foreign = [row for u, p in enumerate(base_pairs) if t != u for row in forms[p]]
            sols = [c for c in de["solutions"](de["grow"]({}, foreign, 15), 15)
                    if de["evaluation"](forms[pair], c) in invertible]
            c_opts.append(sols)
        for cs in product(*c_opts):
            rk1_anchors = []
            for pair in all_pairs:
                if pair in base_set:
                    continue
                vals = tuple(de["evaluation"](forms[pair], c) for c in cs)
                nz = set(vals) - {0}
                if not nz or (len(nz) == 1 and nz <= invertible):
                    if pair[1] < rk2_cnt:
                        rk2_new_cnt += 1
                    else:
                        rk1_anchors.append((pair, next(iter(nz), 0), tuple(int(v != 0) for v in vals)))
            if not rk1_anchors:
                continue
            orbit_with_rk1 += 1
            base_options = [frames_fn(pair, de["evaluation"](forms[pair], cs[t]), 2) for t, pair in enumerate(base_pairs)]
            counts = {i: 0 for i in range(7)}
            for (a, ma, va), (b, mb, vb) in product(rk1_anchors, repeat=2):
                vectors = [1, 2] + [x | (y << 1) for x, y in zip(va, vb)]
                blocks = [frames_fn(a, ma, 0), frames_fn(b, mb, 1), *base_options]
                for sol in de["frame_solutions"](blocks, 30, counts):
                    core = de["core_data"](5, vectors, cs, sol)
                    r0, rc, ra, hqc, hqa = analyze_f2_fast(de, 5, core)
                    core_frames, _, p_v, q_v = core
                    rk1_b = sum(0 in bb or bb[0] == bb[1] for _, bb in core_frames)
                    tr = sum(map(de["dot"], p_v, q_v)) % 2
                    profiles5[(rk1_b, tr)] += 1
                    stats5[(r0, rc, ra, hqc, hqa)] += 1
                    adm_hist5[ra] += 1
                    col_hist5[rc] += 1
                    total_cores5 += 1
                    if ra > max_adm5:
                        max_adm5 = ra

    print(f"=== VOLLSTAENDIGE ENUMERATION m=5, F_2, Delta_A=1, ell=7 (req=17) ===")
    print(f"Exakte Bahnen: {len(orbits5)}; neue Rang-2-B-Anker: {rk2_new_cnt}; Bahnen mit Rang-1-B-Anker: {orbit_with_rk1}")
    print(f"Kerne gesamt: {total_cores5}")
    print(f"Profile (Anzahl Rang-1-B, Kernspur q^T p): {dict(sorted(profiles5.items()))}")
    print(f"dim_col Histogramm: {dict(sorted(col_hist5.items()))}")
    print(f"dim_adm Histogramm: {dict(sorted(adm_hist5.items()))}")
    print(f"MAX dim_adm = {max_adm5} / req = 17")
    print("Detail (dim_R0, dim_col, dim_adm, has_q_col, has_q_adm): Kerne:")
    for k, v in sorted(stats5.items()):
        print(f"  {k}: {v}")
    print(f"Laufzeit: {time.monotonic() - t0:.2f} s")


if __name__ == "__main__":
    main()
