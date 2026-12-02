"""Enumerate the length-five ordered orbits and all compatible binary C_t."""

from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import runpy


def rank(vectors):
    basis = {}
    for value in vectors:
        while value:
            pivot = value.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = value
                break
            value ^= basis[pivot]
    return len(basis)


def bits(vector):
    return sum(value << i for i, value in enumerate(vector))


def dot(a, b):
    return (a & b).bit_count() % 2


def nullspace(rows, width):
    """Return all elements of the kernel, using binary row reduction."""
    pivots = {}
    for row in rows:
        for pivot, other in pivots.items():
            if row & (1 << pivot):
                row ^= other
        if row:
            pivots[row.bit_length() - 1] = row
    solutions = [0]
    for free in range(width):
        if free in pivots:
            continue
        vector = 1 << free
        for pivot, row in reversed(pivots.items()):
            vector |= dot(row, vector) << pivot
        solutions += [value ^ vector for value in solutions]
    return solutions


def choices(solver, pairs, normals, t):
    forms = [tuple(map(bits, solver.forms(*pair))) for pair in pairs]
    rows = [row for u, block in enumerate(forms) if u != t for row in block]
    counts = Counter()
    for value in nullspace(rows, 15):
        a, b, c, d = (dot(row, value) for row in forms[t])
        if (a & d) == (b & c):
            continue
        x, y, z = (value >> shift & 31 for shift in (0, 5, 10))
        if rank((x, y, z)) == 3:
            counts[3, 0] += 1
            continue
        kernel = next(k for k in range(1, 8)
                      if not ((x if k & 1 else 0) ^ (y if k & 2 else 0)
                              ^ (z if k & 4 else 0)))
        assert dot(normals[t], kernel)
        arrows = sum(1 << u for u, normal in enumerate(normals)
                     if u != t and dot(normal, kernel))
        counts[2, arrows] += 1
    assert counts
    return counts


def orbits(solver):
    parents = [((), tuple(solver.left.generators), tuple(solver.right.generators))]
    for stage in range(1, 6):
        survivors = []
        tried = 0
        for prefix, ga, gb in parents:
            for u, ha in solver.left.children(ga):
                for v, hb in solver.right.children(gb):
                    pairs = prefix + ((u, v),)
                    tried += 1
                    if solver.compatible(pairs):
                        survivors.append((pairs, ha, hb))
        print(f"# Stufe {stage}: {len(survivors)}/{tried}", flush=True)
        parents = survivors
    assert len(parents) == 240
    return (prefix for prefix, _, _ in parents)


def graph_order(graph):
    # Standard labels: 0 <-> 1, 2 <-> 3, 4 -> 0 and 4 -> 2.
    standard = (2, 1, 8, 4, 5)
    orders = [order for order in permutations(range(5))
              if all(graph[order[i]] == sum(1 << order[j] for j in range(5)
                                            if standard[i] & (1 << j))
                     for i in range(5))]
    assert len(orders) == 2
    return orders


def xor_span(vectors):
    values = [0]
    for v in vectors:
        values += [value ^ v for value in values]
    return values


def equivalent(source, target):
    """Check simultaneous equivalence of ordered binary subspaces."""
    generators = [(i, v) for i, subspace in enumerate(source) for v in subspace]
    basis = []
    for i, vector in generators:
        if vector not in xor_span(v for _, v in basis):
            basis.append((i, vector))
    coordinates = {value: mask for mask, value in
                   enumerate(xor_span(v for _, v in basis))}
    spaces = [set(xor_span(subspace)) for subspace in target]
    for images in product(*(spaces[i] - {0} for i, _ in basis)):
        if rank(images) != len(basis):
            continue
        translation = xor_span(images)
        if all(translation[coordinates[v]] in spaces[i] for i, v in generators):
            return True
    return False


def classify(rows, subsets):
    """Compute the types after forgetting the order of the block indices."""
    types = {}
    for number, normals, duals, intersections, options in rows:
        key = tuple("".join(sorted(intersections[a:b]))
                    for a, b in ((0, 10), (10, 20), (20, 25), (25, 26)))
        assert all(len(option) == 1 for option in options)
        graph = []
        for option in options:
            ((r, a), count), = option.items()
            assert r == 2 and count == 1
            graph.append(a)
        assert len(set(normals)) == 5
        candidates = [([(normals[i],) for i in order], [duals[i] for i in order])
                      for order in graph_order(graph)]
        if key not in types:
            reference = candidates[0]
            types[key] = (number, reference, 0)
        first, reference, count = types[key]
        assert any(equivalent(reference[0], candidate[0])
                   and equivalent(reference[1], candidate[1])
                   for candidate in candidates)
        types[key] = first, reference, count + 1
    assert len(types) == 3
    for first, (normals, duals), count in types.values():
        n_text = ",".join(f"{n:x}" for (n,) in normals)
        q_text = ",".join(f"{p:x}/{q:x}" for p, q in duals)
        w_text = "".join(str(5 - rank(v for i in indices for v in duals[i]))
                         for indices in subsets)
        print(f"# Typ: {count} Bahnen, erste {first}; n={n_text}; Q={q_text}; W={w_text}")



def main():
    original = runpy.run_path(str(Path(__file__).resolve().parents[1] / "blocksuche.py"))
    solver = original["Solver"](5, 2)
    subsets = [indices for size in range(2, 6)
               for indices in combinations(range(5), size)]
    print("# Bit i entspricht Koordinate/Index i (ab 0); n, Q und Pfeile in Hex.")
    print("# Schnitte: Dimensionen fuer alle 2-, 3-, 4- und 5-Teilmengen, lexikografisch je Groesse.")
    print("# Optionen je t: Rang/Pfeilmaske/Anzahl C_t. Bei Rang 3 ist die Maske ein Platzhalter.")
    print("Bahn\tn\tQ-Basen\tW-Schnitte\tC-Optionen")
    rows = []
    for number, pairs in enumerate(orbits(solver), 1):
        normals, duals = [], []
        for u, v in pairs:
            (normal,) = (k for k in nullspace(
                [bits(solver.left.points[i]) for i in solver.left.lines[u]], 3) if k)
            normals.append(normal)
            duals.append(tuple(bits(solver.right.points[j]) for j in solver.right.lines[v]))
        intersections = "".join(str(5 - rank(
            vector for u in indices for vector in duals[u])) for indices in subsets)
        options = [choices(solver, pairs, normals, t) for t in range(5)]
        n_text = ",".join(f"{n:x}" for n in normals)
        q_text = ",".join(f"{p:x}/{q:x}" for p, q in duals)
        c_text = ";".join(",".join(f"{r}/{a:x}/{count}"
                                  for (r, a), count in sorted(option.items()))
                          for option in options)
        rows.append((number, normals, duals, intersections, options))
        print(f"{number}\t{n_text}\t{q_text}\t{intersections}\t{c_text}")

    classify(rows, subsets)


if __name__ == "__main__":
    main()
