"""H3a (pi' = 4, (0,1,1), theta = 1, all active Omega in the plane L) and the bookkeeping
for H3b, H4 at m = 14 (standard library only, binary linear algebra on Python ints).

Block 1  tau and W (exhaustive at a small right width n = 3, random at n = 10):
         - Pi(tau(e)) = 0, tau(e) = (a,0)(x)(0,b) + (0,a)(x)(b,0) for e = a (x) b;
         - no nonzero rank-one tensor of A^2 (x) X^2 lies in tau(E)   (exhaustive, n = 3);
         - W cap tau(E) = tau(L (x) K) for W = L^2 (x) K^2              (random, n = 3 and 10).
Block 2  completion lemma: for random independent rank-one sets S in W = L^2 (x) K_f^2
         (dim L = 2, dim K_f = 10) the construction of the report (section 2.2) gives a set of
         |S| + 2d rank-one tensors whose span contains tau(L (x) K_f), with
         d = 20 - (|S| - dim Pi(span S)); so R(<2,2,10>) <= 40 - |S| + 2 dim Pi(span S).
Block 3  B^E cap (L (x) X) lies in L (x) K_f, and (id (x) f E)(b) = E((f (x) id) b) on B^E,
         for random binary surjective E: X -> A (x) M (dim X = 14, dim M = 4) and random
         aligned pure paths P (x) w (E(w) in P (x) M).  Counter-check: one non-aligned path
         must be detected.
Block 4  the counts: H3a for every split (i, o), sum dim X_c and kappa_out, with and without
         the completion lemma, at m = 13 (control) and m = 14; H3b rows -> coupling bounds;
         H4 (h = 5) budget.

Usage: python3 h3a.py [--kosten-eins | --nur-spannen]
  --kosten-eins   counter-check: a completion is (wrongly) charged one product instead of two
  --nur-spannen   counter-check: only the old criterion "products span the preimage"
Both counter-checks must change the output of block 4.
"""
import sys
import random


# ---------------------------------------------------------------- binary linear algebra
def reduce_vec(v, basis):
    for b in basis:
        v = min(v, v ^ b)
    return v


def add_to_basis(basis, v):
    v = reduce_vec(v, basis)
    if v:
        basis.append(v)
        basis.sort(reverse=True)
        return True
    return False


def rank(vectors):
    basis = []
    for v in vectors:
        add_to_basis(basis, v)
    return len(basis)


def span_basis(vectors):
    basis = []
    for v in vectors:
        add_to_basis(basis, v)
    return basis


def in_span(basis, v):
    return reduce_vec(v, basis) == 0


# ---------------------------------------------------------------- tensors
# A = F_2^3 (ints < 8), right space F_2^n (ints < 2^n).
# A tensor in A^2 (x) X^2 has four blocks T[s][s'] in A (x) X (left slot s, right slot s').
# Block (s, s') sits at bit offset ((2 s + s') * 3 * n); inside a block, A-coordinate i and
# X-coordinate j sit at bit i * n + j.
def outer(a, x, n):
    t = 0
    for i in range(3):
        if a >> i & 1:
            t |= x << (i * n)
    return t


def block(t, s, s2, n):
    return (t >> ((2 * s + s2) * 3 * n)) & ((1 << (3 * n)) - 1)


def put(blk, s, s2, n):
    return blk << ((2 * s + s2) * 3 * n)


def product(p, q, x, y, n):
    return (put(outer(p, x, n), 0, 0, n) | put(outer(p, y, n), 0, 1, n)
            | put(outer(q, x, n), 1, 0, n) | put(outer(q, y, n), 1, 1, n))


def tau(e, n):
    return put(e, 0, 1, n) | put(e, 1, 0, n)


def Pi(t, n):
    b00, b01, b10, b11 = (block(t, 0, 0, n), block(t, 0, 1, n), block(t, 1, 0, n), block(t, 1, 1, n))
    c0, c1, c2 = b00, b11, b00 ^ b01 ^ b10 ^ b11
    return c0 | (c1 << (3 * n)) | (c2 << (6 * n))


def tensor_rank_le1(e, n):
    """e in A (x) X: True if e has tensor rank <= 1."""
    rows = [(e >> (i * n)) & ((1 << n) - 1) for i in range(3)]
    return rank(rows) <= 1


