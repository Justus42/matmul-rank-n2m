"""Count dim W_0 on all compatible ordered plane orbits."""

import argparse
from collections import Counter
import ctypes as ct
from itertools import product
from pathlib import Path
import runpy
import signal
from time import monotonic


def dimension(solver, pairs):
    pivots = []
    for pair in pairs:
        for form in solver.forms(*pair):
            row = solver.remainder(form, pivots)
            if any(row):
                i, value = next((i, value) for i, value in enumerate(row) if value)
                inv = pow(value, -1, solver.q)
                pivots.append((i, [int.from_bytes(row.translate(
                    solver.scales[-k*inv % solver.q]), 'little')
                    for k in range(solver.q)]))
    return len(pivots) - len(pairs)


def binary_extensions(solver, library):
    batch = ct.CDLL(str(library.resolve())).compatible_batch
    batch.argtypes = [ct.POINTER(ct.c_uint32), ct.POINTER(ct.c_uint), ct.c_uint,
                      ct.POINTER(ct.c_uint), ct.c_uint, ct.POINTER(ct.c_uint8)]
    batch.restype = None
    left_count, right_count = len(solver.left.lines), len(solver.right.lines)
    forms = (ct.c_uint32 * (4 * left_count * right_count))(
        *(sum(value << i for i, value in enumerate(row))
          for u in range(left_count) for v in range(right_count) for row in solver.forms(u, v)))

    def extensions(prefix, left, right):
        ids = (ct.c_uint * len(prefix))(*(u * right_count + v for u, v in prefix))
        count = len(left) * len(right)
        candidates = (ct.c_uint * count)(
            *(u * right_count + v for u, _ in left for v, _ in right))
        flags = (ct.c_uint8 * count)()
        batch(forms, ids, len(prefix), candidates, count, flags)
        survivors = []
        for i, flag in enumerate(flags):
            if flag:
                u, ha = left[i // len(right)]
                v, hb = right[i % len(right)]
                survivors.append((prefix + ((u, v),), ha, hb))
        return count, survivors

    return extensions


def python_extensions(solver):
    def extensions(prefix, left, right):
        survivors = []
        for (u, ha), (v, hb) in product(left, right):
            pairs = prefix + ((u, v),)
            if solver.compatible(pairs):
                survivors.append((pairs, ha, hb))
        return len(left)*len(right), survivors

    return extensions


def search(m, q, seconds, library):
    original = runpy.run_path(str(Path(__file__).resolve().parents[1] / "blocksuche.py"))
    print(f"m={m}, F_{q}, Ziel l={m+1}, Zeitgrenze {seconds} s", flush=True)
    if library:
        print("Kompatibilitaet: binaerer Stapeltest aus m5/binaertest.c.", flush=True)
    signal.signal(signal.SIGALRM, original["stop"])
    start = monotonic()
    signal.alarm(seconds)
    stage, tried, histogram = 0, 0, Counter()
    try:
        solver = original["Solver"](m, q)
        extensions = binary_extensions(solver, library) if library else python_extensions(solver)
        parents = [((), tuple(solver.left.generators), tuple(solver.right.generators))]
        for stage in range(1, m + 2):
            tried, histogram, survivors = 0, Counter(), []
            for prefix, ga, gb in parents:
                tested, positive = extensions(prefix, solver.left.children(ga), solver.right.children(gb))
                tried += tested
                for pairs, ha, hb in positive:
                    survivors.append((pairs, ha, hb))
                    d = dimension(solver, pairs)
                    histogram[d] += 1
                    if d < 2 * stage:
                        print(f"dim W_0={d} < {2*stage}: {pairs}", flush=True)
                        print(*solver.witness(pairs), sep="\n", flush=True)
            print(f"Stufe {stage}: {tried} getestet, {sum(histogram.values())} verträglich, "
                  f"dim W_0: {dict(sorted(histogram.items()))} (vollständig)", flush=True)
            parents = survivors
        print("Zielstufe vollständig.")
    except original["TimeLimit"]:
        print(f"Teilzählung auf Stufe {stage}: {tried} getestet, "
              f"dim W_0: {dict(sorted(histogram.items()))}.")
    finally:
        signal.alarm(0)
        print(f"Laufzeit: {monotonic()-start:.2f} s")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("m", type=int, choices=(4, 5, 6))
    parser.add_argument("q", type=int, choices=(2, 3))
    parser.add_argument("--sekunden", type=int, default=1790)
    parser.add_argument("--binaertest", type=Path)
    args = parser.parse_args()
    if not 1 <= args.sekunden <= 1790:
        parser.error("--sekunden must be between 1 and 1790")
    if args.binaertest and args.q != 2 or args.m == 6 and not args.binaertest:
        parser.error("the batch test requires q=2 and is required at m=6")
    search(args.m, args.q, args.sekunden, args.binaertest)
