"""Exact search for a rank-one-corrected rank-two core of length m+2 over F_2."""

import argparse
from collections import Counter
from itertools import product
from pathlib import Path
import runpy
import signal
from time import monotonic


def bits(values):
    return sum(value << i for i, value in enumerate(values))


def dot(a, b):
    return (a & b).bit_count() & 1


def grow(pivots, rows, width):
    """Echelon form with RHS in bit width, or None if inconsistent."""
    result = pivots.copy()
    mask = (1 << width) - 1
    for row in rows:
        while body := row & mask:
            i = body.bit_length() - 1
            if i not in result:
                result[i] = row
                break
            row ^= result[i]
        else:
            if row:
                return None
    return result


def lift(pivots, free, width):
    for i, row in sorted(pivots.items()):
        free |= (dot(row, free) ^ (row >> width)) << i
    return free


def solutions(pivots, width):
    free = [i for i in range(width) if i not in pivots]
    for values in product(range(2), repeat=len(free)):
        yield lift(pivots, sum(value << i for i, value in zip(free, values)), width)


def kernel_basis(rows, width):
    pivots = grow({}, rows, width)
    return [lift(pivots, 1 << i, width) for i in range(width) if i not in pivots]


FRAMES = tuple((a, b) for a in range(1, 4) for b in range(1, 4) if a != b)


def change(basis, frame):
    x, y = basis
    return tuple((x if a & 1 else 0) ^ (y if a & 2 else 0) for a in frame)


def rows_for(a, b, m):
    return tuple((r if x & 1 else 0) ^ (r << m if x & 2 else 0)
                 ^ (r << (2*m) if x & 4 else 0) for x in a for r in b)


def evaluation(rows, c):
    return bits(dot(row, c) for row in rows)


def inverse_action(matrix, frame):
    columns = matrix & 3, matrix >> 2
    return tuple(next(a for a in range(1, 4) if change(columns, (a,))[0] == y)
                 for y in frame)


def exact_orbits(solver):
    parents = [((), tuple(solver.left.generators), tuple(solver.right.generators))]
    for stage in range(1, solver.m + 1):
        next_parents = []
        for prefix, ga, gb in parents:
            for a, ha in solver.left.children(ga):
                for b, hb in solver.right.children(gb):
                    pairs = prefix + ((a, b),)
                    if solver.compatible(pairs):
                        next_parents.append((pairs, ha, hb))
        parents = next_parents
        print(f"Exakte Basislaenge {stage}: {len(parents)} Bahnen.", flush=True)
    return (pairs for pairs, _, _ in parents)


def block_equations(a, b, role, m):
    width = 3*m
    rhs = 1 << (2*width)
    equations = []
    for j in range(2):
        r1, r2 = rows_for((a[j],), b, m)
        equations.extend((
            r2 | (rhs if role == 0 and j == 1 else 0),
            (r1 << width) | (rhs if role == 1 and j == 0 else 0),
            (r1 ^ (r2 << width)) | (rhs if role == j else 0),
        ))
    return (a, b), equations


def options(a, b, scalar_matrix, role, m):
    if b[1] == 0:
        r = b[0]
        for b_new in ((r, 0), (0, r), (r, r)):
            for a_frame in FRAMES:
                yield block_equations(change(a, a_frame), b_new, role, m)
        return
    for frame in FRAMES:
        b_new = change(b, frame)
        # For a nonzero common image, normalize H M J = I. If H has
        # rows "frame", the inverse H^{-1} is given by the columns below.
        h = sum(((frame[0] >> j & 1) | ((frame[1] >> j & 1) << 1)) << (2*j)
                for j in range(2))
        if scalar_matrix:
            a_frames = [inverse_action(scalar_matrix, inverse_action(h, (1, 2)))]
        else:
            a_frames = FRAMES
        for a_frame in a_frames:
            yield block_equations(change(a, a_frame), b_new, role, m)


def frame_solutions(options_by_block, width, counts, pivot=None, frames=()):
    if not options_by_block:
        for combined in solutions(pivot, width):
            yield frames, combined
        return
    for frame, rows in options_by_block[0]:
        counts[len(frames)] += 1
        new = grow(pivot or {}, rows, width)
        if new is not None:
            yield from frame_solutions(options_by_block[1:], width, counts, new, frames + (frame,))


