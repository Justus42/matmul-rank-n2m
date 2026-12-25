"""Joint coupling over U_r for the linear h=6 branch, u=2 (opus-14-8-kopplung).

Reuses ../opus-14-8-d2/h6inst.py (port of codex-14-8-schluss/linear.py),
loaded by explicit path, so the script also works with PYTHONSAFEPATH.

For an output space with visible key dimension k=u=2 the key columns span
U_r and nothing changes.  For k=1 the second relation mu in U_r is unknown,
but it is one binary vector on the Omega set, the same at all seven points.
Every candidate is therefore doubled into (t, mu=0) and (t, mu=1); mu is
appended to the output word v (so the output rank becomes r_tau + 2) and to
every local row (so the local price at p is dim span(path_p, key, mu) <= h_p+u).
The instances have the format of h6inst.py and are decided by kopplsim.cpp
(the unchanged search.hpp of opus-14-8-d2).

Usage: kopplung.py ORBITS D2REF [tables] > instances.txt
       D2REF: opus-14-8-d2/ref/h6sim.txt (instance numbers and witnesses).
       tables: comma separated t0.t1.t2.t3, default the three open tables.
       Environment KOPPLUNG_MODE:
         mu (default)  doubled instances, all output spaces of the tables;
         plain         undoubled instances (counter-check: must reproduce the
                       d2 decisions);
         witness       doubled instances restricted to the closure of the d2
                       witness, only for output spaces with a d2 witness;
         cases         the doubled instance split into cases (see cases()),
                       for the output spaces with a d2 witness;
         plan          the decision plan of run.sh for the output spaces with
                       a d2 witness: the doubled instance itself for the
                       numbers in KOPPLUNG_DIRECT (comma separated), the
                       cases for the others; an output space whose doubled
                       instance equals an earlier one is written as a line
                       "SAME <number> <earlier number>" only;
         check         independent check of the witness closures without
                       search.hpp: at every point the least dimension of a
                       candidate-generated local space whose candidates
                       reach the output rank, by enumerating all subspaces
                       of the local span cut out by linear forms.
Every INST line carries the instance number of opus-14-8-d2 in its block
description (field desc = "<d2 number>:<blocks>").
"""

import importlib.util
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = importlib.util.spec_from_file_location(
    "h6inst", os.path.join(HERE, "..", "opus-14-8-d2", "h6inst.py"))
h6 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(h6)

OPEN = ["81.1024.8226.131072", "81.1024.65536.8224", "81.1024.65536.16544"]
MODE = os.environ.get("KOPPLUNG_MODE", "mu")


D2 = []        # (d2 number, table, desc, N) of the u=2 instances, in order
WITNESS = {}   # d2 number -> picks
POS = [0]
CONTENT = {}   # plan mode: instance content -> first d2 number
DIRECT = {int(x) for x in os.environ.get("KOPPLUNG_DIRECT", "").split(",") if x}


def closure(distinct, picks):
    spans = [h6.basis(distinct[i][1 + j] for i in picks) for j in range(7)]
    return [d for d in distinct
            if all(h6.remainder(d[1 + j], spans[j]) == 0 for j in range(7))]


def rank(vectors):
    return len(h6.basis(vectors))


def reaches(rows, vs, need, cap):
    """Is there a space W of dimension <= cap in the local span such that the
    candidates with local row in W reach v-rank need?  Enough to test the
    spaces of dimension min(cap, D): they are the common kernels of
    k = D - min(cap, D) independent linear forms on the span (dimension D).
    Every k-space of forms is enumerated in reduced echelon form."""
    coords, dim = h6.local_coordinates(rows)
    k = dim - min(cap, dim)
    count = 0

    def echelon(chosen, lead_min):
        nonlocal count
        if len(chosen) == k:
            count += 1
            inside = [v for c, v in zip(coords, vs)
                      if all(h6.dot(f, c) == 0 for f in chosen)]
            return rank(inside) >= need
        # next row: leading bit L > previous leading bit; free bits below L
        # that are not leading bits of earlier rows; earlier rows have zero
        # at L (reduced form is fixed by clearing later)
        leads = [f.bit_length() - 1 for f in chosen]
        for lead in range(lead_min, dim):
            free = [b for b in range(lead) if b not in leads]
            for m in range(1 << len(free)):
                f = 1 << lead
                for j, b in enumerate(free):
                    if m >> j & 1:
                        f |= 1 << b
                if echelon(chosen + [f], lead + 1):
                    return True
        return False

    return echelon([], 0), dim, k


