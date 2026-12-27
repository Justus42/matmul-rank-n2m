# Independent checks for report opus-14-3-h6-rho-eins-rest (Python standard library only).
#
#   verify.py di W SEED COUNT
#       Lemma T' (injectivity of D on the column code, columns modulo W) three ways:
#       (a) brute force over all linear maps g: A -> A with g(W) = 0,
#       (b) rank of the tensors c (x) n together with W (x) Q^perp,
#       (c) the line form  sum_L dim V_L - dim cap V_L = 2 dim U  used by csp.cpp.
#       All groups with at most three members and COUNT random groups.
#   verify.py surv FILE W N RELMIN TOTAL
#       Re-check every line "S U0=.. U1=.. U2=.." of FILE: build the maximal type set from
#       its definition, test exact spans and DI by brute force (a), (R'), the capacity
#       conditions (K) and the total budget.  Prints how many lines pass all conditions.
import sys, random

PTS = range(1, 8)
def dot(a, b): return bin(a & b).count('1') & 1
def span(vs, base=1):
    m = base
    for v in vs:
        if not m >> v & 1:
            m |= sum(1 << (x ^ v) for x in range(8) if m >> x & 1)
    return m
def dim(m): return bin(m).count('1').bit_length() - 1
SUBS = [m for m in range(256) if m & 1 and all((m >> (a ^ b)) & 1 for a in range(8) for b in range(8) if m >> a & 1 and m >> b & 1)]
assert len(SUBS) == 16
def form(p, q):
    return [n for n in PTS if dot(n, p) == 0 and dot(n, q) == 0][0]
MAPS = []
for a in range(8):
    for b in range(8):
        for c in range(8):
            MAPS.append((a, b, c))
def ap(g, v):
    w = 0
    for i in range(3):
        if v >> i & 1: w ^= g[i]
    return w

def di_brute(Q, W, members):
    # members: list of (column c in A, form n); columns matter modulo W
    for g in MAPS:
        if any(ap(g, w) for w in range(8) if W >> w & 1): continue
        if any(dot(n, ap(g, c)) for c, n in members): continue
        if any(ap(g, c) not in (0, Q) for c, n in members): return False
    return True
def tensor(c, n):
    t = 0
    for a in range(3):
        if c >> a & 1: t |= n << (3 * a)
    return t
def rank(vs):
    piv = {}; r = 0
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; r += 1; break
    return r
def qperp(Q):
    b = []; sp = 1
    for n in PTS:
        if dot(n, Q) == 0 and not sp >> n & 1:
            b.append(n); sp = span([n], sp)
    return b
def di_rank(Q, W, members):
    U = span([c for c, n in members], W)
    ws = [w for w in PTS if W >> w & 1]
    wb = []; sp = 1
    for w in ws:
        if not sp >> w & 1: wb.append(w); sp = span([w], sp)
    t = [tensor(w, n) for w in wb for n in qperp(Q)] + [tensor(c, n) for c, n in members]
    return rank(t) == 2 * dim(U)
def di_lines(Q, W, members):
    U = span([c for c, n in members], W)
    lines = {}
    for c, n in members: lines.setdefault(n, []).append(c)
    vs = [span(lines.get(n, []), W) for n in PTS if dot(n, Q) == 0]
    assert len(vs) == 3
    cap = vs[0] & vs[1] & vs[2]
    dw = dim(W)
    return sum(dim(v) - dw for v in vs) - (dim(cap) - dw) == 2 * (dim(U) - dw)

def cmd_di(W, seed, count):
    rnd = random.Random(seed)
    groups = []
    for Q in PTS:
        lines = [n for n in PTS if dot(n, Q) == 0]
        opts = [(c, n) for c in range(8) for n in lines]
        for k in range(1, 4):
            def rec(start, cur):
                if len(cur) == k: groups.append((Q, list(cur))); return
                for i in range(start, len(opts)):
                    cur.append(opts[i]); rec(i + 1, cur); cur.pop()
            rec(0, [])
        for _ in range(count // 7):
            m = rnd.randint(1, 9)
            groups.append((Q, [rnd.choice(opts) for _ in range(m)]))
    dis = 0; yes = 0
    for Q, mem in groups:
        a = di_brute(Q, W, mem); b = di_rank(Q, W, mem); c = di_lines(Q, W, mem)
        if not (a == b == c): dis += 1
        yes += a
    print('W=%d groups %d injective %d not injective %d disagreements %d' % (W, len(groups), yes, len(groups) - yes, dis))

def rep(c, W): return min(c ^ w for w in range(8) if W >> w & 1)
def types(U0, U1, U2, W):
    T = []
    for p in PTS:
        for q in PTS:
            if q == p: continue
            r = p ^ q
            for c in range(8):
                if rep(c, W) != c: continue
                if not (U1[q] >> c & 1 and U2[r] >> c & 1): continue
                seen = set()
                for s in (0, 1):
                    cp = rep(c ^ (p if s else 0), W)
                    if cp in seen: continue
                    seen.add(cp)
                    if not U0[p] >> cp & 1: continue
                    if c == 0 and cp == 0: continue
                    T.append((p, q, c, cp))
    return T

def cmd_surv(fn, W, N, relmin, total):
    lines = [l for l in open(fn) if l.startswith('S ')]
    ok_all = 0
    free = bin(W).count('1') - 1
    dw = dim(W)
    for l in lines:
        f = dict(x.split('=') for x in l.split()[1:])
        U0 = [None] + [int(x) for x in f['U0'].split(',')]
        U1 = [None] + [int(x) for x in f['U1'].split(',')]
        U2 = [None] + [int(x) for x in f['U2'].split(',')]
        T = types(U0, U1, U2, W)
        good = True
        for X in PTS:
            for col, U, mem in ((1, U1[X], [(c, form(p, q)) for p, q, c, cp in T if q == X]),
                                (2, U2[X], [(c, form(p, q)) for p, q, c, cp in T if p ^ q == X]),
                                (0, U0[X], [(cp, form(p, q)) for p, q, c, cp in T if p == X])):
                if span([c for c, n in mem], W) != U or not di_brute(X, W, mem): good = False
        rel = {p for p, q, c, cp in T if c and not W >> p & 1}
        need = relmin - free
        spec = sum(1 for p in rel if U0[p] != W)
        k0 = sum(2 * (dim(U0[p]) - dw) for p in PTS) + max(0, need - spec)
        c1 = sum(dim(U1[x]) - dw for x in PTS); c2 = sum(dim(U2[x]) - dw for x in PTS)
        d0 = sum(dim(U0[x]) - dw for x in PTS)
        if len(rel) < need or k0 > N or 2 * c1 > N or 2 * c2 > N or d0 + c1 + c2 > total: good = False
        ok_all += good
    print('re-checked %d, all conditions hold %d' % (len(lines), ok_all))

if __name__ == '__main__':
    if sys.argv[1] == 'di':
        cmd_di(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif sys.argv[1] == 'surv':
        cmd_surv(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]))
    else:
        raise SystemExit('usage: verify.py di W SEED COUNT | surv FILE W N RELMIN TOTAL')
