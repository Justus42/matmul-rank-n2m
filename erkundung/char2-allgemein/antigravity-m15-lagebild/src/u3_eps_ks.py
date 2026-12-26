"""Independent Python verification for two m=15 eliminations (zero shared code with C++):
1. Profile 15.10, k_H=15, (3,1,2), eps=2, u=3, dim K0=1:
   All 24 models of T=(8,5152,32768), B*=27, sigma=1 are excluded by KS (rank(s_tau) <= 3),
   including all Y products (graph pairs, triples, singletons -> Y_all == Y_pair verified).
2. Profile 15.10, k_H=14, (4,2,2), eps=0, u=4, dim K0=1:
   Independent check of rows 0 (B*=27) and 15, 23, 28, 35 (the four B*=26 R4-tight cases).
Flags:
  --false-u4    relax KS rank bound from 3 to 4 on T=(8,5152,32768) (must find survivors, exit 7)
"""
import sys

def xor(xs):
    a = 0
    for x in xs:
        a ^= x
    return a

def par(x):
    return x.bit_count() & 1

def red(x, B):
    for k in sorted(B, reverse=True):
        if (x >> k) & 1:
            x ^= B[k]
    return x

def add(B, x):
    x = red(x, B)
    if not x:
        return False
    B[x.bit_length() - 1] = x
    return True

def basis(xs):
    B = {}
    for x in xs:
        add(B, x)
    return B

def pe(p, e):
    return xor(e << (6 * i) for i in range(3) if (p >> i) & 1)

def ax(p, b):
    return xor(b << (18 * i) for i in range(3) if (p >> i) & 1)

def square(p, e):
    return ax(p, pe(p, e))

def cross(a, b):
    return sum(
        ((((a >> ((i + 1) % 3)) & 1) * ((b >> ((i + 2) % 3)) & 1))
         ^ (((b >> ((i + 1) % 3)) & 1) * ((a >> ((i + 2) % 3)) & 1))) << i
        for i in range(3)
    )

def tensor(a, b, x, y):
    return xor(
        z << (36 * (3 * j + i) + 18 * k)
        for j, p in enumerate((a, b))
        for i in range(3) if (p >> i) & 1
        for k, z in enumerate((x, y))
    )

