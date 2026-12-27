# Independent checks for colsearch.py (report opus-14-3-h6-punktrelation-rest).
# 1. DI test: rank of the tensors c (x) n equals 2 dim span(c)  <=>  there is no linear
#    h: A -> A with h(c_j) in l_j for all members and h(c_j) not in <Q> for some member
#    (the definition of D-injectivity on (A/Q) (x) C, lifted to A).  Brute force over all
#    512 linear maps, on random groups and on all groups with at most three members.
# 2. Re-check of survivor lists written by colsearch.py (lines 'T <types>'): every listed
#    type set is tested again with the brute-force DI and an independent span computation.
import sys, random
from itertools import product, combinations
sys.path.insert(0, __import__('os').path.dirname(__file__))
import colsearch as C

def lin(M, v):
    w = 0
    for a in range(3):
        if v >> a & 1: w ^= M[a]
    return w
MAPS = list(product(range(8), repeat=3))
def line(p, q): return {0, p, q, p ^ q}
def di_brute(Q, members):
    # members: list of (column c, line set l) with Q in l
    for M in MAPS:
        ok = True; nz = False
        for c, l in members:
            x = lin(M, c)
            if x not in l: ok = False; break
            if x not in (0, Q): nz = True
        if ok and nz: return False
    return True
def di_tensor(members):
    mem = []
    for c, l in members:
        p, q = sorted(l - {0})[:2]
        mem.append((c, C.NF[(p, q)]))
    return C.di_ok(mem)

def part1(seed, n):
    rnd = random.Random(seed); bad = 0; cnt = [0, 0]
    def one(Q, members):
        nonlocal bad
        a, b = di_brute(Q, members), di_tensor(members)
        cnt[a] += 1
        if a != b: bad += 1
    for Q in range(1, 8):
        opts = [(c, frozenset(line(Q, x))) for c in range(8) for x in range(1, 8) if x != Q and x < (Q ^ x)]
        for k in (1, 2, 3):
            for mem in combinations(opts, k):
                one(Q, list(mem))
    for _ in range(n):
        Q = rnd.randrange(1, 8)
        mem = []
        for _ in range(rnd.randrange(1, 9)):
            x = rnd.choice([y for y in range(1, 8) if y != Q])
            mem.append((rnd.randrange(8), frozenset(line(Q, x))))
        one(Q, mem)
    print('DI check: groups tested %d, DI holds %d, DI fails %d, disagreements %d' % (cnt[0] + cnt[1], cnt[1], cnt[0], bad))
    return bad == 0

def span(vs):
    s = {0}
    for v in vs:
        s |= {x ^ v for x in s}
    return s
def dimspan(vs): return len(span(vs)).bit_length() - 1

def check_set(sig, d, T, budget, relmin):
    # T: list of (p, q, c, colprime); returns tuple of verdicts
    res = {}
    for colour in (0, 1, 2):
        okc = True; cost = 0
        pts = sig if colour == 0 else range(1, 8)
        for P in pts:
            if colour == 0: mem = [(cp, line(p, q)) for p, q, c, cp in T if p == P]
            elif colour == 1: mem = [(c, line(p, q)) for p, q, c, cp in T if q == P]
            else: mem = [(c, line(p, q)) for p, q, c, cp in T if p ^ q == P]
            dd = dimspan([x for x, _ in mem])
            if colour == 0 and dd > d[P]: okc = False
            cost += dd
            if not di_brute(P, mem): okc = False
        res['DI%d' % colour] = okc
        res['cost%d' % colour] = cost
    res['budget'] = res['cost1'] + res['cost2'] <= budget
    res['rel'] = len(sig) + len({p for p, q, c, cp in T if p not in sig}) >= relmin
    # admissibility of types
    res['types'] = all((p in sig) or (c == p and cp == 0) for p, q, c, cp in T)
    return res

if __name__ == '__main__':
    if sys.argv[1] == 'di':
        sys.exit(0 if part1(int(sys.argv[2]), int(sys.argv[3])) else 1)
    # survivors file
    budget = int(sys.argv[3]); relmin = int(sys.argv[4])
    n = 0; allok = 0; falsified_only = 0
    for ln in open(sys.argv[2]):
        if not ln.startswith('T '): continue
        key, T = eval(ln[2:])
        sig = {P for P, dd, u in key}; d = {P: dd for P, dd, u in key}
        r = check_set(sig, d, T, budget, relmin)
        n += 1
        if all(r[k] for k in ('DI0', 'DI1', 'DI2', 'budget', 'rel', 'types')): allok += 1
    print('survivor sets re-checked %d, all conditions hold %d' % (n, allok))