def check(number, relations, distinct, need, caps):
    res = [reaches([d[1 + j] for d in distinct], [d[0] for d in distinct], need, caps[j])
           for j in range(7)]
    fail = [p for p, r in zip(h6.POINTS, res) if not r[0]]
    return (f"CHECK {number} {'.'.join(map(str, relations))} n {len(distinct)} N {need} "
            f"span {' '.join(str(r[1]) for r in res)} caps {' '.join(map(str, caps))} "
            f"-> {'excluded at ' + ','.join(map(str, fail)) if fail else 'not excluded by single points'}")


def cases(distinct, n_out, visible, chain=None):
    """Split of the doubled instance by the points where mu is local.
    mu is local at p if on the Omega set mu = phi(local row at p, key) for a
    linear form phi (then dim span(row, key, mu) at p equals the plain
    dimension); otherwise e_mu lies in the local span and the dimension
    grows by one.  The points are taken in a chain p1, p2, ..., pm (by
    increasing dimension D_p of the span L_p of all local rows at p):
      case B(p_j, phi): mu non-local at p1..p_{j-1}, local at p_j with the
        form phi on L_p (every form on the span of the Omega rows extends to
        L_p); every candidate gets mu = phi(row): undoubled candidates;
      case R: mu non-local at p1..pm; doubled candidates (if m < 7) or
        undoubled candidates with mu = 0 (if m = 7, then mu is local
        nowhere and e_mu itself is a candidate z*).
    Non-local points are forced by one extra candidate f* with a new output
    bit (raising the output rank by one) and a new local dimension exactly
    at these points; the mu bit is dropped from their local rows.  The cases
    cover all possibilities.  phi and phi + key give the same instance up
    to the linear change mu -> mu + key; such pairs are written once."""
    mubit = 162 + visible
    newbit = 170
    keys = [d[0] >> (n_out - visible) & 1 for d in distinct]
    dims = []
    for j, p in enumerate(h6.POINTS):
        dims.append((h6.local_coordinates([d[1 + j] for d in distinct])[1], p))
    order = [p for _, p in sorted(dims)] if chain is None else chain
    forced = []

    def rows_with(mu_of, extra_forced):
        out_rows = []
        for idx, d in enumerate(distinct):
            for m in mu_of(idx):
                out_rows.append((d[0] | (m << n_out),) + tuple(
                    r if p in extra_forced else r | (m << mubit)
                    for p, r in zip(h6.POINTS, d[1:])))
        width = n_out + 1
        if extra_forced:
            out_rows.append((1 << width,) + tuple(
                (1 << newbit) if p in extra_forced else 0 for p in h6.POINTS))
            width += 1
        return sorted(set(out_rows)), width

    for p in order:
        j = p - 1
        coords, dim = h6.local_coordinates([d[1 + j] for d in distinct])
        seen = set()
        for phi in range(1, 1 << dim):
            mu = tuple(h6.dot(phi, c) for c in coords)
            alt = tuple(m ^ k for m, k in zip(mu, keys))
            canon = min(mu, alt)
            if canon in seen or not any(canon):
                continue
            seen.add(canon)
            rows, width = rows_with(lambda i: (canon[i],), set(forced))
            yield f"B{p}.{phi}", rows, width
        forced.append(p)
    if len(forced) == 7:
        rows = [(d[0],) + d[1:] for d in distinct]
        rows.append((1 << n_out,) + tuple(1 << mubit for _ in range(7)))
        yield "R", rows, n_out + 1
    else:
        rows, width = rows_with(lambda i: (0, 1), set(forced))
        yield "R", rows, width