def block1():
    ok = True
    n = 3
    # Pi(tau(e)) = 0 and the two-term formula, all e = a (x) b
    for a in range(1, 8):
        for b in range(1, 1 << n):
            e = outer(a, b, n)
            two = product(a, 0, 0, b, n) ^ product(0, a, b, 0, n)
            if Pi(tau(e, n), n) != 0 or two != tau(e, n):
                ok = False
    # no rank-one tensor in tau(E): tau(E) = { t : blocks 00 = 11 = 0, 01 = 10 }
    cnt = 0
    for u in range(1, 64):  # left vector in A^2 = (p, q)
        p, q = u & 7, u >> 3
        for v in range(1, 1 << (2 * n)):
            x, y = v & ((1 << n) - 1), v >> n
            t = product(p, q, x, y, n)
            cnt += 1
            if t and Pi(t, n) == 0:
                ok = False
    print("block 1: Pi(tau)=0 and tau(a(x)b) as two products: checked; rank-one tensors tested:", cnt,
          "none in tau(E):", ok)
    # W cap tau(E) = tau(L (x) K): random L (plane) and K
    rnd = random.Random(1)
    ok2 = True
    for n, trials in ((3, 30), (10, 10)):
        for _ in range(trials):
            L = span_basis([rnd.randrange(1, 8), rnd.randrange(1, 8)])
            if len(L) != 2:
                continue
            k = rnd.randrange(1, n + 1)
            K = span_basis([rnd.randrange(1, 1 << n) for _ in range(k)])
            Lel = [a for a in range(1, 8) if in_span(L, a)]
            # W spanned by products (p,q)(x)(x,y) with p, q in L, x, y in K
            gensW = []
            for s in range(2):
                for s2 in range(2):
                    for a in L:
                        for x in K:
                            gensW.append(put(outer(a, x, n), s, s2, n))
            Wb = span_basis(gensW)
            tauE = span_basis([tau(outer(1 << i, 1 << j, n), n) for i in range(3) for j in range(n)])
            # intersection dimension: dim W + dim tauE - dim (W + tauE)
            inter = len(Wb) + len(tauE) - rank(Wb + tauE)
            tauLK = rank([tau(outer(a, x, n), n) for a in L for x in K])
            if inter != tauLK or tauLK != 2 * len(K) or len(Lel) != 3:
                ok2 = False
    print("block 1: W cap tau(E) = tau(L (x) K) on random instances:", ok2)
    return ok and ok2


# ---------------------------------------------------------------- block 2
def block2(cost_two=True):
    """Completion lemma on random rank-one sets S in W = L^2 (x) K^2, L = <e1,e2>, K = F_2^10."""
    n = 10
    rnd = random.Random(2)
    Lp = [1, 2, 3]
    ok = True
    lines = []
    for trial in range(60):
        # S: random mixture of pair members (both members of a pure path), single products,
        # 'packets' (three Y with a common point) and Omega-type products; keep independent ones.
        S = []
        basis = []

        def add(t):
            if t and add_to_basis(basis, t):
                S.append(t)

        for _ in range(rnd.randrange(0, 10)):  # pure paths: both pair members
            a, x = rnd.choice(Lp), rnd.randrange(1, 1 << n)
            c = rnd.randrange(3)
            if c == 0:
                add(product(a, a, x, 0, n)); add(product(a, 0, x, x, n))
            elif c == 1:
                add(product(a, a, 0, x, n)); add(product(0, a, x, x, n))
            else:
                add(product(a, 0, 0, x, n)); add(product(0, a, x, 0, n))
        for _ in range(rnd.randrange(0, 12)):  # Omega-type
            p, q = rnd.sample(Lp, 2)
            add(product(p, q, rnd.randrange(1 << n), rnd.randrange(1 << n), n))
        for _ in range(rnd.randrange(0, 6)):  # Y-type
            a = rnd.choice(Lp)
            u = rnd.choice([(a, a), (a, 0), (0, a)])
            add(product(u[0], u[1], rnd.randrange(1 << n), rnd.randrange(1 << n), n))
        j = rank([Pi(t, n) for t in S])
        # E_W = { e in L (x) K : tau(e) in span S }; computed as the kernel of Pi on span S
        # (tau(E) cap span S = tau(E_W)); dimension |S| - j.
        dimEW = len(S) - j
        d = 2 * n - dimEW
        # completions: rank-one a (x) b completing E_W in L (x) K; each gives tau(a(x)b) = 2 products
        # E_W as a set of e: find the tau-part of span S by Gaussian elimination on Pi-images
        pairs = [(Pi(t, n), t) for t in S]
        # eliminate Pi part
        kern = []
        rows = []
        for pv, t in pairs:
            for (bp, bt) in rows:
                if pv ^ bp < pv:
                    pv ^= bp
                    t ^= bt
            if pv:
                rows.append((pv, t))
                rows.sort(reverse=True)
            else:
                kern.append(t)
        EW = span_basis([block(t, 0, 1, n) for t in kern])  # tau(e) has block 01 = e
        if len(EW) != dimEW:
            ok = False
        comp = []
        cur = list(EW)
        for a in Lp:
            for i in range(n):
                e = outer(a, 1 << i, n)
                if add_to_basis(cur, e):
                    comp.append(e)
        if len(comp) != d:
            ok = False
        T = list(S)
        for e in comp:
            # e = a (x) b; split tau(e) into its two rank-one products
            T.append(put(e, 0, 1, n))  # (a,0)(x)(0,b)
            T.append(put(e, 1, 0, n))  # (0,a)(x)(b,0)
        Tb = span_basis(T)
        covered = all(in_span(Tb, tau(outer(a, 1 << i, n), n)) for a in (1, 2) for i in range(n))
        used = len(S) + (2 if cost_two else 1) * len(comp)
        formula = 40 - len(S) + 2 * j
        if not covered or used != formula:
            ok = False
        lines.append((len(S), j, d, used, formula, covered))
    print("block 2: completion lemma, 60 random sets S: all covered and count = 40 - |S| + 2j:", ok)
    print("block 2: sizes (|S|, j, d) of the first five:", [(s, j, d) for s, j, d, *_ in lines[:5]])
    return ok


