#!/usr/bin/env python3
"""Exact dimension and slack checks for the stored algorithms with n=3.

Run from the repository root with python3 erkundung/gleichungstest/schlupfprobe.py.
The CSV table goes to stdout. Diagnostics and the summary go to stderr.
"""
import csv
import json
import random
import sys
from fractions import Fraction
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
TRIALS = 20
SEED = 20261201


def alpha_nonzero(u):
    return any(value for row in u for value in row)


def original_sc(products, gp):
    if all(u[0][0] for u, _, _ in products):
        return gp.scale(products), 0
    # Each transformed alpha(e00) is a nonzero polynomial in t of degree at most 5.
    for t in range(1, 5 * len(products) + 2):
        S = [list(map(Fraction, row)) for row in ((1, 0, 0), (t, 1, 0), (t * t, 0, 1))]
        T = [list(map(Fraction, row)) for row in ((1, t**3), (0, 1))]
        changed = gp.change(products, S, T)
        if all(u[0][0] for u, _, _ in changed):
            return gp.scale(changed), t
    raise ValueError("No deterministic (SC) frame found")


def random_sc(products, m, kind, seed, gp):
    rng = random.Random(seed)
    count = rng.randint(1, 3) if kind == "split+basis" else 0
    if count:
        for _ in range(1000):
            candidate = gp.split(products, 3, m, rng, count)
            if all(alpha_nonzero(u) for u, _, _ in candidate):
                products = candidate
                break
        else:
            raise ValueError("No splitting with all alpha forms nonzero")
    for attempt in range(1, 1001):
        changed = gp.change(products, gp.rand_inv(3, rng), gp.rand_inv(2, rng))
        if all(u[0][0] for u, _, _ in changed):
            return gp.scale(changed), count, attempt
    raise ValueError("No random (SC) frame found")


def invariants(m, products, gp):
    r = len(products)
    if any(not isinstance(value, Fraction)
           for product in products for matrix in product for row in matrix for value in row):
        raise ValueError("A coefficient is not an exact fraction")
    if any(u[0][0] != 1 for u, _, _ in products):
        raise ValueError("(SC) failed")
    a = [[u[i][0] for u, _, _ in products] for i in (1, 2)]
    W = [[w[i][l] for _, _, w in products] for i in range(3) for l in range(m)]
    Kp = gp.nullspace(W, r)
    J = gp.basis([[beta[1][l] for _, beta, _ in products] for l in range(m)], r)
    k = len(Kp)
    if k != r - 3 * m or len(J) != m:
        raise ValueError(f"Unexpected dimensions: dim K'={k}, dim J={len(J)}")

    j_p1 = J + [gp.mul(ai, j) for ai in a for j in J]
    dim_j_p1 = gp.rank(j_p1, r)
    z = 3 * len(J) - dim_j_p1  # Dimension of the kernel of the sum map on J³.
    dim_kpp = gp.rank(Kp + [gp.mul(ai, b) for ai in a for b in Kp], r)

    DN = gp.preimage(J, [(ai, J) for ai in a], r)
    V0 = gp.preimage(DN, [(ai, DN) for ai in a], r)
    dim_dn, s = len(DN), len(V0)
    x = 5 * r - 24 * m
    v, g = dim_dn - s, k - dim_j_p1
    d = dim_kpp - k - z
    e = 3 * k - 3 * m + dim_dn - dim_kpp
    h = z - 3 * dim_dn + s
    return dict(m=m, r=r, x=x, s=s, dim_DN=dim_dn, v=v, g=g, d=d, e=e, h_star=h)


def checks(values):
    m, x, s, v, g, d, e, h = (values[key] for key in
                              ("m", "x", "s", "v", "g", "d", "e", "h_star"))
    rhs1 = v + g + 2 * d + 2 * e + h
    rhs2 = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * h
    failures = {}
    if x != rhs1:
        failures["(1)"] = {"lhs": x, "rhs": rhs1}
    if 5 * s != rhs2:
        failures["(2)"] = {"lhs": 5 * s, "rhs": rhs2}
    negative = {key: values[key] for key in ("v", "g", "d", "e", "h_star")
                if values[key] < 0}
    if negative:
        failures["(3)"] = negative
    return failures


def main():
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(REPO / "erkundung" / "s10-01"))
    import gegenprobe as gp

    rng = random.Random(SEED)
    columns = ("verfahren", "variante", "lauf", "seed", "splits", "sc_versuche", "original_t",
               "m", "r", "x", "s", "dim_DN", "v", "g", "d", "e", "h_star", "ok_1", "ok_2", "ok_3")
    csv_out = csv.DictWriter(sys.stdout, fieldnames=columns, lineterminator="\n")
    csv_out.writeheader()
    run_count = bad_count = error_count = files_count = 0

    for path in sorted((REPO / "verfahren").rglob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        if data["n"] != 3:
            continue
        file_id = path.relative_to(REPO).as_posix()
        if data["k"] != 2 or data["ring"] not in ("Z", "Q"):
            print(f"NICHT GEPRÜFT {file_id}: außerhalb von ⟨3,2,m⟩ über Q", file=sys.stderr)
            error_count += 1
            continue
        _, m, r, products = gp.load(path)
        if len(products) != r or not gp.brent_ok(3, m, products):
            print(f"NICHT GEPRÜFT {file_id}: Produktzahl oder Brent-Identitäten", file=sys.stderr)
            error_count += 1
            continue
        files_count += 1

        for kind, trials in (("original", 1), ("basis", TRIALS), ("split+basis", TRIALS)):
            for trial in range(1, trials + 1):
                seed = None if kind == "original" else rng.getrandbits(64)
                case = dict(verfahren=file_id, variante=kind, lauf=trial, seed=seed)
                try:
                    if kind == "original":
                        normalized, t = original_sc(products, gp)
                        case.update(splits=0, original_t=t)
                    else:
                        normalized, count, attempts = random_sc(products, m, kind, seed, gp)
                        case.update(splits=count, sc_versuche=attempts)
                    values = invariants(m, normalized, gp)
                    if not gp.brent_ok(3, m, normalized):
                        raise ValueError("Brent identities failed after (SC)")
                except (ValueError, AssertionError) as error:
                    print(f"NICHT GEPRÜFT {case} {error}", file=sys.stderr)
                    error_count += 1
                    continue
                failures = checks(values)
                flags = {f"ok_{i}": f"({i})" not in failures for i in (1, 2, 3)}
                csv_out.writerow({**case, **values, **flags})
                run_count += 1
                if failures:
                    bad_count += 1
                    witness = {**case, **values, "verletzungen": failures, "produkte_SC": normalized}
                    print("VERLETZUNG " + json.dumps(witness, default=str), file=sys.stderr)

    sys.stdout.flush()
    print(f"Master-Seed={SEED} Verfahren={files_count} Geprüft={run_count} "
          f"Fälle_mit_Verletzung={bad_count} Fehler={error_count}", file=sys.stderr)
    return 2 if error_count or not files_count else int(bool(bad_count))


if __name__ == "__main__":
    sys.exit(main())
