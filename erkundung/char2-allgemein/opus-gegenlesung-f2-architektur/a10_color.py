# Independent rebuild of the A10 colour test (Dot section 3.1, last part).
# Reads the surviving images from a10_images (own normalisation), builds the
# Omega types, the full-rank 11-subsets, and tests the necessary straff
# condition (FB Satz 1', T1: colour spans of the endpoint tensors are direct,
# the three endpoints of an Omega position carry three different colours)
#   (a) directly by backtracking over all frames, without the matroid lemma;
#   (b) via the matroid lemma with connected components computed from all
#       circuits found by an exhaustive rank test (not fundamental circuits).
import sys
from itertools import combinations, permutations

MON = [(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
SLOTS = [(0,mo) for mo in range(6)] + [(1,0),(1,2),(1,4)]   # same as a10_images.c

def b(x, i): return (x >> i) & 1
def qval(q, x):
    r = 0
    for s,(c,mo) in enumerate(SLOTS):
        if b(q,s) and b(x,MON[mo][0]) and b(x,MON[mo][1]): r ^= 1 << c
    return r
def qbilT(q, x, y):
    r = 0
    for s,(c,mo) in enumerate(SLOTS):
        if b(q,s) and b(x,MON[mo][1]) and b(y,MON[mo][0]): r ^= 1 << c
    return r
def X(p): return p & 3
def dot3(a,c): return bin(a & c).count('1') & 1

def rank(vs):
    basis = {}
    r = 0
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h not in basis:
                basis[h] = v; r += 1; break
            v ^= basis[h]
    return r

LINES = {}
for N in range(1,8):
    pts = [p for p in range(1,8) if not dot3(N,p)]
    LINES[N] = pts            # a=pts[0], b=pts[1], a+b=pts[2]

def solve(q, N):
    a, bb = LINES[N][0], LINES[N][1]
    sols = []
    for ta in range(2):
        for tb in range(2):
            t = {a: ta, bb: tb, a ^ bb: ta ^ tb}
            if all(qval(q,p) == (X(p) if t[p] else 0) for p in t):
                sols.append((t, (X(bb) if ta else 0) ^ qbilT(q, bb, a)))
    assert len(sols) <= 1
    return sols[0] if sols else None

def right(p, eta, t, n):
    # coordinates: (nu,i) -> eta_nu * p_i at bit 3*nu+i ; tau-coordinate at bit 3n
    v = 0
    for nu in range(n):
        if b(eta, nu): v |= p << (3*nu)
    return v | (t << (3*n))

def tensor(p, r, m):
    # p (x) r in F2^3 (x) F2^m
    v = 0
    for i in range(3):
        if b(p,i): v |= r << (m*i)
    return v

def omega_types(B):
    n = len(B); m = 3*n + 1
    out = []
    for N in range(1,8):
        for eta in range(1, 1 << n):
            q = 0
            for j in range(n):
                if b(eta,j): q ^= B[j]
            s = solve(q, N)
            if s is None: continue
            t, lift = s
            pts = LINES[N]
            R = {p: right(p, eta, t[p], n) for p in pts}
            ends = [tensor(p, R[p], m) for p in pts]
            cls = tensor(pts[0], R[pts[1]], m)
            row = 0
            for j in range(n):
                if b(eta,j): row |= N << (3*j)
            row |= lift << (3*n)
            out.append(dict(N=N, eta=eta, ends=ends, cls=cls, row=row))
    return out

def colour_backtrack(I):
    # assign to each position a bijection of its 3 endpoints to colours 0,1,2;
    # prune as soon as the colour spans are not direct (monotone property).
    ends = [t['ends'] for t in I]
    perms = list(permutations(range(3)))
    spans = [[], [], []]
    nodes = [0]
    def ok():
        return sum(rank(s) for s in spans) == rank([v for s in spans for v in s])
    def rec(i):
        nodes[0] += 1
        if i == len(ends): return True
        choices = perms[:1] if i == 0 else perms   # colour symmetry
        for pm in choices:
            for c in range(3): spans[pm[c]].append(ends[i][c])
            good = ok() and rec(i + 1)
            for c in range(3): spans[pm[c]].pop()
            if good: return True
        return False
    return rec(0), nodes[0]

def colour_matroid(I):
    # components of the endpoint vector matroid from ALL circuits of size <= rank+1:
    # S is a circuit iff rank(S)=|S|-1 and every proper subset is independent.
    E = [v for t in I for v in t['ends']]
    k = len(E)
    parent = list(range(k))
    def root(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    # elementary approach: e and f in same component iff some circuit contains both;
    # find circuits as minimal dependent sets via: for each element e and each
    # independent set S not containing e with e in span(S), the unique circuit in S+e.
    # It suffices to use, for every basis built by many different orders, the
    # fundamental circuits; here: all orders given by rotations of E (k bases).
    for start in range(k):
        order = E[start:] + E[:start]
        idx = list(range(start, k)) + list(range(0, start))
        basis = {}   # lead bit -> (vector, mask over original indices)
        for pos, v in zip(idx, order):
            mask = 1 << pos
            while v:
                h = v.bit_length() - 1
                if h not in basis:
                    basis[h] = (v, mask); break
                bv, bm = basis[h]; v ^= bv; mask ^= bm
            if not v:
                members = [j for j in range(k) if b(mask, j)]
                for j in members:
                    ra, rb = root(members[0]), root(j)
                    if ra != rb: parent[rb] = ra
    comp = [root(i) for i in range(k)]
    nodes = sorted(set(comp))
    edges = set()
    for p in range(len(I)):
        c = [comp[3*p + j] for j in range(3)]
        if len(set(c)) < 3: return False, 'loop'
        for x, y in [(c[0],c[1]), (c[0],c[2]), (c[1],c[2])]:
            edges.add((min(x,y), max(x,y)))
    adj = {v: set() for v in nodes}
    for x, y in edges: adj[x].add(y); adj[y].add(x)
    order = sorted(nodes, key=lambda v: -len(adj[v]))
    col = {}
    def rec(i):
        if i == len(order): return True
        v = order[i]
        for c in range(3):
            if all(col.get(w) != c for w in adj[v]):
                col[v] = c
                if rec(i + 1): return True
                del col[v]
        return False
    return rec(0), len(nodes)

images = []
for line in open(sys.argv[1]):
    if line.startswith('n=3 dim=3 pointcond=1 mixed=1'):
        images.append([int(x) for x in line.split('basis')[1].split()])
print("images with augmented rank 11:", len(images))
total = 0
for B in images:
    T = omega_types(B)
    full = [I for I in combinations(T, 11) if rank([t['row'] for t in I]) == 11]
    stats = {}
    bt_nodes = 0
    for I in full:
        er = rank([v for t in I for v in t['ends']])
        cr = rank([v for t in I for v in t['ends']] + [t['cls'] for t in I]) - er
        okb, nodes = colour_backtrack(I)
        bt_nodes += nodes
        okm, info = colour_matroid(I)
        assert okb == okm
        key = (er, cr, okb, info if not okm else None)
        stats[key] = stats.get(key, 0) + 1
    total += len(full)
    print(f"image {B}: omega types {len(T)}, 11-subsets {sum(1 for _ in combinations(range(len(T)),11))}, "
          f"full rank {len(full)}, backtracking nodes {bt_nodes}")
    for key in sorted(stats, key=str):
        print("   (endpoint rank, class rank, colourable, matroid obstruction/#components):", key, stats[key])
print("full-rank lists in total:", total)
