"""Exact path and relation checks in the original coordinates."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


def check(path, p):
    def mod(a):
        return a % p if p else a

    def inverse(a):
        return pow(a, -1, p) if p else Fraction(1, a)

    def normalize(row):
        scale = inverse(next(x for x in row if x))
        return tuple(mod(scale*x) for x in row)

    def eliminate(rows):
        basis = {}
        relations = []
        n = len(rows)
        for i, row in enumerate(rows):
            v = list(row) + [int(i == j) for j in range(n)]
            for j, b in basis.items():
                if v[j]:
                    v = [mod(x-v[j]*y) for x, y in zip(v, b)]
            j = next((k for k in range(len(row)) if v[k]), None)
            if j is None:
                relations.append(v[len(row):])
            else:
                scale = inverse(v[j])
                basis[j] = [mod(x*scale) for x in v]
        return len(basis), relations

    data = json.loads(path.read_text())
    cast = int if p else Fraction
    terms = [tuple([[cast(x) for x in row] for row in t[key]]
                   for key in "uvw") for t in data["products"]]
    assert len(terms) == 64
    outputs = defaultdict(int)
    for u, v, w in terms:
        def entries(matrix):
            return [(i, j, x) for i, row in enumerate(matrix)
                    for j, x in enumerate(row) if x]
        for (i,a,x),(b,j,y),(l,k,z) in product(*map(entries,(u,v,w))):
            outputs[i,a,b,j,l,k] += x*y*z
    assert {key: mod(x) for key,x in outputs.items() if mod(x)} == {
        (i,a,a,j,i,j): 1 for i,a,j in product(range(3),range(2),range(13))}
    roots = Counter()
    omega = []
    for u,v,w in terms:
        r = {normalize(row) for row in u if any(row)}
        if len(r) == 1:
            roots[r.pop()] += 1
        else:
            omega.append((u,v))
    assert sorted(roots.values()) == [16,17,17]
    rank, rel = eliminate([v[0]+v[1] for u,v in omega])
    assert rank == 12
    print(path.name, "Brent OK", "roots", sorted(roots.values()), "relations",len(rel))
    points = set()
    budget = 0
    active = []
    for a,b in roots:
        nodes = defaultdict(list)
        for i,(u,v) in enumerate(omega):
            P = normalize([mod(a*y-b*x) for x,y in u])
            e = [mod(a*x+b*y) for x,y in zip(*v)]
            nodes[P].append((i,e))
        points.update(nodes)
        local = []
        for items in nodes.values():
            d = eliminate([e for i,e in items])[0]
            r = eliminate([[row[i] for i,e in items] for row in rel])[0]
            for row in rel:
                assert all(not mod(sum(row[i]*e[j] for i,e in items)) for j in range(13))
            if r:
                active.append({normalize([row[i] for row in rel]) for i,e in items
                               if any(row[i] for row in rel)})
            local.append((len(items),d,r))
            budget += len(items)-d
        dim = sum(d for t,d,r in local)
        print("  d, deficit, (t,d,r)",dim,2*dim-len(omega),sorted(local))
    assert budget == 17
    omitted = Counter(next(iter(node)) for node in active if len(node)==1)
    print("  active nodes",len(active),"rank one",sum(omitted.values()),
          "min nodes per relation",len(active)-max(omitted.values()))
    print("  points",len(points),"kernel sum",budget)


base = Path(__file__).resolve().parents[2] / "steigung-fuenf/pappus"
for suffix, p in [("gf3-new",3),("q-from3",0)]:
    check(base / ("3x2x13-r64-"+suffix+".json"),p)
