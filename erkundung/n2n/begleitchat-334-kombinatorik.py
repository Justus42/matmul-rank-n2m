"""Exhaustive check of the combinatorial core of chatgpt-334-null-defekt-rang-drei.md, section 3.

Over F2^3: six distinct vectors r_s, six distinct linear forms l_s, and for each s a plane E_s with
l_s(r_s) = 1, r_s not in E_s, and (l_s(r_t) = 1 => r_t in E_s) for all t != s.
The script counts such assignments for one choice of the omitted vector (GL3(F2) is transitive
on nonzero vectors). Expected output: 0.
"""
import itertools

V = [v for v in itertools.product([0, 1], repeat=3) if any(v)]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b)) % 2


planes = []
for a, b in itertools.combinations(V, 2):
    c = tuple((x + y) % 2 for x, y in zip(a, b))
    p = frozenset([a, b, c])
    if p not in planes:
        planes.append(p)

rs = V[:6]
count = 0
for perm in itertools.permutations(rs):
    for ls in itertools.permutations(V, 6):
        ok = True
        for s in range(6):
            if dot(ls[s], perm[s]) != 1:
                ok = False
                break
            need = [perm[t] for t in range(6) if t != s and dot(ls[s], perm[t]) == 1]
            if not any(perm[s] not in e and all(x in e for x in need) for e in planes):
                ok = False
                break
        if ok:
            count += 1
print("planes", len(planes), "admissible assignments", count)