# ---------------------------------------------------------------- block 3
def block3(counter=False):
    """B^E cap L(x)X in L (x) K_f on random aligned models (dim X = 14, dim M = 4)."""
    n = 14
    rnd = random.Random(3)
    ok_all = True
    detected = False
    for trial in range(40):
        # E: X -> A (x) M, a 12 x 14 binary matrix of rank 12; columns = images of basis vectors.
        while True:
            cols = [rnd.randrange(1 << 12) for _ in range(n)]
            if rank(cols) == 12:
                break

        def Eval(w):
            r = 0
            for j in range(n):
                if w >> j & 1:
                    r ^= cols[j]
            return r  # A (x) M as 12 bits: point coordinate i, M-coordinate k at bit 4 i + k

        # preimages of P (x) M: brute force over the 2^14 vectors once
        table = {}
        for w in range(1 << n):
            table.setdefault(Eval(w), []).append(w)

        def PM(P, m):
            r = 0
            for i in range(3):
                if P >> i & 1:
                    r |= m << (4 * i)
            return r

        f = rnd.randrange(1, 8)  # functional on A, L = ker f
        fof = lambda P: bin(P & f).count("1") & 1
        pts = list(range(1, 8))
        gens = []
        for c in range(3):
            for _ in range(rnd.randrange(6, 10)):
                P = rnd.choice(pts)
                m = rnd.randrange(16)
                w = rnd.choice(table[PM(P, m)])
                gens.append((P, w))
        if counter and trial == 0:
            # one non-aligned path: E(w) not in P (x) M
            P = next(P for P in pts if fof(P))
            w = next(w for w in range(1, 1 << n) if Eval(w) & ~PM(P, 15))
            gens.append((P, w))
        # elements of A (x) X: 3 n bits, point coordinate i at bit i n
        def AX(P, w):
            return outer(P, w, n)

        def f_id(t):  # (f (x) id)
            r = 0
            for i in range(3):
                if f >> i & 1:
                    r ^= (t >> (i * n)) & ((1 << n) - 1)
            return r

        def id_fE(t):  # (id (x) f E): A (x) X -> A (x) M, M = 4 bits per point coordinate
            r = 0
            for i in range(3):
                row = (t >> (i * n)) & ((1 << n) - 1)
                e = Eval(row)
                fe = 0
                for i2 in range(3):
                    if f >> i2 & 1:
                        fe ^= (e >> (4 * i2)) & 15
                r |= fe << (4 * i)
            return r

        BE = span_basis([AX(P, w) for P, w in gens])
        # identity on generators: (id (x) f E)(P (x) w) = E(f(P) w) = E((f (x) id)(P (x) w))
        ident = all(id_fE(AX(P, w)) == Eval(f_id(AX(P, w))) for P, w in gens)
        # B^E cap L (x) X: kernel of f (x) id on B^E
        rows = []
        kern = []
        for b in BE:
            v, t = f_id(b), b
            for (bv, bt) in rows:
                if v ^ bv < v:
                    v ^= bv
                    t ^= bt
            if v:
                rows.append((v, t))
                rows.sort(reverse=True)
            else:
                kern.append(t)
        inside = all(id_fE(t) == 0 for t in kern)
        good = ident and inside
        if counter and trial == 0:
            detected = not good
        elif not good:
            ok_all = False
    if counter:
        print("block 3 counter-check (non-aligned path) detected:", detected)
        return detected
    print("block 3: 40 random aligned models: identity (id (x) fE) = E (f (x) id) on B^E and "
          "B^E cap L(x)X in L(x)K_f:", ok_all)
    return ok_all


