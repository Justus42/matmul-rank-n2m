#!/usr/bin/env python3
"""Self-test of the pattern forms of conditions (X) and (L) in fano_k.py.

Part 1, condition (X) (function node_ok):

A node (point P, colour c) carries sites i with a line slot s_i in {0,1,2} (the three lines
through P) and a functional f_i on the 2-dimensional relation space Lambda.  The relation
space of the right endpoints e_i of the node is R = {(f_i(lam))_i : lam in Lambda}.
(X) says: the tensors [L_{s_i}] (x) e_i in (A/P) (x) D are linearly independent, where
[L_0], [L_1] is a basis of A/P and [L_2] = -[L_0] - [L_1].
The test realises random patterns over GF(p): functionals as random vectors of GF(p)^2 with a
prescribed class pattern, endpoints e_i as the columns of a random matrix with row space R^perp
(so that their relation space is exactly R), and compares the rank of the tensors with node_ok.

Part 2, condition (L) (function point_ok with --no-tensor semantics):
At a point the local kernel is the image of Lambda in K^{sites}.  It splits by colours iff
   sum over colours c of dim{lam : f_tau(lam) = 0 for all sites tau of another colour} == 2
and the image has dimension 2.  The test computes these dimensions by linear algebra for random
functionals and compares with the rank pattern (2,0,0) / (1,1,0) with different classes.
"""
import os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "fable-a10-nichtinzidenz"))
from linalg import Field
sys.argv = sys.argv[:1]
import fano_k

p = 1000003
F = Field(p)
rng = random.Random(7)
LVEC = [(1, 0), (0, 1), (p - 1, p - 1)]
tested = agree = 0
seen = {}
for trial in range(20000):
    t = rng.randint(1, 6)
    ncl = rng.randint(1, 4)
    cls = [(rng.randrange(1, p), rng.randrange(p)) for _ in range(ncl)]
    labs = [rng.randint(0, ncl) for _ in range(t)]
    slots = [rng.randrange(3) for _ in range(t)]
    fs = []
    for l in labs:
        if l == 0:
            fs.append((0, 0))
        else:
            s = rng.randrange(1, p)
            fs.append((s * cls[l - 1][0] % p, s * cls[l - 1][1] % p))
    # relation space R spanned by the two rows (f_i[0])_i and (f_i[1])_i
    Rrows = [[f[0] for f in fs], [f[1] for f in fs]]
    Rb, _ = F.rref(Rrows)
    # endpoints: columns of a random matrix whose rows span R^perp (kernel of Rb)
    perp = F.kernel(Rb, t) if Rb else [[1 if i == j else 0 for j in range(t)] for i in range(t)]
    if not perp:
        continue
    d = len(perp)
    mix = [[rng.randrange(p) for _ in range(d)] for _ in range(d)]
    Erows = [[sum(mix[a][b] * perp[b][i] for b in range(d)) % p for i in range(t)] for a in range(d)]
    if F.rank(Erows) != d:
        continue
    e = [[Erows[a][i] for a in range(d)] for i in range(t)]
    tens = [[LVEC[slots[i]][k] * x % p for k in range(2) for x in e[i]] for i in range(t)]
    indep = (F.rank(tens) == t)
    pred = fano_k.node_ok(list(zip(slots, labs)))
    # labels with the same number are the same class; different numbers different classes
    tested += 1
    agree += (indep == pred)
    key = (indep, pred)
    seen[key] = seen.get(key, 0) + 1
    if indep != pred:
        print("MISMATCH", slots, labs, indep, pred)
print("nodes tested:", tested, "agreements:", agree, "table (independent, node_ok):", seen)

# ---- part 2: condition (L) ----
fano_k.NOTENSOR = True
tested = agree = 0
seen = {}
for trial in range(20000):
    t = rng.randint(4, 6)
    ncl = rng.randint(1, 4)
    cls = [(rng.randrange(1, p), rng.randrange(p)) for _ in range(ncl)]
    labs = [rng.randint(0, ncl) for _ in range(t)]
    cols = [rng.randrange(3) for _ in range(t)]
    fs = []
    for l in labs:
        if l == 0:
            fs.append([0, 0])
        else:
            s_ = rng.randrange(1, p)
            fs.append([s_ * cls[l - 1][0] % p, s_ * cls[l - 1][1] % p])
    total = F.rank(fs)
    parts = sum(2 - (F.rank([f for f, c2 in zip(fs, cols) if c2 != c] or [[0, 0]]))
                for c in range(3))
    direct = (total == 2 and parts == 2)
    pred = fano_k.point_ok([(0, labs[i], cols[i]) for i in range(t)])
    tested += 1
    agree += (direct == pred)
    seen[(direct, pred)] = seen.get((direct, pred), 0) + 1
    if direct != pred:
        print("MISMATCH (L)", labs, cols, direct, pred)
print("points tested:", tested, "agreements:", agree, "table (splits, point_ok):", seen)
