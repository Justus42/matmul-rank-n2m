"""Bahnen geordneter Ebenenpaare; nur Primkörper 2, 3, 5."""
import argparse
import signal
from time import monotonic
from functools import lru_cache
from itertools import combinations, product


def normalize(v, q):
    scale = pow(next(x for x in v if x), -1, q)
    return tuple(x * scale % q for x in v)


IDENTITY = bytes(range(256))


def inverse(g):
    inv = bytearray(256)
    for i, image in enumerate(g):
        inv[image] = i
    return bytes(inv)


class Geometry:
    """Projektiver Raum, Geraden und PGL auf den Punkten (höchstens 256)."""

    def __init__(self, dim, q):
        units = [tuple(int(j == i) for j in range(dim)) for i in range(dim)]
        self.points = units + sorted({
            normalize(v, q) for v in product(range(q), repeat=dim) if any(v)
        } - set(units))
        lookup = {v: i for i, v in enumerate(self.points)}
        self.base = list(range(dim)) + [lookup[(1,) * dim]]
        self.lines = []
        self.line_of = {}
        for i, j in combinations(range(len(self.points)), 2):
            if (i, j) in self.line_of:
                continue
            u, v = self.points[i], self.points[j]
            line = [j] + [lookup[normalize(tuple((a + k*b) % q
                                         for a, b in zip(u, v)), q)] for k in range(q)]
            idx = len(self.lines)
            self.lines.append((i, j))
            for a, b in combinations(line, 2):
                self.line_of[a, b] = self.line_of[b, a] = idx

        def perm(f):
            return bytes(lookup[normalize(f(v), q)] for v in self.points) + IDENTITY[len(lookup):]

        self.generators = [perm(lambda v: v[1:] + v[:1]),
                           perm(lambda v: ((v[0] + v[1]) % q,) + v[1:])]
        if q > 2:
            self.generators.append(perm(lambda v: (2*v[0] % q,) + v[1:]))

    @lru_cache(maxsize=2048)
    def children(self, generators):
        """Bahnen und Punktstabilisatoren per Schreier, Komposition g nach t."""
        unseen = set(range(len(self.lines)))
        result = []
        while unseen:
            rep = min(unseen)
            lifts = {rep: IDENTITY}
            inverses = {rep: IDENTITY}
            queue = [rep]
            tables = [{} for _ in self.base]
            stabilizer = []
            for cur in queue:
                a, b = self.lines[cur]
                for g in generators:
                    dest = self.line_of[g[a], g[b]]
                    new = lifts[cur].translate(g)
                    if dest not in lifts:
                        queue.append(dest)
                        lifts[dest] = new
                        inverses[dest] = inverse(new)
                        continue
                    residue = new.translate(inverses[dest])
                    # Sichten entlang eines projektiven Rahmens. Gespeichert
                    # werden nur Reste, die noch kein Tabellenwort darstellen.
                    for point, table in zip(self.base, tables):
                        image = residue[point]
                        if image == point:
                            continue
                        if image not in table:
                            table[image] = inverse(residue)
                            stabilizer.append(residue)
                            break
                        residue = residue.translate(table[image])
            unseen.difference_update(queue)
            result.append((rep, tuple(stabilizer)))
        return result


