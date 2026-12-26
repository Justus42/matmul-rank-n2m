"""H6, pi'=2, theta>=2: generate the binary rows (label type, Y placement, colour budgets).

Each output row is a necessary datum for an actual binary configuration; it is
not claimed to be realisable.  Conventions as in chatgpt-14-3-h6/arith.py:
D = F_2^2 with classes 1,2,3; Y references are the first 2-u basis classes.
"""
from itertools import product
import sys

SPACES = (frozenset([0]), frozenset([0, 1]), frozenset([0, 2]), frozenset([0, 3]), frozenset(range(4)))

def dim(s): return len(s).bit_length() - 1
def coset(K, a): return min(a ^ x for x in K)
def support(K, a): return tuple(c for c in range(3) if a not in K[c])

def f(j):  # Lemma S: beta_c <= f(w_c)
    if j == 0: return 0
    return {12: 22, 13: 24, 14: 27}.get(j, 2 * j - 1)

def labmap(K):
    """Linear coding D -> T_c = D/K_c inside {0,1,2,3}."""
    if dim(K) == 0: return [0, 1, 2, 3]
    if dim(K) == 2: return [0, 0, 0, 0]
    return [0 if a in K else 1 for a in range(4)]

def options(B, K, O, u, j):
    """(Q) and Lemma S per colour, as arith.py.options, returning (w,t,Q)."""
    dc = 2 - dim(K)
    for w in range(1, min(B, 14) + 1):
        if B > f(w): continue
        for t in range(dc + 1):
            if w + t > 14 or 3 * (w + t) - B + u + j < O: continue
            for Q in SPACES:
                if not K <= Q: continue
                rg = 2 - dim(Q)
                if (t == 0 and rg != 0) or (t > 0 and not (t <= rg <= dc)): continue
                yield (w, t, Q)

def types(u):
    ys = tuple(range(1, 3 - u))
    for K in product(SPACES, repeat=3):
        if K[0] & K[1] & K[2] != {0}: continue
        ds = tuple(2 - dim(k) for k in K)
        theta = sum(ds) - 2
        if theta < 2: continue
        ss = {a: support(K, a) for a in range(1, 4)}
        if any(len(ss[a]) < 2 or (a in ys and len(ss[a]) != 2) for a in (1, 2)): continue
        if any(len(ss[a]) < 2 for a in (1, 2, 3)): continue
        bad = False
        for a in (1, 2, 3):
            if len(ss[a]) == 1:
                c = ss[a][0]
                if any(coset(K[c], a) == coset(K[c], b) for b in (1, 2)): bad = True
        if bad: continue
        yield K, ds, theta, ys

def rows():
    out = []
    for u in (0, 1, 2):
        O = 17 + u
        for K, ds, theta, ys in types(u):
            js = tuple(sum(a in K[c] for a in ys) for c in range(3))
            nulls = {a: [c for c in range(3) if a in K[c]][0] for a in ys}
            lab = [labmap(K[c]) for c in range(3)]
            cm = [lab[0][d] | lab[1][d] << 2 | lab[2][d] << 4 for d in range(4)]
            if u == 0: places = [(1, 1), (1, 2)]
            elif u == 1: places = [(1,)]
            else: places = [()]
            sameY = u == 0 and nulls[1] == nulls[2]
            tname = "same Y null" if sameY else "different Y null" if u == 0 else "one Y" if u == 1 else "no Y"
            opts = {}
            for c in range(3):
                for B in range(1, 25):
                    opts[c, B] = list(options(B, K[c], O, u, js[c]))
            for pl in places:
                nat = [0, 0, 0]
                for a, P in zip(ys, pl):
                    for c in range(3):
                        l = lab[c][a]
                        if l: nat[c] |= 1 << (3 * (P - 1) + l - 1)
                seen = set()
                for B0 in range(1, 24):
                    for B1 in range(1, 25 - B0):
                        B = (B0, B1, 25 - B0 - B1)
                        if min(B) <= 0: continue
                        ol = [opts[c, B[c]] for c in range(3)]
                        if any(not l for l in ol): continue
                        for V in product(*ol):
                            if sum(v[0] for v in V) < 14: continue
                            col = []
                            for c in range(3):
                                w, t, Q = V[c]
                                Dc = B[c] + ds[c]
                                gap = B[c] - w
                                trans = 0
                                for l in (1, 2, 3):
                                    pre = [a for a in range(4) if lab[c][a] == l]
                                    if pre and not any(a in Q for a in pre): trans |= 1 << l
                                pb = 2 if gap == 0 else 3 if gap == 1 else 7
                                col.append((Dc, gap, trans, pb))
                            key = tuple(col)
                            if key in seen: continue
                            seen.add(key)
                            out.append((u, theta, O, tname, tuple(tuple(sorted(k)) for k in K), pl, cm, nat, col, B, tuple(v[:2] for v in V)))
    return out

if __name__ == "__main__":
    R = rows()
    from collections import Counter
    cnt = Counter((r[0], r[1], r[3], tuple(sorted(2 - dim(frozenset(k)) for k in r[4]))) for r in R)
    for k, v in sorted(cnt.items()): print("#", k, v, file=sys.stderr)
    big = sum(1 for r in R if max(c[0] for c in r[8]) >= 15)
    print("# rows", len(R), "with some D_c>=15:", big, file=sys.stderr)
    for i, r in enumerate(R):
        u, theta, O, tname, K, pl, cm, nat, col, B, wt = r
        print(i, u, theta, O, len(pl), *pl, *cm, *nat, *[x for c in col for x in c])