def core_data(m, p, exact, solution):
    frames, combined = solution
    n = 3*m
    c0, c1 = combined & ((1 << n) - 1), combined >> n
    cs = [c0, c1] + [c ^ (c0 if k & 1 else 0) ^ (c1 if k & 2 else 0)
                     for k, c in zip(p[2:], exact)]
    q = []
    for u, (a, b) in enumerate(frames):
        mat = evaluation(rows_for(a, b, m), c0) ^ (9 if u == 0 else 0)
        q.append((mat & 1) | ((mat >> 1) & 2))
    for t, c in enumerate(cs):
        for u, (a, b) in enumerate(frames):
            correction = (p[t] if q[u] & 1 else 0) | ((p[t] if q[u] & 2 else 0) << 2)
            assert evaluation(rows_for(a, b, m), c) == ((9 if t == u else 0) ^ correction)
    return frames, cs, p, q


def show_witness(core):
    frames, cs, p, q = core
    print(f"Gegenbeispiel fuer den Rang-zwei-Teil, l={len(cs)}.")
    print("Bitarithmetik: Koordinaten ab 0, C bitweise nach Spalten, A nach Spalten, B nach Zeilen.")
    for (a, b), c, p_t, q_t in zip(frames, cs, p, q):
        print(f"A={a}, B={b}, C={c}, p={p_t}, q={q_t}")
    print(f"Alle {len(cs)**2} Bloecke nachgerechnet; Summe q_t^T p_t={sum(map(dot, p, q)) % 2}.")


def image(c, x, m):
    mask = (1 << m) - 1
    v = 0
    for i in range(3):
        if x & (1 << i):
            v ^= (c >> (i*m)) & mask
    return v


def completion_rank(m, core):
    frames, cs, ps, qs = core
    n = 3*m
    # Mixed equations for a prospective rank-one row (y, C, p).
    row_bases = []
    for y in range(1, 4):
        rows = []
        for (a, b), q in zip(frames, qs):
            for j, r in enumerate(rows_for(a, change(b, (y,)), m)):
                rows.append(r | (((q >> j) & 1) << n))
        row_bases.append((y, kernel_basis(rows, n + 1)))

    width = 6*m + 1
    pivots = {}
    for x in range(1, 8):
        # Mixed equations for a prospective augmented rank-one column (x, B, q).
        rows = []
        for c, p in zip(cs, ps):
            v = image(c, x, m)
            rows.extend((v | ((p & 1) << (2*m)),
                         (v << m) | ((p >> 1) << (2*m))))
        for value in solutions(grow({}, rows, 2*m + 1), 2*m + 1):
            b_weight = value & ((1 << (2*m)) - 1)
            if not b_weight:
                continue
            b = b_weight & ((1 << m) - 1), b_weight >> m
            q = value >> (2*m)
            for y, basis in row_bases:
                (functional,) = rows_for((x,), change(b, (y,)), m)
                functional |= q << n
                if any(dot(functional, vector) for vector in basis):
                    column = (q << (6*m)) | sum(b_weight << (2*m*i)
                                                for i in range(3) if x & (1 << i))
                    pivots = grow(pivots, (column,), width)
                    break
    return len(pivots)


