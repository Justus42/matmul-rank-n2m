"""Independent Python reference implementation of the width-zero Brent test
for saturated H6 (s_* = 0, kappa0 = 12) at u = 0, u = 1, and u = 2.

Uses explicit 84-column GF(2) row matrices and nullspace computation (no
column-pivot shortcut or precomputed remainders) to cross-check brent_u12.cpp.
"""
import sys

def rank(vs):
    piv = {}
    for v in vs:
        while v:
            b = v.bit_length() - 1
            if b in piv: v ^= piv[b]
            else: piv[b] = v; break
    return len(piv)

def echelon_full(vs):
    piv = {}
    for v in vs:
        while v:
            b = v.bit_length() - 1
            if b in piv: v ^= piv[b]
            else: piv[b] = v; break
    for b in sorted(piv):
        for bb in piv:
            if bb != b and (piv[bb] >> b & 1): piv[bb] ^= piv[b]
    return piv

def nullspace(rows, n):
    piv = echelon_full(rows)
    out = []
    for f in range(n):
        if f in piv: continue
        v = 1 << f
        for b, r in piv.items():
            if r >> f & 1: v |= 1 << b
        out.append(v)
    return out

def par(v): return v.bit_count() & 1

def ten(a, v):
    t = 0
    for j in range(3):
        if a >> j & 1: t |= v << (14 * j)
    return t

def parse_model(line):
    p = line.strip().split(' | ')
    T = [(int(s[0]), int(s[1]), int(s[0]) ^ int(s[1])) for s in p[3].split()]
    groups = []
    for g in p[4].split():
        c, pt = int(g[0]), int(g[1])
        bs = [int(x) for x in g[3:].split(',')]
        groups.append((c, pt, bs))
    xs = [int(x) for x in p[5].split()]
    ys = [int(x) for x in p[6].split()]
    return T, groups, xs, ys

def setup(T, groups, xs, ys):
    BE = []
    annB = []
    for c in range(3):
        Bc = [ten(pt, w) for cc, pt, bs in groups if cc == c for w in bs]
        annB.append(nullspace(Bc, 42))
        BE.extend(Bc)
    for i in range(12):
        BE.append(ten(T[i][1], xs[i]))
    Qs = nullspace(BE, 42)
    assert len(Qs) == 5
    return annB, Qs

def yr(nc, c):
    if c == nc: return 0
    if nc == 2: return 1 if c == 0 else 2
    if nc == 0: return 2 if c == 1 else 3
    return 1 if c == 0 else 3

def ref_vec(R, c, ab, j):
    if R[0] == 'Y':
        _, P, nc = R
        m = yr(nc, c)
        lp = P if (m >> ab & 1) else 0
        ql = P if (nc != 1) else 0
        return lp, ql
    else:
        _, p, q = R
        ls = (p, q, p ^ q)
        if ab == 0:
            lp = ls[c] if c in (0, 2) else 0
        else:
            lp = ls[c] if c in (1, 2) else 0
        return lp, q

def key_graph(annB, Qs, refs, p, q, t):
    rows = []
    ls = (p, q, p ^ q)
    for c in range(3):
        for f in annB[c]:
            r = 0
            for j in range(14):
                vx = ten(ls[c], 1 << j) if c in (0, 2) else 0
                vy = ten(ls[c], 1 << j) if c in (1, 2) else 0
                if par(f & vx): r |= 1 << j
                if par(f & vy): r |= 1 << (14 + j)
            for kk in range(2):
                if not (t >> kk & 1): continue
                for ab in range(2):
                    for j in range(14):
                        lp, _ = ref_vec(refs[kk], c, ab, j)
                        if lp and par(f & ten(lp, 1 << j)):
                            r |= 1 << (28 + 28 * kk + 14 * ab + j)
            if r: rows.append(r)
    ns = nullspace(rows, 84)
    out = []
    for v in ns:
        u = v >> 28
        e = 0
        for j in range(14):
            if (v >> j & 1) ^ (v >> (14 + j) & 1):
                tj = ten(q, 1 << j)
                for fi, qf in enumerate(Qs):
                    if par(qf & tj): e ^= 1 << fi
        for kk in range(2):
            if not (t >> kk & 1): continue
            for ab in range(2):
                for j in range(14):
                    if v >> (28 + 28 * kk + 14 * ab + j) & 1:
                        _, ql = ref_vec(refs[kk], 0, ab, j)
                        if ql:
                            tj = ten(ql, 1 << j)
                            for fi, qf in enumerate(Qs):
                                if par(qf & tj): e ^= 1 << fi
        out.append((u << 5) | e)
    return echelon_full(out)

