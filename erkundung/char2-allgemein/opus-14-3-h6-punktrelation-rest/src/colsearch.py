# Exhaustive search over column configurations (report opus-14-3-h6-punktrelation-rest).
# Setting: u = 0, rho' = 1, kappa0 = 12, ker T = 0, saturated, point relation in colour 0.
# Points of A = F2^3 are 1..7, subspaces are 8-bit masks of their elements (bit 0 = zero vector).
# A "type" is (p, q, c, s): colour-0 point p, colour-1 point q, colour-2 point r = p^q,
# column c (in A), relation flag s.  Non-special p: c = p, s = 1 (relation member) or c = 0.
# Special p (in Sigma): any c, s; colour-0 column col' = c ^ (p if s else 0).
# Necessary conditions checked (all derived in the report):
#  (DI) for every group (colour c, point Q): the tensors col_j (x) n_j of its members span
#       U_Q (x) Q^perp, i.e. rank = 2 dim U_Q  (Lemma L restricted to the column code);
#  (B)  sum over colour-1 and colour-2 groups of dim U <= 24 - j - dim L0;
#  (C0) in a special group P: dim U0_P <= d_P, sum d_P = dim L0;
#  (R)  |Sigma| + #{non-special points carrying a relation member} >= 6.
# For fixed span assignments the conditions are monotone in the type set, so the maximal
# type set T_max(spans) is tested.  Every real configuration has a type set contained in
# T_max(its actual spans), which then passes all tests.  Size bounds (<= 12 inactives) are
# not used.
import sys
from itertools import combinations, product

PTS = range(1, 8)
SUBS = []
for m in range(256):
    if not m & 1: continue
    els = [x for x in range(8) if m >> x & 1]
    if all((m >> (a ^ b)) & 1 for a in els for b in els):
        SUBS.append(m)
assert len(SUBS) == 16
DIM = {m: bin(m).count('1').bit_length() - 1 for m in SUBS}
def span(vs):
    m = 1
    for v in vs:
        if not m >> v & 1:
            m |= sum(1 << (x ^ v) for x in range(8) if m >> x & 1)
    return m
def dot(a, b): return bin(a & b).count('1') & 1
def form_of_line(p, q):
    # n in A* (as vector, pairing dot) with kernel <p, q>
    for n in PTS:
        if dot(n, p) == 0 and dot(n, q) == 0: return n
def tensor(c, n):
    t = 0
    for a in range(3):
        if c >> a & 1: t |= n << (3 * a)
    return t
def rank(vecs):
    piv = {}
    r = 0
    for v in vecs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else:
                piv[h] = v; r += 1; break
    return r
NF = {(p, q): form_of_line(p, q) for p in PTS for q in PTS if p != q}

def di_ok(members):
    # members: list of (column, form); DI <=> rank of tensors = 2 dim span(columns)
    cols = [c for c, n in members if c]
    if not cols: return True
    d = DIM[span(cols)]
    return rank([tensor(c, n) for c, n in members if c]) == 2 * d

GL = []
def apply(M, v):
    w = 0
    for a in range(3):
        if v >> a & 1: w ^= M[a]
    return w
for a, b, c in product(PTS, PTS, PTS):
    if span([a, b, c]) == 255: GL.append((a, b, c))
assert len(GL) == 168
def gsub(M, m): return sum(1 << apply(M, x) for x in range(8) if m >> x & 1)

def colour0_data(D0):
    # all (Sigma -> (d, U0)) with sum d = D0, dim U0 <= d, up to GL3
    seen = set(); out = []
    for t in range(0, D0 + 1):
        for sig in combinations(PTS, t):
            for ds in product(range(1, D0 + 1), repeat=t):
                if sum(ds) != D0: continue
                for us in product(SUBS, repeat=t):
                    if any(DIM[u] > d for u, d in zip(us, ds)): continue
                    key = tuple(sorted(zip(sig, ds, us)))
                    can = min(tuple(sorted((apply(M, P), d, gsub(M, u)) for P, d, u in key)) for M in GL)
                    if can in seen: continue
                    seen.add(can); out.append(can)
    return out

def types_for(sig, U0, U1q, U2r, p, q):
    # admissible types for the ordered pair (p, q) given the spans
    r = p ^ q
    res = []
    if p not in sig:
        if U1q >> p & 1 and U2r >> p & 1: res.append((p, q, p, p * 0))   # col' = 0
        return res
    for c in range(8):
        if not (U1q >> c & 1 and U2r >> c & 1): continue
        for s in (0, 1):
            cp = c ^ (p if s else 0)
            if not U0[p] >> cp & 1: continue
            if c == 0 and cp == 0: continue
            res.append((p, q, c, cp))
    return res

