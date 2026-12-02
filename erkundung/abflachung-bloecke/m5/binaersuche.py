"""Use the original orbit search with a batched exact determinant test over F_2."""

import argparse
import ctypes as ct
from pathlib import Path
import runpy
import signal
from time import monotonic


def mask(row):
    return sum(value << i for i, value in enumerate(row))


def search(m, seconds, library, check_interval):
    original = runpy.run_path(str(Path(__file__).resolve().parents[1] / "blocksuche.py"))
    batch = ct.CDLL(str(library.resolve())).compatible_batch
    batch.argtypes = [ct.POINTER(ct.c_uint32), ct.POINTER(ct.c_uint), ct.c_uint,
                      ct.POINTER(ct.c_uint), ct.c_uint, ct.POINTER(ct.c_uint8)]
    batch.restype = None

    print(f"m={m}, F_2, Ziel l={m+1}, Zeitgrenze {seconds} s (binaerer Stapeltest)", flush=True)
    signal.signal(signal.SIGALRM, original["stop"])
    start = monotonic()
    signal.alarm(seconds)
    stage, tried, survivors = 0, 0, []
    compared = 0
    try:
        solver = original["Solver"](m, 2)
        left_count, right_count = len(solver.left.lines), len(solver.right.lines)
        forms = (ct.c_uint32 * (4 * left_count * right_count))(
            *(mask(row) for u in range(left_count) for v in range(right_count)
              for row in solver.forms(u, v)))
        parents = [((), tuple(solver.left.generators), tuple(solver.right.generators))]
        for stage in range(1, m + 2):
            tried, survivors = 0, []
            for prefix, ga, gb in parents:
                left, right = solver.left.children(ga), solver.right.children(gb)
                ids = (ct.c_uint * len(prefix))(*(u * right_count + v for u, v in prefix))
                count = len(left) * len(right)
                candidates = (ct.c_uint * count)(
                    *(u * right_count + v for u, _ in left for v, _ in right))
                flags = (ct.c_uint8 * count)()
                batch(forms, ids, len(prefix), candidates, count, flags)
                for i, flag in enumerate(flags):
                    tried += 1
                    check = check_interval and (tried == 1 or tried % check_interval == 0)
                    if not (flag or check):
                        continue
                    a, b = divmod(i, len(right))
                    u, ha = left[a]
                    v, hb = right[b]
                    pairs = prefix + ((u, v),)
                    if check:
                        if bool(flag) != solver.compatible(pairs):
                            raise ArithmeticError(f"Different tests for {pairs}")
                        compared += 1
                    if flag:
                        survivors.append((pairs, ha, hb))
                        if stage == m + 1:
                            print("Gegenbeispiel (A, B, C), je Block:", flush=True)
                            print(*solver.witness(pairs), sep="\n", flush=True)
            print(f"Stufe {stage}: {tried} Bahnen getestet, {len(survivors)} verträglich (vollständig)",
                  flush=True)
            if stage == m and survivors:
                example = solver.witness(survivors[0][0])
                print(f"Positivkontrolle: {len(example)**2} Blöcke eines Zeugen für l={m} nachgerechnet.",
                      flush=True)
            parents = survivors
        print("Zielstufe vollständig.")
    except original["TimeLimit"]:
        print(f"Zeitgrenze auf Stufe {stage}: {tried} vollständig getestet, "
              f"{len(survivors)} verträglich (Teilzählung); Rest nicht abgedeckt.")
    finally:
        signal.alarm(0)
        if check_interval:
            print(f"Vergleich mit Solver.compatible: {compared} Kandidaten, alle identisch.")
        print(f"Laufzeit: {monotonic()-start:.2f} s")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("m", type=int, choices=(5, 6))
    parser.add_argument("library", type=Path)
    parser.add_argument("--sekunden", type=int, default=1790)
    parser.add_argument("--vergleich", type=int, nargs="?", const=1, default=0,
                        help="compare every Nth candidate per stage; default N=1 if enabled")
    args = parser.parse_args()
    if not 1 <= args.sekunden <= 1790:
        parser.error("--sekunden must be between 1 and 1790")
    if args.vergleich < 0:
        parser.error("--vergleich must be nonnegative")
    search(args.m, args.sekunden, args.library, args.vergleich)
