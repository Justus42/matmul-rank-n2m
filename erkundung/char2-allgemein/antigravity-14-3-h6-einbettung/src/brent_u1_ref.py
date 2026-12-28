"""Independent Python reference for H6 u=1 width-zero Brent test with labels (Satz 1).

Implemented independently from src/brent_u1.cpp:
  - row-wise annihilators of B_c (42-bit integers),
  - full integer Gaussian nullspace over the 89-bit system (x, y, u, e),
  - exact flat-lattice search with Python integer Zassenhaus intersection.
"""
import sys

def par(x):
    return x.bit_count() & 1

def nullspace(rows, n):
    piv = {}
    for r in rows:
        for b in sorted(piv, reverse=True):
            if (r >> b) & 1:
                r ^= piv[b]
        if r:
            b = r.bit_length() - 1
            for c in list(piv):
                if (piv[c] >> b) & 1:
                    piv[c] ^= r
            piv[b] = r
    out = []
    for f in range(n):
        if f in piv:
            continue
        v = 1 << f
        for b, r in piv.items():
            if (r >> f) & 1:
                v |= 1 << b
        out.append(v)
    return out

def echelon_add(piv, v):
    while v:
        b = v.bit_length() - 1
        if b not in piv:
            piv[b] = v
            return True
        v ^= piv[b]
    return False

def ten(a, v):
    t = 0
    for j in range(3):
        if (a >> j) & 1:
            t |= v << (14 * j)
    return t

def parse_model(line, cp=(0, 1, 2)):
    parts = line.strip().split(' | ')
    T = []
    for tok in parts[3].split():
        p, q = int(tok[0]), int(tok[1])
        T.append((p, q, p ^ q))
    groups = []
    for g in parts[4].split():
        c, p = int(g[0]), int(g[1])
        bs = [int(x) for x in g[3:].split(',')]
        groups.append((c, p, bs))
    xs = [int(x) for x in parts[5].split()]
    Bc = [[], [], []]
    BE = []
    gdim = [[0] * 8 for _ in range(3)]
    for nc in range(3):
        oc = cp[nc]
        for c, p, bs in groups:
            if c == oc:
                gdim[nc][p] = len(bs)
                for w in bs:
                    v = ten(p, w)
                    Bc[nc].append(v)
                    BE.append(v)
    annB = [nullspace(Bc[c], 42) for c in range(3)]
    for i in range(12):
        BE.append(ten(T[i][1], xs[i]))
    Qs = nullspace(BE, 42)
    assert len(Qs) == 5
    return annB, Qs, gdim