def search(j, D0, verbose=False, falsify=None, extra=0, relmin=6, part=(0, 1)):
    B = 24 - j - D0 + extra
    stats = {'colour0': 0, 'U1': 0, 'leaves': 0, 'survivors': 0}
    surv = []
    for kidx, key in enumerate(colour0_data(D0)):
        if kidx % part[1] != part[0]: continue
        stats['colour0'] += 1
        if verbose: sys.stderr.write('key %s  stats %s\n' % (key, stats)); sys.stderr.flush()
        memo2 = {}
        sig = {P for P, d, u in key}
        U0 = {P: u for P, d, u in key}
        # colour-1 candidates per Q (optimistic: U2 = A)
        cand1 = {}
        for Q in PTS:
            lst = []
            for u in SUBS:
                mem = []
                for p in PTS:
                    if p == Q: continue
                    for (pp, qq, c, cp) in types_for(sig, U0, u, 255, p, Q):
                        mem.append((c, NF[(pp, qq)]))
                cols = [c for c, n in mem if c]
                if span(cols) != u: continue
                if falsify != 'noDI' and not di_ok(mem): continue
                lst.append(u)
            cand1[Q] = lst
        # enumerate colour-1 assignments with cost <= B - 3 (colour 2 costs >= 3 when the
        # columns span A; a smaller colour-2 cost is allowed here, we only use cost <= B)
        # colour 2 costs at least dim of the span of all columns, which equals the span of
        # all colour-1 spans; prune with cost1 + dim(span) <= B.
        def rec1(Q, U1, cost, sp):
            if Q == 8:
                yield dict(U1); return
            for u in cand1[Q]:
                c2 = cost + DIM[u]
                sp2 = span([x for x in range(8) if (sp | u) >> x & 1])
                if c2 + DIM[sp2] > B: continue
                U1[Q] = u
                yield from rec1(Q + 1, U1, c2, sp2)
            U1.pop(Q, None)
        for U1 in rec1(1, {}, 0, 1):
            # optimistic relation count
            relpts = {p for p in PTS if p not in sig for q in PTS if q != p and U1[q] >> p & 1}
            if len(sig) + len(relpts) < relmin: continue
            stats['U1'] += 1
            cost1 = sum(DIM[U1[Q]] for Q in PTS)
            # colour-2 candidates per R
            cand2 = {}
            for R in PTS:
                ck = (R,) + tuple(U1[p ^ R] for p in PTS if p != R)
                if ck in memo2:
                    cand2[R] = memo2[ck]; continue
                lst = []
                for u in SUBS:
                    mem = []; tys = []
                    for p in PTS:
                        if p == R: continue
                        q = p ^ R
                        for t in types_for(sig, U0, U1[q], u, p, q):
                            mem.append((t[2], NF[(p, q)])); tys.append(t)
                    cols = [c for c, n in mem if c]
                    if span(cols) != u: continue
                    if falsify != 'noDI' and not di_ok(mem): continue
                    lst.append((u, tys))
                cand2[R] = lst; memo2[ck] = lst
            def rec2(R, chosen, cost):
                if R == 8:
                    yield list(chosen); return
                for u, tys in cand2[R]:
                    c2 = cost + DIM[u]
                    if c2 > B: continue
                    chosen.append((u, tys))
                    yield from rec2(R + 1, chosen, c2)
                    chosen.pop()
            for ch in rec2(1, [], cost1):
                stats['leaves'] += 1
                T = [t for u, tys in ch for t in tys]
                ok = True
                # colour 1: actual spans and DI
                cost = sum(DIM[u] for u, _ in ch)
                for Q in PTS:
                    mem = [(c, NF[(p, q)]) for (p, q, c, cp) in T if q == Q]
                    if not mem: continue
                    u = span([c for c, n in mem if c])
                    cost += DIM[u]
                    if falsify != 'noDI' and not di_ok(mem): ok = False; break
                if not ok or cost > B: continue
                # colour 0: special groups, DI and rank
                for P in sig:
                    mem = [(cp, NF[(p, q)]) for (p, q, c, cp) in T if p == P]
                    u = span([cp for cp, n in mem if cp])
                    if DIM[u] > dict((x, d) for x, d, _ in key)[P]: ok = False; break
                    if falsify != 'noDI' and not di_ok(mem): ok = False; break
                if not ok: continue
                rel = {p for (p, q, c, cp) in T if p not in sig}
                k = (len(sig), len(rel))
                stats['maxrel'] = max(stats.get('maxrel', 0), len(rel))
                if len(sig) + len(rel) < relmin: continue
                stats['survivors'] += 1
                if len(surv) < 200: surv.append((key, T))
    return stats, surv

if __name__ == '__main__':
    # usage: colsearch.py j dimL0 [noDI|budget+K|relmin=K]  (the options falsify a condition)
    j, D0 = int(sys.argv[1]), int(sys.argv[2])
    fals = None; extra = 0; relmin = 6; part = (0, 1)
    for a in sys.argv[3:]:
        if a == 'noDI': fals = 'noDI'
        elif a.startswith('budget+'): extra = int(a[7:])
        elif a.startswith('relmin='): relmin = int(a[7:])
        elif a.startswith('part='): part = tuple(int(x) for x in a[5:].split('/'))
        else: raise SystemExit('unknown option ' + a)
    st, sv = search(j, D0, verbose=True, falsify=fals, extra=extra, relmin=relmin, part=part)
    print('j=%d dimL0=%d budget=%d relmin=%d DI=%s part=%d/%d' % (j, D0, 24 - j - D0 + extra, relmin, 'off' if fals else 'on', part[0], part[1]),
          ' '.join('%s=%d' % kv for kv in sorted(st.items())))
    for key, T in sv:
        print('T %r' % ((key, sorted(T)),))