def eps(raw):
    out = [0, 0, 0]
    while raw:
        i = (raw & -raw).bit_length() - 1
        raw ^= 1 << i
        j, p = divmod(i // 36, 3)
        k, z = divmod(i % 36, 18)
        for v, (v0, v1) in enumerate(((1, 0), (0, 1), (1, 1))):
            if (v0, v1)[j] and (v1, v0)[k]:
                out[v] ^= 1 << (18 * p + z)
    return xor(w << (54 * v) for v, w in enumerate(out))

def sigsum(ev):
    mask = (1 << 54) - 1
    return (ev & mask) ^ ((ev >> 54) & mask) ^ ((ev >> 108) & mask)

def tau(w):
    return xor(
        tensor(1 << p, 0, (w >> (18 * p)) & ((1 << 18) - 1), 0)
        ^ tensor(0, 1 << p, 0, (w >> (18 * p)) & ((1 << 18) - 1))
        for p in range(3)
    )

def wof(raw):
    mask = (1 << 18) - 1
    return xor(((raw >> (36 * p)) & mask) << (18 * p) for p in range(3))

def restricted_kernel(pairs):
    B = {}
    out = []
    for x, y in pairs:
        while x:
            k = x.bit_length() - 1
            if k not in B:
                B[k] = (x, y)
                break
            v, w = B[k]
            x ^= v
            y ^= w
        if not x:
            out.append(y)
    return out

def all_y_prods(p, e):
    z = pe(p, e)
    return [
        tensor(p * (a & 1), p * ((a >> 1) & 1), z * (b & 1), z * ((b >> 1) & 1))
        for a in (1, 2, 3) for b in (1, 2, 3)
    ]

def pair_y_prods(p, e):
    K = ((0, 1), (1, 0), (1, 1))
    z = pe(p, e)
    out = []
    for v in range(3):
        i0, i1 = [i for i in range(3) if i != v]
        out.append(tensor(p * K[i0][0], p * K[i0][1], z * K[i1][1], z * K[i1][0]))
        out.append(tau(square(p, e)))
    return out

def check_u3_eps_ks(models_path, u_bound=3):
    lines = open(models_path).read().splitlines()
    # Verify Y_all == Y_pair across all 11 table representatives.
    seen = set()
    for l in lines:
        a, b, c = map(str.strip, l.strip().split('|'))
        head = list(map(int, a.split()))
        T = tuple(map(int, b.split()))
        plane = int(c.split()[1])
        key = (head[0], head[1], T, plane != 0)
        if key in seen:
            continue
        seen.add(key)
        def xok(bb):
            return all(not par(bb & t) for t in T)
        L = [[]] + [[e for e in range(64) if xok(pe(p, e))] for p in range(1, 8)]
        bp = basis(y for p in range(1, 8) for e in L[p] for y in pair_y_prods(p, e))
        ba = basis(y for p in range(1, 8) for e in L[p] for y in all_y_prods(p, e))
        assert len(bp) == len(ba) == 4 * head[0]
        assert all(red(y, bp) == 0 for y in ba.values())
    print(f"Y_ALL_EQ_Y_PAIR tables={len(seen)} ok")

    b27_lines = [l for l in lines if l.startswith('27 3 ') and int(l.split()[-1]) != 0]
    assert len(b27_lines) == 24
    killed = 0
    max_good = 0
    hist = {}
    for l in b27_lines:
        a, b, c = map(str.strip, l.strip().split('|'))
        head = list(map(int, a.split()))
        T = list(map(int, b.split()))
        plane = int(c.split()[1])
        Bs, c_const, fi, *pvec = head
        assert Bs == 27 and c_const == 3 and T == [8, 5152, 32768] and plane != 0
        pfull = [0] * c_const + pvec
        pp = [sum(((v >> i) & 1) << g for g, v in enumerate(pfull)) for i in range(3)]
        def xok(bb):
            return all(not par(bb & t) for t in T)
        L = [[]] + [[e for e in range(64) if xok(pe(p, e))] for p in range(1, 8)]
        P = basis(square(p, e) for p in range(1, 8) for e in L[p])
        assert len(P) == Bs
        P3 = basis(w << (54 * v) for w in P.values() for v in range(3))
        Q = []
        opts = []
        for a_ in range(1, 8):
            for b_ in range(1, 8):
                if a_ == b_:
                    continue
                N = cross(a_, b_)
                os_list = []
                for e in range(64):
                    x, y = pe(b_, e), pe(a_, e)
                    if e and xok(x) and xok(y):
                        raw = tensor(a_, b_, x, y)
                        assert red(eps(raw), P3) == 0
                        Q.append(raw)
                    if par(N & (plane.bit_length() - 1)):
                        continue
                    x = pe(a_, pp[2]) ^ pe(b_, e)
                    y = pe(a_, e ^ pp[1]) ^ pe(b_, pp[0])
                    if xok(x) and xok(y):
                        os_list.append(tensor(a_, b_, x, y))
                if os_list:
                    es = {red(eps(z), P3) for z in os_list}
                    assert len(es) == 1
                    opts.append((N, next(iter(es)) | (N << 162), os_list[0]))
        assert len(opts) == 12
        Y = [y for p in range(1, 8) for e in L[p] for y in all_y_prods(p, e)]
        R = basis(Y + Q)
        X = restricted_kernel((sum(par((1 << i) & t) << j for j, t in enumerate(T)), 1 << i) for i in range(18))
        assert len(X) == 15
        tar = [tau(ax(p, x)) for p in (1, 2, 4) for x in X]
        tr = basis(red(x, R) for x in tar)
        treds = [red(z, R) for _, _, z in opts]
        good = 0
        for mask in range(1 << len(opts)):
            sel = [i for i in range(len(opts)) if (mask >> i) & 1]
            if len(sel) < len(tr):
                continue
            sig = basis(opts[i][1] for i in sel)
            if len(sig) > u_bound:
                continue
            rr = basis(treds[i] for i in sel)
            if any(red(x, rr) for x in tr.values()):
                continue
            good += 1
        if good == 0:
            killed += 1
        max_good = max(max_good, good)
        hist[good] = hist.get(good, 0) + 1
    print(f"U3_EPS_KS u_bound={u_bound} models=24 killed={killed} max_good={max_good} hist={sorted(hist.items())}")
    return killed == 24

def gm(x, y):
    return (x if y & 1 else 0) ^ (((x << 1) ^ (7 if x & 2 else 0)) if y & 2 else 0)

def pe_f4(p):
    return (1 if p & 1 else 0) ^ (2 if p & 2 else 0) ^ (3 if p & 4 else 0)

def find_rel(T, poly):
    out = []
    for u in range(1, 1 << (2 * len(T))):
        r = [0] * 18
        for i, t in enumerate(T):
            for j in range(18):
                if (t >> j) & 1:
                    r[j] ^= (u >> (2 * i)) & 3
        if all((gm(r[6 * i + 3], pe_f4(poly[0])) ^ gm(r[6 * i + 4], pe_f4(poly[1])) ^ gm(r[6 * i + 5], pe_f4(poly[2]))) == 0 for i in range(3)):
            out.append(r)
    assert len(out) == 3
    return out[0]

def eval_col(x, g):
    return sum(((x >> (6 * i + g)) & 1) << i for i in range(3))

def dot4(A, b):
    return xor(A[i] for i in range(3) if (b >> i) & 1)

def compute_xi(a, b, x0, x1, R):
    # x0 = rho_0 (coeff of z0 in rho), x1 = rho_1 (coeff of z1 in rho)
    l = [((a >> i) & 1) ^ (((b >> i) & 1) * 2) for i in range(3)]
    k = next(i for i in range(3) if l[i])
    iv = {1: 1, 2: 3, 3: 2}[l[k]]
    g = [0, 0, 0]
    for j in range(6):
        eta = gm(iv, ((x0 >> (6 * k + j)) & 1) ^ (((x1 >> (6 * k + j)) & 1) * 2))
        for i in range(3):
            g[i] ^= gm(R[6 * i + j], eta)
    xi = dot4(g, b)
    assert dot4(g, a) == gm(2, xi)
    return xi

def verify_r3h_subset(direct4_path):
    rows = open(direct4_path).read().splitlines()
    for ridx in (0, 15, 23, 28, 35):
        parts = rows[ridx].split()
        Bs = int(parts[0])
        ps = int(parts[1])
        mask = int(parts[2])
        T = [int(parts[3]), int(parts[4]), int(parts[5])]
        poly = (ps & 7, (ps >> 3) & 7, ps >> 6)
        Rrel = find_rel(T, poly)
        def xok(bb):
            return all(not par(bb & t) for t in T)
        X = restricted_kernel((sum(par((1 << i) & t) << j for j, t in enumerate(T)), 1 << i) for i in range(18))
        assert len(X) == 15
        pure_vecs = []
        L = [[]]
        for p in range(1, 8):
            lp = [e for e in range(1, 64) if xok(pe(p, e))]
            L.append(lp)
            for e in lp:
                pure_vecs.append(square(p, e))
        Pstar = basis(pure_vecs)
        assert len(Pstar) == Bs
        P3 = basis(w << (54 * v) for w in Pstar.values() for v in range(3))
        Qraw = []
        opts = []
        for a in range(1, 8):
            for b in range(1, 8):
                if a == b:
                    continue
                N = cross(a, b)
                # Build linear system on (x0, x1) in F2^36 (x0 in low 18, x1 in high 18).
                # Note: tensor(a, b, x1, x0) matches swaprows convention in direct.cpp!
                eqs = []
                w_eq = [0] * 27
                for g in range(6):
                    for k in range(9):
                        eq = 0
                        for j in range(36):
                            x0 = (1 << j) & ((1 << 18) - 1)
                            x1 = (1 << j) >> 18
                            y0, y1 = eval_col(x0, g), eval_col(x1, g)
                            W = (cross(a, y0), cross(a, y1) ^ cross(b, y0), cross(b, y1))
                            if (W[k // 3] >> (k % 3)) & 1:
                                eq |= 1 << j
                        if g < 3:
                            eqs.append(eq)
                        else:
                            w_eq[(g - 3) * 9 + k] = eq
                pattern = 0
                for i in range(3):
                    for k in range(3):
                        if (poly[i] >> k) & 1:
                            pattern |= N << (9 * i + 3 * k)
                chi = 0
                if pattern:
                    i0 = (pattern & -pattern).bit_length() - 1
                    chi = w_eq[i0]
                    for j in range(27):
                        if j != i0:
                            eqs.append(w_eq[j] ^ (chi if (pattern >> j) & 1 else 0))
                else:
                    eqs.extend(w_eq)
                for t in T:
                    eqs.append(t)
                    eqs.append(t << 18)
                ker = restricted_kernel((sum(par((1 << j) & e) << i for i, e in enumerate(eqs)), 1 << j) for j in range(36))
                rep = next((v for v in ker if par(chi & v)), 0)
                for v in ker:
                    if par(chi & v):
                        v ^= rep
                    x0, x1 = v & ((1 << 18) - 1), v >> 18
                    raw = tensor(a, b, x1, x0)
                    assert red(eps(raw), P3) == 0
                    assert compute_xi(a, b, x0, x1, Rrel) == 0
                    Qraw.append(raw)
                if rep:
                    x0, x1 = rep & ((1 << 18) - 1), rep >> 18
                    feat = N | (compute_xi(a, b, x0, x1, Rrel) << 3)
                    if (mask >> feat) & 1:
                        raw = tensor(a, b, x1, x0)
                        sig = red(eps(raw), P3) ^ (feat << 162)
                        opts.append((feat, sig, raw))
        Y = [y for p in range(1, 8) for e in L[p] for y in pair_y_prods(p, e)]
        Rstar = basis(Y + Qraw)
        tar = [tau(ax(p, x)) for p in (1, 2, 4) for x in X]
        tr = basis(red(x, Rstar) for x in tar)
        oreds = [red(o[2], Rstar) for o in opts]
        ks = 0
        r4 = 0
        max_r4_sum = 0
        pure_ok_total = 0
        for m in range(1 << len(opts)):
            sel = [i for i in range(len(opts)) if (m >> i) & 1]
            if len(sel) < len(tr):
                continue
            sb = basis(opts[i][1] for i in sel)
            if len(sb) > 4:
                continue
            rr = basis(oreds[i] for i in sel)
            if any(red(x, rr) for x in tr.values()):
                continue
            ks += 1
            # Build O0 = Qraw + ker(sig on sel)
            ker_s = restricted_kernel((opts[sel[i]][1], 1 << i) for i in range(len(sel)))
            O0 = list(Qraw) + [xor(opts[sel[i]][2] for i in range(len(sel)) if (c >> i) & 1) for c in ker_s]
            W0 = basis(restricted_kernel((eps(o), wof(o)) for o in O0))
            S0 = basis(sigsum(eps(o)) for o in O0)
            Dmax = len(basis(list(Pstar.values()) + list(W0.values())))
            if Dmax + len(S0) > max_r4_sum:
                max_r4_sum = Dmax + len(S0)
            if Dmax + len(S0) < 45:
                continue
            r4 += 1
            pure_ok_total += 1
        print(f"PY_ROW row={ridx} B={Bs} ps={ps} opts={len(opts)} tr={len(tr)} ks={ks} max_r4_sum={max_r4_sum} r4={r4}")
        assert r4 == 0

def main():
    models_path = sys.argv[1]
    direct4_path = sys.argv[2]
    false_u4 = "--false-u4" in sys.argv[3:]
    if false_u4:
        ok = check_u3_eps_ks(models_path, u_bound=4)
        sys.exit(0 if ok else 7)
    ok = check_u3_eps_ks(models_path, u_bound=3)
    assert ok
    verify_r3h_subset(direct4_path)
    print("PY_ALL_OK")

if __name__ == "__main__":
    main()