def test_case_py(annB, Qs, gdim, ktype, P, Q0, Q1, keys, target=5, reduced_mod_k=False):
    if ktype == 0 and gdim[0][Q0] == 0:
        return 'noref'
    if ktype == 1 and gdim[1][Q1] == 0:
        return 'noref'
    if ktype == 2 and P != Q1 and gdim[1][Q1] == 0 and gdim[1][P ^ Q1] == 0:
        return 'noref'
    Q2 = Q0 ^ Q1
    # Variables for U0: 0..55 = (a1, b1, xref, yref)
    u0_rows = []
    if ktype == 0:
        for f in annB[0]:
            row = 0
            for j in range(14):
                if par(f & ten(Q0, 1 << j)):
                    row |= 1 << (28 + j)
            if row:
                u0_rows.append(row)
    elif ktype == 1:
        for f in annB[1]:
            row = 0
            for j in range(14):
                if par(f & ten(Q1, 1 << j)):
                    row |= 1 << (42 + j)
            if row:
                u0_rows.append(row)
    elif ktype == 2:
        for f in annB[1]:
            row = 0
            for j in range(14):
                if par(f & ten(P, 1 << j)):
                    row |= 1 << (14 + j)
                if par(f & ten(Q1, 1 << j)):
                    row |= 1 << (42 + j)
            if row:
                u0_rows.append(row)

    # K-reduced label mask per colour (optional cross-check mode)
    K_SETS = {
        0: (frozenset({0, 1, 2, 3}), frozenset({0}), frozenset({0})),
        1: (frozenset({0, 1}), frozenset({0, 2}), frozenset({0})),
        2: (frozenset({0, 1}), frozenset({0, 3}), frozenset({0})),
    }[ktype]

    def eff_t(t, c):
        if not reduced_mod_k:
            return t
        if t in K_SETS[c]:
            return 0
        if K_SETS[c] == frozenset({0}):
            return t
        if K_SETS[c] == frozenset({0, 1}):
            return t & 2
        if K_SETS[c] == frozenset({0, 2}):
            return t & 1
        if K_SETS[c] == frozenset({0, 3}):
            return 1 if t in (1, 2) else 0
        raise AssertionError

    Gs = []
    sup = {}
    for p, q, t in keys:
        if p == Q0 and q == Q1 and t == 2:
            continue
        rows = [r << 28 for r in u0_rows]
        l = (p, q, p ^ q)
        for c in range(3):
            tc = eff_t(t, c)
            for f in annB[c]:
                row = 0
                for j in range(14):
                    if c in (0, 2) and par(f & ten(l[c], 1 << j)):
                        row |= 1 << j
                    if c in (1, 2) and par(f & ten(l[c], 1 << j)):
                        row |= 1 << (14 + j)
                    if tc & 1:
                        if c == 2 and par(f & ten(P, 1 << j)):
                            row |= 1 << (28 + j)
                        if c in (1, 2) and par(f & ten(P, 1 << j)):
                            row |= 1 << (42 + j)
                    if tc & 2:
                        if c in (0, 2) and par(f & ten(Q0 if c == 0 else Q2, 1 << j)):
                            row |= 1 << (56 + j)
                        if c in (1, 2) and par(f & ten(Q1 if c == 1 else Q2, 1 << j)):
                            row |= 1 << (70 + j)
                if row:
                    rows.append(row)
        for fi, f in enumerate(Qs):
            row = 1 << (84 + fi)
            for j in range(14):
                if par(f & ten(q, 1 << j)):
                    row |= (1 << j) | (1 << (14 + j))
                if t & 1:
                    if par(f & ten(P, 1 << j)):
                        row |= (1 << (28 + j)) | (1 << (42 + j))
                if t & 2:
                    if par(f & ten(Q1, 1 << j)):
                        row |= (1 << (56 + j)) | (1 << (70 + j))
            rows.append(row)
        ns = nullspace(rows, 89)
        g = {}
        for v in ns:
            uv = (v >> 28) & ((1 << 56) - 1)
            ev = v >> 84
            echelon_add(g, (uv << 5) | ev)
        if not any(v & 31 for v in g.values()):
            continue
        for v in g.values():
            echelon_add(sup, v & 31)
        Gs.append(g)

    if len(sup) < target:
        return 'sup'

    def canon(piv):
        q = dict(piv)
        for b in sorted(q):
            for c in list(q):
                if c > b and ((q[c] >> b) & 1):
                    q[c] ^= q[b]
        return tuple(q[b] for b in sorted(q, reverse=True))

    def red(piv, v):
        while v:
            b = v.bit_length() - 1
            if b not in piv:
                return v
            v ^= piv[b]
        return 0

    def fred(piv, v):
        for b in sorted(piv, reverse=True):
            if (v >> b) & 1:
                v ^= piv[b]
        return v

    def inter(A, B):
        rows = [((a << 56) | a) for a in A.values()] + [(b << 56) for b in B.values()]
        p = {}
        for r in rows:
            echelon_add(p, r)
        out = {}
        for b, r in p.items():
            if b < 56:
                echelon_add(out, r)
        return out

    U = []
    Mk = []
    for g in Gs:
        up = {}
        mk = []
        for v in g.values():
            if v >> 5:
                echelon_add(up, v >> 5)
            else:
                mk.append(v)
        U.append(up)
        Mk.append(mk)
    Z = {}
    for mk in Mk:
        for v in mk:
            echelon_add(Z, v)
    if len(Z) >= target:
        return 'FOUND_U0'

    uid = {}
    rep = []
    mem = []
    for i, up in enumerate(U):
        c = canon(up)
        if c not in uid:
            uid[c] = len(rep)
            rep.append(i)
            mem.append([i])
        else:
            mem[uid[c]].append(i)
    seen = set()
    todo = []
    for i0 in rep:
        c = canon(U[i0])
        if c not in seen:
            seen.add(c)
            todo.append(U[i0])

    while todo:
        F = todo.pop()
        Fb = list(F.values())
        I = []
        H = []
        Pot = {}
        for gi, i0 in enumerate(rep):
            if all(red(U[i0], v) == 0 for v in Fb):
                for i in mem[gi]:
                    I.append(i)
                    if len(Pot) < target:
                        for v in Mk[i]:
                            echelon_add(Pot, v)
                        for b in Fb:
                            echelon_add(Pot, red(Gs[i], b << 5) & 31)
            else:
                h = inter(F, U[i0])
                if not h:
                    continue
                if len(Pot) < target:
                    hb = list(h.values())
                    for i in mem[gi]:
                        for v in Mk[i]:
                            echelon_add(Pot, v)
                        for b in hb:
                            echelon_add(Pot, red(Gs[i], b << 5) & 31)
                H.append(h)
        if len(Pot) < target:
            continue
        MI = {}
        for i in I:
            for v in Mk[i]:
                echelon_add(MI, v)
        Ws = dict(MI)
        for i in I:
            for b in Fb:
                echelon_add(Ws, red(Gs[i], b << 5) & 31)
        if len(Ws) >= target and F:
            if len(MI) >= target:
                return 'FOUND_M'
            tb = []
            for b in Fb:
                tup = 0
                for s, i in enumerate(I):
                    e = red(Gs[i], b << 5)
                    assert (e >> 5) == 0
                    tup |= (fred(MI, e) & 31) << (5 * s)
                tb.append(tup)
            ib = {}
            for t in tb:
                echelon_add(ib, t)
            ibl = list(ib.values())
            d = len(ibl)
            assert d <= 24
            for g in range(1, 1 << d):
                cur = 0
                for k in range(d):
                    if (g >> k) & 1:
                        cur ^= ibl[k]
                R = dict(MI)
                for s in range(len(I)):
                    if len(R) >= target:
                        break
                    echelon_add(R, (cur >> (5 * s)) & 31)
                if len(R) >= target:
                    return 'FOUND'
        for h in H:
            c = canon(h)
            if c not in seen:
                seen.add(c)
                todo.append(h)
    return 'excl'

