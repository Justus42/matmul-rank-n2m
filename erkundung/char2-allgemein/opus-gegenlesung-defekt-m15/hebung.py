"""Independent recomputation of Dot's lift (section 5) for the quotient models with h = 1 and h = 3.

Input: the model register quotient-register.json that Dot's run.sh writes (marked frames and marked
right values in U = F_2^j).  For each model and each allocation of the h new basis vectors of
X = U (+) F_2^h to points (d_1 of them in colour 1, d_2 in colour 2, nondecreasing), the program
searches for L = 16 - N unmarked Omega-places (P, Q, R; u + v, u, v) with u in G_{Q,1}, v in
G_{R,2}, Q != R, P = Q + R.  It uses fewer conditions than lift.py:

  (a) in colour 0 each unmarked value adds a new direction at its point (12 - r_0^T = L, report sec. 5);
  (b) dim W_0 <= w_0 (monotone), and dim W_0 = w_0 at the end;
  (c) the 16 classes stay independent modulo all endpoints (monotone); the ordinary endpoints are
      inserted in full beforehand, as in lift.py;
  (d) at the end: endpoint rank 29, endpoints plus classes 45.

It does not use S2, the defect point count s, the point filter, or Dot's enumeration of W_0
extension spaces.  Shared with lift.py is only the input register.
"""
import json
import os
import sys
from itertools import combinations_with_replacement

M = 15
# counter-check: with --no-classes the class conditions (c) and the final rank 45 are dropped;
# the search must then reach complete leaves, otherwise it would be empty for a trivial reason
NO_CLASSES = "--no-classes" in sys.argv


def ten(P, x):
    return sum(x << (a * M) for a in range(3) if (P >> a) & 1)


class Basis:
    def __init__(self, other=None):
        self.p = dict(other.p) if other else {}

    def add(self, v):
        while v:
            h = v.bit_length() - 1
            if h in self.p:
                v ^= self.p[h]
            else:
                self.p[h] = v
                return True
        return False

    def contains(self, v):
        while v:
            h = v.bit_length() - 1
            if h not in self.p:
                return False
            v ^= self.p[h]
        return True

    def __len__(self):
        return len(self.p)


def spanset(vs):
    s = {0}
    for v in vs:
        s |= {x ^ v for x in s}
    return s


def run(row, stats):
    fr, vs, j, N = row["fr"], row["vs"], row["j"], row["N"]
    R, W = row["R"], row["W"]
    L = 16 - N
    rT = [len(Basis_from([ten(f[c], v[c]) for f, v in zip(fr, vs)])) for c in range(3)]
    d = [R[1] - rT[1], R[2] - rT[2]]
    assert d[0] + d[1] == M - j
    hits = 0
    for a1 in combinations_with_replacement(range(1, 8), d[0]):
        for a2 in combinations_with_replacement(range(1, 8), d[1]):
            stats["allocations"] += 1
            G = {}
            for f, v in zip(fr, vs):
                for c in range(3):
                    G.setdefault((f[c], c), []).append(v[c])
            new = {1: a1, 2: a2}
            for c in (1, 2):
                for i, P in enumerate(new[c]):
                    G.setdefault((P, c), []).append(1 << (j + i + (d[0] if c == 2 else 0)))
            Gs = {k: spanset(v) for k, v in G.items()}
            marked0 = {P: Basis_from(G.get((P, 0), [])) for P in range(1, 8)}
            cand = []
            for Q in range(1, 8):
                for Rr in range(1, 8):
                    if Q == Rr:
                        continue
                    P = Q ^ Rr
                    for u in Gs.get((Q, 1), {0}) - {0}:
                        for v in Gs.get((Rr, 2), {0}) - {0}:
                            x = u ^ v
                            if x and not marked0[P].contains(x):
                                cand.append((P, Q, Rr, x, u, v))
            cand.sort()
            stats["candidates"] += len(cand)
            E = Basis()
            for f, v in zip(fr, vs):
                E.add(ten(f[0], v[0]))
            for (P, c), sp in Gs.items():
                if c in (1, 2):
                    for x in sp:
                        E.add(ten(P, x))
            EC = Basis(E)
            if not all(EC.add(ten(f[0], v[1])) for f, v in zip(fr, vs)) and not NO_CLASSES:
                continue
            W0 = Basis_from([v[0] for v in vs])

            def dfs(start, E, EC, W0, loc, need):
                if need == 0:
                    stats["leaves"] += 1
                    if NO_CLASSES:
                        return len(E) == 29 and len(W0) == W[0]
                    return len(E) == 29 and len(EC) == 45 and len(W0) == W[0]
                for i in range(start, len(cand) - need + 1):
                    P, Q, Rr, x, u, v = cand[i]
                    lb = loc.get(P) or marked0[P]
                    if lb.contains(x):
                        continue
                    W1 = Basis(W0)
                    W1.add(x)
                    if len(W1) > W[0]:
                        continue
                    E1, EC1 = Basis(E), Basis(EC)
                    e = ten(P, x)
                    if E1.add(e) != EC1.add(e) and not NO_CLASSES:
                        continue
                    if len(E1) > 29 or len(E1) + need - 1 < 29:
                        continue
                    if not EC1.add(ten(P, u)) and not NO_CLASSES:
                        continue
                    nl = Basis(lb)
                    nl.add(x)
                    loc2 = dict(loc)
                    loc2[P] = nl
                    if dfs(i + 1, E1, EC1, W1, loc2, need - 1):
                        return True
                return False

            if dfs(0, E, EC, W0, {}, L):
                hits += 1
                if not NO_CLASSES:
                    print("HIT", row["profile"], N, j, a1, a2, flush=True)
    return hits


def Basis_from(vs):
    b = Basis()
    for v in vs:
        b.add(v)
    return b


def one(row):
    from collections import Counter
    stats = Counter()
    hits = run(row, stats)
    return "model %s N=%d j=%d h=%d: %s, hits %d" % (row["profile"], row["N"], row["j"], M - row["j"],
                                                    dict(sorted(stats.items())), hits), hits


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    path = args[0] if args else "quotient-register.json"
    jobs = int(args[1]) if len(args) > 1 else 4
    only_h = int(args[2]) if len(args) > 2 else None
    rows = json.load(open(path))
    seen, todo = set(), []
    for row in rows:
        if M - row["j"] > 3 or (only_h is not None and M - row["j"] != only_h):
            continue
        # the colour permutation is already part of the frames; the defect size s is not used here
        key = json.dumps([row["profile"], row["fr"], row["vs"]], sort_keys=True)
        if key not in seen:
            seen.add(key)
            todo.append(row)
    todo.sort(key=lambda r: (M - r["j"], r["profile"], json.dumps(r["fr"]), json.dumps(r["vs"])))
    if jobs > 1:
        from multiprocessing import Pool
        with Pool(jobs) as pool:
            res = pool.map(one, todo, chunksize=1)
    else:
        res = [one(r) for r in todo]
    total = 0
    for line, hits in res:
        print(line)
        total += hits
    print("models %d, total hits %d%s" % (len(todo), total, " (without class conditions)" if NO_CLASSES else ""))
    if NO_CLASSES:
        return 0 if total > 0 else 1
    return 0 if total == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