def search(m, solver, counts, rank_b_two, extend):
    left_bases = [tuple(bits(solver.left.points[i]) for i in line)
                  for line in solver.left.lines]
    right_bases = [tuple(bits(solver.right.points[i]) for i in line)
                   for line in solver.right.lines]
    rank_two_count = len(right_bases)
    if not rank_b_two:
        right_bases += [(bits(point), 0) for point in solver.right.points]
    all_pairs = tuple(product(range(len(left_bases)), range(len(right_bases))))
    forms = {pair: rows_for(left_bases[pair[0]], right_bases[pair[1]], m)
             for pair in all_pairs}
    invertible = {a | (b << 2) for a, b in FRAMES}

    def frames(pair, matrix, role):
        return tuple(options(left_bases[pair[0]], right_bases[pair[1]], matrix, role, m))

    ranks = Counter()
    profiles = Counter()
    needed = 6*m + 1 - 2*(m + 2)
    for base_pairs in exact_orbits(solver):
        c_options = []
        for t, pair in enumerate(base_pairs):
            foreign = [row for u, p in enumerate(base_pairs) if t != u for row in forms[p]]
            c_options.append([c for c in solutions(grow({}, foreign, 3*m), 3*m)
                              if evaluation(forms[pair], c) in invertible])
        for cs in product(*c_options):
            counts["exact"] += 1
            eligible = {}
            for pair in all_pairs:
                values = tuple(evaluation(forms[pair], c) for c in cs)
                nonzero = set(values) - {0}
                if not nonzero or (len(nonzero) == 1 and nonzero <= invertible):
                    eligible[pair] = (next(iter(nonzero), 0), tuple(int(v != 0) for v in values))
            rank_two = sum(pair[1] < rank_two_count for pair in eligible)
            print(f"Basis {base_pairs}: Ankertypen mit Rang B=2: {rank_two}, "
                  f"mit Rang B=1: {len(eligible)-rank_two}.", flush=True)
            base_options = [frames(pair, eligible[pair][0], 2) for pair in base_pairs]
            anchors = [{pair: frames(pair, matrix, role)
                        for pair, (matrix, _) in eligible.items()} for role in (0, 1)]
            for a, b in product(eligible, repeat=2):
                counts["anchors"] += 1
                vectors = [1, 2] + [x | (y << 1) for x, y in zip(eligible[a][1], eligible[b][1])]
                blocks = [anchors[0][a], anchors[1][b], *base_options]
                for solution in frame_solutions(blocks, 6*m, counts):
                    core = core_data(m, vectors, cs, solution)
                    if not extend:
                        show_witness(core)
                        return
                    rank = completion_rank(m, core)
                    ranks[rank] += 1
                    core_frames, _, p, q = core
                    rank_one_b = sum(0 in b or b[0] == b[1] for _, b in core_frames)
                    profiles[rank_one_b, sum(map(dot, p, q)) % 2] += 1
                    if rank >= needed and ranks[rank] == 1:
                        print("Erster Kern bei diesem Ergaenzungsrang:", flush=True)
                        show_witness(core)
    if extend:
        print(f"Profile (Anzahl Rang-eins-B, eingeschraenktes q^T p): {dict(sorted(profiles.items()))}.")
        print(f"Ergaenzungsraenge (Rang: Kerne): {dict(sorted(ranks.items()))}.")
        print(f"Benoetigte unabhaengige Rang-eins-Spalten: {needed}.")
        if not any(rank >= needed for rank in ranks):
            print("Vollstaendig. Jeder Kern scheitert am Ergaenzungsrang.")
        else:
            print("Vollstaendig fuer die Kernsuche. Der Ergaenzungsrang laesst Kerne offen.")
    else:
        print("Vollstaendig. Kein Gegenbeispiel fuer den Rang-zwei-Teil.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("m", type=int, choices=(3, 4))
    parser.add_argument("--sekunden", type=int, default=1790)
    parser.add_argument("--rang-b-zwei", action="store_true", help="exclude rank-one B in the core")
    parser.add_argument("--ergaenzung", action="store_true", help="check the rank of possible completion columns")
    args = parser.parse_args()
    if not 1 <= args.sekunden <= 1790:
        parser.error("--sekunden must be between 1 and 1790")
    original = runpy.run_path(str(Path(__file__).resolve().parents[1] / "blocksuche.py"))
    print(f"m={args.m}, F_2, Ziel l={args.m+2}, Zeitgrenze {args.sekunden} s")
    signal.signal(signal.SIGALRM, original["stop"])
    start = monotonic()
    signal.alarm(args.sekunden)
    counts = dict(exact=0, anchors=0)
    counts.update({i: 0 for i in range(args.m + 2)})
    try:
        search(args.m, original["Solver"](args.m, 2), counts, args.rang_b_zwei, args.ergaenzung)
    except original["TimeLimit"]:
        print("Zeitgrenze. Nur Teilzaehlung.")
    finally:
        signal.alarm(0)
        print(f"Basiswahlen: {counts['exact']}; geordnete Ankerwahlen: {counts['anchors']}.")
        print(f"Orientierungsversuche je Tiefe: {[counts[i] for i in range(args.m + 2)]}.")
        print(f"Laufzeit: {monotonic()-start:.2f} s")
