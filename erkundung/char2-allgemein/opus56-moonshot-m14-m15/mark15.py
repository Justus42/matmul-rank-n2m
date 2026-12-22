"""Marked one-relation test for straight binary schemes of length 5m-1, m = 14, 15.

Generalisation of erkundung/char2-allgemein/chatgpt-typ-3000/mark14.py (same
universal construction, same filters), with three additions needed at m = 15:

  * marked point sets H of size 3 or 4 in the exceptional colour 0;
  * optionally one marked colour-0 group whose marked values have rank
    len(group) - 2 (local kernel 2), needed when the local kernel sum is 4
    but only three colour-0 points are marked;
  * right quotients of every admissible dimension w_T (not only nullity <= 1),
    restricted by w_T >= N, D_T >= 2N - 1, w_T <= D_T - N + 1 and
    Lemma S: D_T <= r - 3 w_T - R(m - w_T).

Usage: python3 mark15.py control      (m = 14, must reproduce mark14.out lines)
       python3 mark15.py m15 [case]   (m = 15 cases)
Pure standard library.  All arithmetic is exact over F_2 (bit masks).
"""
import sys
from itertools import permutations, combinations
from collections import Counter


def red(B, v):
    for i in sorted(B, reverse=True):
        if v >> i & 1:
            v ^= B[i]
    return v


def add(B, v):
    v = red(B, v)
    if v:
        B[v.bit_length() - 1] = v
        return 1
    return 0


def basis(vs):
    B = {}
    for v in vs:
        add(B, v)
    return B


def kernel(vs):
    B = {}
    tags = {}
    out = []
    for i, w in enumerate(vs):
        t = 1 << i
        while w:
            j = w.bit_length() - 1
            if j in B:
                w ^= B[j]
                t ^= tags[j]
            else:
                B[j] = w
                tags[j] = t
                break
        if not w:
            out.append(t)
    return out


def xs(vals):
    x = 0
    for v in vals:
        x ^= v
    return x


def ten(p, v, n):
    return xs(v << (j * n) for j in range(3) if p >> j & 1)


def line(f):
    return tuple(sorted(f))


def norm(f):
    return next(p for p in range(1, 8) if all((t & p).bit_count() % 2 == 0 for t in f))


def tensordata(F, V, n):
    b = basis(ten(p, V[t][c], n) for t, f in enumerate(F) for c, p in enumerate(f))
    d = len(b)
    nc = sum(add(b, ten(f[1], V[t][0], n)) for t, f in enumerate(F))
    return d, nc


L = sorted({tuple(sorted((p, q, p ^ q))) for p, q in combinations(range(1, 8), 2)})
frames = [f for l in L for f in permutations(l)]

RANK = {0: 0, 1: 6, 2: 11}


def Rk(k):
    return RANK.get(k, 5 * k)


def subspaces(n, k):
    """All k-dimensional subspaces of F_2^n as reduced echelon bases (dict pivot->vec)."""
    if k == 0:
        yield {}
        return
    for piv in combinations(range(n), k):
        free = [j for j in range(n) if j not in piv]
        # reduced echelon form: vector with pivot p has free entries only at
        # free positions below p, zero at other pivots.
        slots = []
        for p in piv:
            slots.append([j for j in free if j < p])
        tot = sum(len(s) for s in slots)
        for mask in range(1 << tot):
            B = {}
            off = 0
            for p, s in zip(piv, slots):
                v = 1 << p
                for i, j in enumerate(s):
                    if mask >> (off + i) & 1:
                        v |= 1 << j
                off += len(s)
                B[p] = v
            yield B


def quotient(B, n):
    """Return a function mapping vectors of F_2^n to F_2^(n-k) modulo span(B)."""
    piv = sorted(B)
    coord = [i for i in range(n) if i not in B]

    def f(v):
        v = red(B, v)
        return sum(((v >> j) & 1) << i for i, j in enumerate(coord))
    return f