def emit_mu(out, relations, u, chosen, groups, keys, width, pure):
    visible = len(keys).bit_length() - 1
    used = Counter(p for p, _, _, _, _ in chosen)
    padding = 4 - u - len(chosen)
    full, _ = h6.instance_data(relations, u, chosen, groups, keys, width, pure)
    distinct = sorted(set(full))
    n_out = width + visible
    desc = ";".join(f"{p}.{size}.{'.'.join(map(str, errs))}" for p, size, _, errs, _ in chosen)
    number, table, d2desc, d2n = D2[POS[0]]
    POS[0] += 1
    assert table == relations and d2desc == desc and d2n == n_out, (number, desc)
    if MODE in ("witness", "check", "cases", "plan"):
        if number not in WITNESS:
            return
        if MODE in ("witness", "check"):
            distinct = closure(distinct, WITNESS[number])
    if MODE == "plan":
        assert visible < u
        content = (tuple(distinct), n_out, padding,
                   tuple(len(pure[p]) + used[p] for p in h6.POINTS))
        if content in CONTENT:
            out.append(f"SAME {number} {CONTENT[content]}")
            return
        CONTENT[content] = number
        if number not in DIRECT:
            for label, rows, n_case in cases(distinct, n_out, visible):
                write(out, relations, u, chosen, pure, used, padding, f"{number}.{label}", rows, n_case)
            return
    if MODE == "cases" and visible < u:
        chain = None
        if os.environ.get("KOPPLUNG_CHAIN") is not None:
            chain = [int(x) for x in os.environ["KOPPLUNG_CHAIN"].split(",") if x]
        for label, rows, n_case in cases(distinct, n_out, visible, chain):
            write(out, relations, u, chosen, pure, used, padding, f"{number}.{label}", rows, n_case)
        return
    if MODE != "plain" and visible < u:
        assert u - visible == 1
        doubled = []
        for d in distinct:
            for mu in (0, 1):
                doubled.append((d[0] | (mu << n_out),)
                               + tuple(r | (mu << (162 + visible)) for r in d[1:]))
        distinct = sorted(doubled)
        n_out += 1
    if MODE == "check":
        out.append(check(number, relations, distinct, n_out,
                         [len(pure[p]) + used[p] + padding + u for p in h6.POINTS]))
        return
    write(out, relations, u, chosen, pure, used, padding, number, distinct, n_out)


def write(out, relations, u, chosen, pure, used, padding, number, distinct, n_out):
    desc = ";".join(f"{p}.{size}.{'.'.join(map(str, errs))}" for p, size, _, errs, _ in chosen)
    coords = {}
    for j, p in enumerate(h6.POINTS):
        c, _ = h6.local_coordinates([d[1 + j] for d in distinct])
        coords[p] = c
    out.append(f"INST {' '.join(map(str, relations))} {u} {number}:{desc} {n_out} {padding}")
    out.append("CAP " + " ".join(str(len(pure[p]) + used[p] + padding + u) for p in h6.POINTS))
    out.append("BASE " + " ".join(str(len(pure[p]) + used[p]) for p in h6.POINTS))
    out.append(str(len(distinct)))
    for i, d in enumerate(distinct):
        out.append(" ".join([str(d[0])] + [str(coords[p][i]) for p in h6.POINTS]))


def main():
    tables = sys.argv[3].split(",") if len(sys.argv) > 3 else OPEN
    wanted = [tuple(int(x) for x in t.split(".")) for t in tables]
    with open(sys.argv[2]) as stream:
        for line in stream:
            f = line.split()
            if f and f[0] == "INST" and f[2] == "u2":
                table = tuple(int(x) for x in f[3:7])
                if table in wanted:
                    D2.append((int(f[1]), table, f[7], int(f[9])))
            if f and f[0] == "WITNESS":
                WITNESS[int(f[1])] = [int(x) for x in f[f.index("PICKS") + 1:]]
    h6.emit = emit_mu
    rows = []
    with open(sys.argv[1]) as stream:
        header = stream.readline().split()
        for line in stream:
            rows.append(dict(zip(header, line.split())))
    for row in rows:
        relations = tuple(int(row[f"t{i}"]) for i in range(4))
        if relations not in wanted:
            continue
        out = []
        rank, stats = h6.instances(relations, 2, out)
        print("STAT", 2, *relations, rank, *(stats[k] for k in (
            "block sets", "enlarged target kernel", "output spaces", "passing block sets")))
        if out:
            print("\n".join(out))
        sys.stdout.flush()
    assert POS[0] == len(D2)


if __name__ == "__main__":
    main()