def main():
    # CLI: brent_u1_ref.py models.txt cpp_bin
    import subprocess
    models_path, cpp_bin = sys.argv[1], sys.argv[2]
    models = [l for l in open(models_path) if l.strip()]
    allkeys = [(p, q, t) for p in range(1, 8) for q in range(1, 8) if p != q for t in (1, 2, 3)]
    for kt in (0, 1, 2):
        # Cross-check model 0 at target=2 (finds FOUND!) and model 10000 at target=5 (excl/sup/noref)
        for mi, tgt in ((0, 2), (10000, 5)):
            out = subprocess.check_output([cpp_bin, models_path, str(kt), str(mi), '37396', str(tgt), '--print-cases'], text=True)
            cpp = {}
            for line in out.splitlines():
                if line.startswith('SUMMARY'):
                    continue
                ps = line.split()
                perm = tuple(int(c) for c in ps[1].split('=')[1])
                P = int(ps[2].split('=')[1])
                Q = ps[3].split('=')[1]
                cpp[(perm, P, int(Q[0]), int(Q[1]))] = ps[4]
            founds = [(k, v) for k, v in cpp.items() if v.startswith('FOUND')]
            excls = [(k, v) for k, v in cpp.items() if v == 'excl']
            sups = [(k, v) for k, v in cpp.items() if v == 'sup']
            norefs = [(k, v) for k, v in cpp.items() if v == 'noref']
            peqq = [(k, v) for k, v in cpp.items() if k[1] == k[3]]
            sample = founds[:3] + excls[:3] + sups[:2] + norefs[:2] + peqq[:2]
            ann_cache = {}
            bad = 0
            for (perm, P, Q0, Q1), rcpp in sample:
                if perm not in ann_cache:
                    ann_cache[perm] = parse_model(models[mi], perm)
                annB, Qs, gdim = ann_cache[perm]
                rpy = test_case_py(annB, Qs, gdim, kt, P, Q0, Q1, allkeys, target=tgt, reduced_mod_k=False)
                rpy_red = test_case_py(annB, Qs, gdim, kt, P, Q0, Q1, allkeys, target=tgt, reduced_mod_k=True)
                if rpy != rcpp or rpy_red != rcpp:
                    print(f'MISMATCH kt={kt} m={mi} tgt={tgt} {perm} P={P} Q={Q0}{Q1} cpp={rcpp} py={rpy} py_red={rpy_red}')
                    bad += 1
            assert bad == 0
            print(f'REF_OK ktype={kt} model={mi} target={tgt} checked={len(sample)} found_in_sample={sum(1 for _, v in sample if v.startswith("FOUND"))} bad=0')

if __name__ == '__main__':
    main()
