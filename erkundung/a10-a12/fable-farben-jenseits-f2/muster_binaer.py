#!/usr/bin/env python3
"""Control of the pattern conditions (L) and (X) of fano_k.py on a real binary decomposition.

For a decomposition of <3,2,m> over GF(2) with three root classes the script extracts, for every
Omega term, its Fano line, its colour bijection and its column in the 2-dimensional relation
space of the right rows, and evaluates at every Fano point the conditions (L) (colour ranks
(2,0,0) or (1,1,0) with different classes) and (X) (node tensors independent) exactly as
fano_k.py encodes them.  (X) must hold at every node whenever the relation space restricted
to the node is the full node kernel (see farbkontrolle.py).  (L) is forced only where the
local kernel at the point has dimension 2, which is special to m = 10; for larger m it is
reported, not required.  The line ranks and (G) are reported as well.
Usage: python3 muster_binaer.py FILE.json
"""
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "fable-a10-nichtinzidenz"))
from linalg import Field, cross
fn = sys.argv[1]
sys.argv = sys.argv[:1]
import fano_k

F = Field(2)
d = json.load(open(fn))
assert d["ring"] == "GF(2)"
m = d["m"]
terms = [([[int(x) % 2 for x in r] for r in t["u"]], [[int(x) % 2 for x in r] for r in t["v"]])
         for t in d["products"]]
Om = [i for i, (u, v) in enumerate(terms)
      if any(cross([u[k][0] for k in range(3)], [u[k][1] for k in range(3)], 2))]
KS = [(1, 0), (0, 1), (1, 1)]          # the three binary arguments
def left(i, c):
    u = terms[i][0]
    return tuple((u[k][0] * KS[c][0] + u[k][1] * KS[c][1]) % 2 for k in range(3))
def mask(P):
    return P[0] + 2 * P[1] + 4 * P[2]
pairs = [terms[i][1][0] + terms[i][1][1] for i in Om]
rel = F.left_kernel(pairs)
print("file", os.path.basename(fn), "m", m, "r", len(terms), "Omega", len(Om),
      "dim relation space", len(rel))
assert len(rel) == 2
lab = {}
for j, i in enumerate(Om):
    lab[i] = rel[0][j] + 2 * rel[1][j]            # column in F_2^2: 0 or class 1, 2, 3
lines = {}
for i in Om:
    pts = [mask(left(i, c)) for c in range(3)]
    n = next(n for n in fano_k.PTS if all(fano_k.dot(n, P) == 0 for P in pts))
    lines.setdefault(n, []).append(i)
print("sites per line:", {n: len(lines[n]) for n in sorted(lines)})
ranks = {n: fano_k.line_rank([lab[i] for i in lines[n]]) for n in lines}
print("line ranks:", ranks)
single = [next(lab[i] for i in lines[n] if lab[i]) for n in lines if ranks[n] == 1]
print("(G) all used lines have rank >= 1:", all(r >= 1 for r in ranks.values()),
      "| rank-1 lines have different classes:", len(single) == len(set(single)))
okL, okX = 0, True
for P in fano_k.PTS:
    entries = []
    for slot, n in enumerate(fano_k.THROUGH[P]):
        for i in lines.get(n, []):
            c = next(c for c in range(3) if mask(left(i, c)) == P)
            entries.append((slot, lab[i], c))
    nodes = [[(s, l) for s, l, col in entries if col == c] for c in range(3)]
    ranks_c = [fano_k.line_rank([l for s, l in nd]) for nd in nodes]
    x = [fano_k.node_ok(nd) for nd in nodes if nd]
    okX = okX and all(x)
    L = fano_k.point_ok(entries)
    okL += L
    print("point", P, "t_P", len(entries), "colour ranks", ranks_c, "(X) per node:", x,
          "(L) and (X):", L)
print("(X) holds at every node:", okX, "| points with (L):", okL, "of 7")