def run(m, rr, ww, H, extra=False, maxL1=1500, terminal=None):
    r = 5 * m - 1
    maxP = len(H)
    cnt = Counter()
    hist = Counter()
    data = []
    cand = [f for f in frames if f[0] in H]
    maxN = m + 1 - max(0, 6 - maxP)
    for N in range(9, maxN + 1):
        for fs in combinations(cand, N):
            if len(set(map(line, fs))) < 6:
                continue
            G = {}
            for t, f in enumerate(fs):
                for i, p in enumerate(f):
                    G.setdefault((i, p), []).append(t)
            S = tuple(sum(i == j for i, p in G) for j in range(3))
            if S[0] != maxP or min(map(len, G.values())) < 2 or sum(S) > N + 1:
                continue
            cnt['frame'] += 1
            K = kernel([sum(1 << j for j, g in enumerate(G.values()) if i in g) for i in range(N)])
            kap = len(K)
            unrestricted = len(basis(ten(norm(f), sum(((k >> i) & 1) << j for j, k in enumerate(K)), kap)
                                     for i, f in enumerate(fs)))
            if unrestricted + (m + 1 - N) < 9:
                cnt['normal'] += 1
                continue
            raw = lambda t, c: (1, 2, 3)[c] << (2 * t)
            Q = basis(xs(raw(t, c) for t in g) for (c, p), g in G.items())
            coord = [i for i in range(2 * N) if i not in Q]
            n = len(coord)

            def dense(v):
                v = red(Q, v)
                return sum(((v >> j) & 1) << i for i, j in enumerate(coord))
            V = [tuple(dense(raw(t, c)) for c in range(3)) for t in range(N)]
            if tensordata(fs, V, n)[1] != N:
                cnt['class'] += 1
                continue
            if n < N:
                cnt['dimension'] += 1
                continue
            # admissible right dimensions w_T
            DTmax = 3 * N - sum(S)
            # lower bound for D_T from the group sizes: every group has rank
            # >= ceil(len/2); a colour-0 group has rank len-1 (one group len-2 if extra)
            lows = [max(len(g) - 1, (len(g) + 1) // 2) if c == 0 else (len(g) + 1) // 2
                    for (c, p), g in G.items()]
            DTmin = max(2 * N - 1, sum(lows) - (1 if extra else 0))
            ws = [w for w in range(N, n + 1)
                  if DTmin <= DTmax and w <= DTmax - N + 1
                  and DTmin <= r - 3 * w - Rk(m - w)]
            if not ws:
                cnt['w-range'] += 1
                continue
            cnt['tested'] += 1

            def evalq(B, w, full):
                """Conditions on the right quotient by span(B).  full=False: only the
                conditions that are monotone under further quotients (lower bounds)."""
                q = quotient(B, n)
                R = [tuple(q(x) for x in t) for t in V]
                d = {(c, p): len(basis(R[t][c] for t in g)) for (c, p), g in G.items()}
                if any(2 * d[kk] < len(g) for kk, g in G.items()):
                    return None
                low = [len(g) - d[c, p] for (c, p), g in G.items() if c == 0]
                if any(x > (2 if extra else 1) for x in low):
                    return None
                ds = tuple(sum(v for (c, p), v in d.items() if c == i) for i in range(3))
                DT = sum(ds)
                if DT < 2 * N - 1:
                    return None
                td = tensordata(fs, R, w)
                if td[1] != N:
                    return None
                if not full:
                    # point-directness (td[0] == DT) is not monotone under further
                    # quotients, so it is not used to prune lines
                    if td[0] != DT:
                        cnt['lines-passing-only-without-directness'] += 1
                    return True
                if td[0] != DT:
                    return None
                if any(x < 1 for x in low):
                    return None
                if extra:
                    if sorted(low) != [1] * (maxP - 1) + [2]:
                        return None
                elif any(x != 1 for x in low):
                    return None
                if any(a > b + (i == 0) for i, (a, b) in enumerate(zip(ds, rr))):
                    return None
                widths = tuple(len(basis(x[c] for x in R)) for c in range(3))
                if any(x > ceil or x + (m + 1 - N) < ceil for x, ceil in zip(widths, ww)):
                    return None
                if any(w + ww[i] + ww[j] - widths[i] - widths[j] < m for i, j in combinations(range(3), 2)):
                    return None
                if DT > r - 3 * w - Rk(m - w) or N - 1 > DT - w:
                    return None
                return (N, w, ds, widths), R

            # quotient spaces: dimension 0, then 1 (all lines), then 2 (all planes
            # whose three lines pass the monotone conditions)
            L1 = None
            for w in sorted(ws, reverse=True):
                k = n - w
                if k == 0:
                    subs = [{}]
                elif k == 1:
                    subs = [{v.bit_length() - 1: v} for v in range(1, 1 << n)]
                else:
                    if L1 is None:
                        L1 = [v for v in range(1, 1 << n) if evalq({v.bit_length() - 1: v}, n - 1, False)]
                    if len(L1) > maxL1:
                        cnt['plane-quotients-deferred'] += 1
                        print('DEFERRED', m, H, N, n, w, len(L1), fs, flush=True)
                        continue
                    if k > 2:
                        cnt['codim>2-unhandled'] += 1
                        print('UNHANDLED', m, H, N, n, w, fs, flush=True)
                        continue
                    S1 = set(L1)
                    subs = []
                    for i, a in enumerate(L1):
                        for b in L1[i + 1:]:
                            c3 = a ^ b
                            if c3 > b and c3 in S1:
                                subs.append(basis([a, b]))
                for B in subs:
                    res = evalq(B, w, True)
                    if not res:
                        continue
                    key, R = res
                    hist[key] += 1
                    data.append((key, fs, R))
                    if terminal and terminal(key):
                        print('TERMINAL', m, H, key, fs, R, flush=True)
    print(m, rr, ww, H, 'extra' if extra else '', dict(cnt), sorted(hist.items()), flush=True)
    surv = Counter(k for k in hist.elements() if qlemma(m, rr, ww, k))
    print('  after (Q):', sorted(surv.items()), flush=True)
    out = [(k, fs, R) for k, fs, R in data if qlemma(m, rr, ww, k)]
    if out and SURV is not None:
        for k, fs, R in out:
            SURV.append({'m': m, 'r': rr, 'w': ww, 'H': H, 'extra': extra,
                         'key': k, 'frames': fs, 'values': R})
    return data


SURV = None


def qlemma(m, rr, ww, key):
    """Quotient lemma (Q): for each colour c' with the other colours c, c'':
    3 (m - w_T - w_c' + w^T_c') <= (r_c - d_c) + (r_c'' - d_c'')."""
    N, w, ds, widths = key
    for cp in range(3):
        c, cpp = [x for x in range(3) if x != cp]
        if 3 * (m - w - ww[cp] + widths[cp]) > (rr[c] - ds[c]) + (rr[cpp] - ds[cpp]):
            return False
    return True


CASES15 = [
    # (r, w, marked point reps, extra-kernel flag)
    ((11, 8, 10), (9, 8, 9)),
    ((11, 8, 10), (9, 8, 10)),
    ((11, 9, 9), (9, 9, 9)),
    ((12, 8, 9), (10, 8, 9)),
]
H3 = [(1, 2, 3), (1, 2, 4)]
H4 = [(1, 2, 3, 4), (4, 5, 6, 7)]

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'control'
    if mode == 'control':
        for H in H3:
            run(14, (11, 8, 8), (9, 8, 8), H,
                terminal=lambda k: k[0] == 12)
    else:
        import json
        SURV = []
        sel = [int(a) for a in sys.argv[2:]] or range(len(CASES15))
        for i in sel:
            rr, ww = CASES15[i]
            for H in H3:
                if rr[0] == 11:
                    run(15, rr, ww, H, extra=False)
                    run(15, rr, ww, H, extra=True)
                else:
                    run(15, rr, ww, H, extra=False)
            if rr[0] == 11:
                for H in H4:
                    run(15, rr, ww, H, extra=False)
        if mode != 'control':
            tag = '-'.join(map(str, sel))
            with open(f'survivors-{tag}.json', 'w') as fh:
                json.dump(SURV, fh)