def intersect(A, B):
    rows = [((v << 56) | v) for v in A.values()] + [(v << 56) for v in B.values()]
    p = echelon_full(rows)
    return echelon_full([v for b, v in p.items() if b < 56])

def red(piv, v):
    for b in sorted(piv, reverse=True):
        if v >> b & 1: v ^= piv[b]
    return v

def solve(annB, Qs, refs, target):
    keys, Gs = [], []
    sup_list = []
    for p in range(1, 8):
        for q in range(1, 8):
            if p == q: continue
            for t in (1, 2, 3):
                g = key_graph(annB, Qs, refs, p, q, t)
                if not any(v & 31 for v in g.values()): continue
                sup_list.extend(v & 31 for v in g.values())
                keys.append((p, q, t)); Gs.append(g)
    if rank(sup_list) < target: return 'sup', 0
    n = len(keys)
    Us = [echelon_full([v >> 5 for v in g.values() if v >> 5]) for g in Gs]
    Ms = [[v for v in g.values() if (v >> 5) == 0] for g in Gs]
    if rank([m for ms in Ms for m in ms]) >= target: return 'FOUND_U0', 0
    uid = {}; rep = []; members = []
    for i, U in enumerate(Us):
        k = tuple(sorted(U.values()))
        if k not in uid: uid[k] = len(rep); rep.append(i); members.append([])
        members[uid[k]].append(i)
    seen = set(); todo = []
    for i in rep:
        k = tuple(sorted(Us[i].values()))
        if k not in seen: seen.add(k); todo.append(Us[i])
    nfl = 0
    while todo:
        F = todo.pop(); nfl += 1
        Fb = list(F.values())
        I, J, H = [], [], []
        pot = []
        for gi, i0 in enumerate(rep):
            if all(red(Us[i0], b) == 0 for b in Fb):
                for i in members[gi]:
                    I.append(i)
                    pot.extend(Ms[i])
                    pot.extend(red(Gs[i], b << 5) & 31 for b in Fb)
            else:
                h = intersect(F, Us[i0])
                if not h: continue
                hb = list(h.values())
                for i in members[gi]:
                    pot.extend(Ms[i])
                    pot.extend(red(Gs[i], b << 5) & 31 for b in hb)
                J.append(i0); H.append(h)
        if rank(pot) < target: continue
        MI = [m for i in I for m in Ms[i]]
        MIe = echelon_full(MI)
        Ws = list(MI)
        for i in I:
            Ws.extend(red(Gs[i], b << 5) & 31 for b in Fb)
        if rank(Ws) >= target and F:
            if len(MIe) >= target: return 'FOUND_M', nfl
            tb = []
            for b in Fb:
                tv = 0
                for s, i in enumerate(I):
                    e = red(Gs[i], b << 5)
                    assert (e >> 5) == 0
                    for mb in sorted(MIe, reverse=True):
                        if e >> mb & 1: e ^= MIe[mb]
                    tv |= (e & 31) << (5 * s)
                tb.append(tv)
            ib = list(echelon_full(tb).values())
            d = len(ib)
            assert d <= 20
            mib = list(MIe.values())
            for mask in range(1, 1 << d):
                tv = 0
                for bit in range(d):
                    if mask >> bit & 1: tv ^= ib[bit]
                es = list(mib)
                for s in range(len(I)):
                    es.append((tv >> (5 * s)) & 31)
                if rank(es) >= target:
                    return 'FOUND', nfl
        for h in H:
            k = tuple(sorted(h.values()))
            if k not in seen: seen.add(k); todo.append(h)
    return 'excl', nfl

if __name__ == '__main__':
    fn = sys.argv[1]
    lines = open(fn).readlines()
    cases = [
        (5000, 'u1', (('Y', 1, 0), ('O', 1, 4)), 2),
        (5000, 'u1', (('Y', 1, 0), ('O', 1, 4)), 5),
        (15000, 'u2', (('O', 1, 2), ('O', 1, 7)), 2),
        (15000, 'u2', (('O', 1, 2), ('O', 1, 7)), 5),
        (0, 'u1', (('Y', 1, 2), ('O', 1, 2)), 5),
        (0, 'u2', (('O', 1, 2), ('O', 2, 3)), 5),
        (10000, 'u1', (('Y', 1, 0), ('O', 2, 3)), 3),
        (10000, 'u2', (('O', 1, 2), ('O', 3, 5)), 3),
    ]
    for ln, mode, ref_spec, tgt in cases:
        T, groups, xs, ys = parse_model(lines[ln])
        annB, Qs = setup(T, groups, xs, ys)
        r, nf = solve(annB, Qs, ref_spec, tgt)
        print(f'line={ln} {mode} refs={ref_spec} tgt={tgt} res={r}')