# ---------------------------------------------------------------- block 4
def block4(mode):
    def hk(n):
        return -(-7 * n // 2)

    print("block 4: H3a counts")
    for m in (13, 14):
        r = 5 * m - 1
        dimV = 2 * m - 1
        beta = dimV - 4
        omega = r - 2 * beta - 6
        kf = m - 4
        print("m=%d beta=%d Omega=%d dimK_f=%d R(<2,2,%d>)>=%d" % (m, beta, omega, kf, kf, hk(kf)))
        for i in range(8, beta - m + 1):
            o = beta - i
            for sx in range(m, o + 1):
                for eps in range(0, o - sx + 1):
                    for kout in range(8, m + 1):
                        S = 2 * i + 6 + (omega - kout)
                        j = i + 4 + eps
                        pre = 2 * kf + (beta - sx) + 4
                        if mode == "nur-spannen":
                            val = S if S == pre else None
                        else:
                            per = 1 if mode == "kosten-eins" else 2
                            d = 2 * kf - (S - j)
                            val = S + per * d
                        if val is None:
                            res = "kein Schluss (spannt nicht)"
                        elif val < hk(kf):
                            res = "Widerspruch (%d < %d)" % (val, hk(kf))
                        else:
                            res = "kein Widerspruch (%d >= %d)" % (val, hk(kf))
                        print("  (i,o)=(%d,%d) sum dim X_c=%d eps=%d kappa_out=%d |S|=%d j=%d urbild=%d  %s"
                              % (i, o, sx, eps, kout, S, j, pre, res))
    print("block 4: H3b rows (theta = 1, beta = 23, delta = (1,2,2) with c0 first) -> coupling bounds")
    rows = [
        ("voll c0 / billig d", (10, 7, 6), ("voll", "billig", "keine")),
        ("billig c0 / billig d", (10, 7, 6), ("billig", "billig", "keine")),
        ("billig c0 / billig d", (9, 8, 6), ("billig", "billig", "keine")),
        ("billig c0 / billig d", (9, 7, 7), ("billig", "billig", "keine")),
    ]
    delta = (1, 2, 2)
    for name, b, typ in rows:
        u = []
        for c in range(3):
            dimD = b[c] + delta[c]
            kpart = 2 if typ[c] == "billig" else 0
            u.append(dimD - kpart)
        extra = ""
        if typ[0] == "voll":
            extra = " -> voll: ubar <= %d; Modell = H2 (a) mit (8,7,11) bis auf Farbtausch" % (u[0] - 6)
        print("  %-22s beta=%s u<=%s sum=%d%s" % (name, b, tuple(u), sum(u), extra))
    for b0 in range(9, 12):
        for b1 in range(6, 12):
            b2 = 23 - b0 - b1
            if b2 < 6 or b1 > b2:
                continue
            u = (b0 + 1 - 4, b1 + 2, b2 + 2)
            print("  billig c0 zweimal (k != k')  beta=%s u<=%s sum=%d" % ((b0, b1, b2), u, sum(u)))
    print("block 4: H4, case h = 5: 3h - dim U >= 15 - (m) at m = 13, 14:",
          [(m, 15 - m) for m in (13, 14)], "; active contribution at most 1")


def main(argv):
    if "--kosten-eins" in argv:
        block4("kosten-eins")
        return
    if "--nur-spannen" in argv:
        block4("nur-spannen")
        return
    ok = block1() and block2() and block3() and block3(counter=True)
    block4("normal")
    if not ok:
        print("FEHLER in einem Prüfblock")
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