class Solver:
    """Vier lineare Funktionale auf C je Block; Invertibilität im Eigenblock."""

    def __init__(self, m, q):
        self.q = q
        self.left = Geometry(3, q)
        self.right = Geometry(m, q)
        self.m = m
        # Eine Koordinate je Byte. Ganzzahladdition ohne Byte-Übertrag.
        self.reduction = bytes(x % q for x in range(256))
        self.scales = [bytes((k*x) % q for x in range(256)) for k in range(q)]

    @lru_cache(maxsize=None)
    def forms(self, u, v):
        return tuple(bytes(a*b % self.q for a in self.left.points[i]
                           for b in self.right.points[j])
                     for i in self.left.lines[u] for j in self.right.lines[v])

    def remainder(self, row, pivots):
        for i, multiples in pivots:
            if row[i]:
                total = int.from_bytes(row, 'little') + multiples[row[i]]
                row = total.to_bytes(len(row), 'little').translate(self.reduction)
        return row

    def compatible(self, pairs):
        forms = [self.forms(u, v) for u, v in pairs]
        for t, own in enumerate(forms):
            pivots = []
            for u, block in enumerate(forms):
                if u == t:
                    continue
                for row in block:
                    row = self.remainder(row, pivots)
                    if not any(row):
                        continue
                    i = next(i for i, a in enumerate(row) if a)
                    inv = pow(row[i], -1, self.q)
                    multiples = [int.from_bytes(row.translate(
                        self.scales[-k*inv % self.q]), 'little') for k in range(self.q)]
                    pivots.append((i, multiples))
            residues = [self.remainder(row, pivots) for row in own]
            # Spalten der Restmatrix spannen das Bild auf dem fremden
            # Lösungskern auf. Determinante ist eine quadratische Form.
            vectors = [v for v in zip(*residues) if any(v)]
            if not any((a*d-b*c) % self.q for a, b, c, d in vectors):
                if not any((a*h+d*e-b*g-c*f) % self.q
                           for (a,b,c,d),(e,f,g,h) in combinations(vectors, 2)):
                    return False
        return True

    def witness(self, pairs):
        """C-Matrizen explizit lösen, eigene Basis in A normieren und nachprüfen."""
        q = self.q
        out = []
        for t in range(len(pairs)):
            rows = [list(row) + [0] for u, pair in enumerate(pairs) if u != t
                    for row in self.forms(*pair)]
            for matrix in product(range(q), repeat=4):
                a, b, c, d = matrix
                det = (a*d-b*c) % q
                if not det:
                    continue
                system = rows + [list(row) + [y] for row, y in zip(self.forms(*pairs[t]), matrix)]
                system = [r[:] for r in system]
                n = 3*self.m
                pivots = []
                for j in range(n):
                    h = len(pivots)
                    pos = next((i for i in range(h, len(system)) if system[i][j]), None)
                    if pos is None:
                        continue
                    system[h], system[pos] = system[pos], system[h]
                    k = pow(system[h][j], -1, q)
                    system[h] = [x*k % q for x in system[h]]
                    for i, row in enumerate(system):
                        if i != h and row[j]:
                            system[i] = [(x-row[j]*y) % q for x,y in zip(row, system[h])]
                    pivots.append(j)
                if any(row[-1] for row in system[len(pivots):]):
                    continue
                C = [0]*n
                for i, j in enumerate(pivots):
                    C[j] = system[i][-1]
                # Formenreihenfolge (A-Spalte, B-Zeile): matrix ist (BCA)^T.
                inv = pow(det, -1, q)
                U = [self.left.points[i] for i in self.left.lines[pairs[t][0]]]
                A = [[(d*x-b*y)*inv % q, (-c*x+a*y)*inv % q] for x,y in zip(*U)]
                B = [self.right.points[i] for i in self.right.lines[pairs[t][1]]]
                out.append((A, B, [list(v) for v in zip(*[C[i:i+self.m]
                                                         for i in range(0,n,self.m)])]))
                break
            else:
                raise ArithmeticError("Kein C für positiven Bildtest")
        for t, (_, _, C) in enumerate(out):
            for u, (A, B, _) in enumerate(out):
                for i, j in product(range(2), repeat=2):
                    value = sum(B[i][h]*C[h][k]*A[k][j]
                                for h in range(self.m) for k in range(3)) % q
                    assert value == int(t == u and i == j)
        return out


class TimeLimit(Exception):
    pass


def stop(signum, frame):
    raise TimeLimit


def search(m, q, seconds):
    print(f"m={m}, F_{q}, Ziel l={m+1}, Zeitgrenze {seconds} s", flush=True)
    signal.signal(signal.SIGALRM, stop)
    start = monotonic()
    signal.alarm(seconds)
    stage, tried, survivors = 0, 0, []
    try:
        solver = Solver(m, q)
        parents = [((), tuple(solver.left.generators), tuple(solver.right.generators))]
        for stage in range(1, m+2):
            tried, survivors = 0, []
            for prefix, ga, gb in parents:
                for u, ha in solver.left.children(ga):
                    for v, hb in solver.right.children(gb):
                        pairs = prefix + ((u,v),)
                        ok = solver.compatible(pairs)
                        tried += 1
                        if ok:
                            survivors.append((pairs, ha, hb))
                            if stage == m+1:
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
    except TimeLimit:
        print(f"Zeitgrenze auf Stufe {stage}: {tried} vollständig getestet, "
              f"{len(survivors)} verträglich (Teilzählung); Rest nicht abgedeckt.")
    finally:
        signal.alarm(0)
        print(f"Laufzeit: {monotonic()-start:.2f} s")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("m", type=int, choices=(4, 5))
    parser.add_argument("q", type=int, choices=(2, 3, 5))
    parser.add_argument("--sekunden", type=int, default=1790)
    args = parser.parse_args()
    if not (1 <= args.sekunden <= 1790) or (args.m == 5 and args.q != 2):
        parser.error("Zeitgrenze 1..1790; bei m=5 ist q=2 vorgesehen")
    search(args.m, args.q, args.sekunden)
