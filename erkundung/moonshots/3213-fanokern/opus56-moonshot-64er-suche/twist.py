"""Hyperplane test for all twisted column block sums of given blocks.
A twisted block sum is R = (+)_i g_i R_i with blocks R_i (optimal spans of width k_i, sum of widths
= m) and g_i = (P,Q) in GL(3,2) x GL(2,2) acting by A -> P A Q^-1, B -> Q B, C -> P C.
Relations between rank-one groups lie inside single blocks, so for phi = (phi_i):
  Act = U_i g_i Act_i(phi_i),  rank psi = rank sum_i g_i Im_i(phi_i),
and R contains a scheme of length r-1 iff rank psi = |Act| - 1 for some phi != 0.
Only tuples with all phi_i != 0 are searched (a hit with phi_i = 0 would give a shorter scheme of
smaller width; see report).  Since rank psi <= sum NK_i, only |Act_i| <= 1 + sum NK_i matter.
usage: twist.py out.json block1.txt block2.txt ...   (block files in 'A B C' format)"""
import sys, json, subprocess, itertools, io64

def gl(n):
    out = []
    for cols in itertools.product(range(1, 1 << n), repeat=n):
        # columns as bitmasks; invertible iff they span
        e = {}
        ok = True
        for c in cols:
            v = c
            while v and (v.bit_length() in e):
                v ^= e[v.bit_length()]
            if not v:
                ok = False; break
            e[v.bit_length()] = v
        if ok:
            out.append(cols)
    return out

def matvec(cols, x):
    y = 0
    for j, c in enumerate(cols):
        if x >> j & 1:
            y ^= c
    return y

def inv(cols, n):
    for c2 in gl(n):
        if all(matvec(cols, matvec(c2, 1 << j)) == 1 << j for j in range(n)):
            return c2

GL3, GL2 = gl(3), gl(2)
GL2INV = {q: inv(q, 2) for q in GL2}

def act_A(P, Q, A):
    """A (bits i*2+j) -> P A Q^-1."""
    Qi = GL2INV[Q]
    # columns of A as 3-bit vectors
    col = [sum(((A >> (i * 2 + j)) & 1) << i for i in range(3)) for j in range(2)]
    # (A Q^-1) column j = sum_l A col l * Qi[l][j];  Qi given by columns: Qi[j] is column j (bit l = entry l)
    col2 = [0, 0]
    for j in range(2):
        for l in range(2):
            if Qi[j] >> l & 1:
                col2[j] ^= col[l]
    col3 = [matvec(P, c) for c in col2]
    return sum(((col3[j] >> i) & 1) << (i * 2 + j) for i in range(3) for j in range(2))

def transpose(cols, n):
    return tuple(sum(((cols[i] >> j) & 1) << i for i in range(n)) for j in range(n))
PINVT = {P: transpose(inv(P, 3), 3) for P in GL3}
G = [(P, Q) for P in GL3 for Q in GL2]
PERM = [[0] + [act_A(P, Q, A) for A in range(1, 64)] for P, Q in G]

def pmask(p, x):
    y = 0
    while x:
        b = x & -x; A = b.bit_length() - 1; x ^= b
        y |= 1 << p[A]
    return y

def twist_terms(g, m, terms):
    P, Q = g; out = []
    for A, B, C in terms:
        r = [(B >> (j * m)) & ((1 << m) - 1) for j in range(2)]
        r2 = [0, 0]
        for j in range(2):          # (Q B) row j = sum_l Q[j][l] B row l ; Q[l] column l has bit j = Q[j][l]
            for l in range(2):
                if Q[l] >> j & 1:
                    r2[j] ^= r[l]
        rows = [(C >> (i * m)) & ((1 << m) - 1) for i in range(3)]
        rows2 = [0, 0, 0]          # C -> P^{-T} C  (u -> P u Q^-1 forces w -> P^{-T} w)
        PiT = PINVT[P]
        for i in range(3):
            for l in range(3):
                if PiT[l] >> i & 1:
                    rows2[i] ^= rows[l]
        out.append((act_A(P, Q, A), r2[0] | r2[1] << m, rows2[0] | rows2[1] << m | rows2[2] << 2 * m))
    return out

def load_block(fn, amax):
    out = subprocess.run(['./hyp', str(io64.load_txt(fn)[0]), fn, 'dump', str(amax)], capture_output=True, text=True).stdout.split('\n')
    N, NK, k = int(out[0].split()[1]), int(out[0].split()[3]), int(out[0].split()[5])
    ents = []
    for line in out[1:]:
        if line.strip():
            p = line.split(); ents.append((int(p[0]), int(p[1], 16), int(p[2]), [int(x, 16) for x in p[3:]]))
    return NK, k, ents

def add_rows(ech, rows):
    ech = dict(ech)
    for v in rows:
        while v:
            h = v.bit_length()
            if h not in ech:
                ech[h] = v; break
            v ^= ech[h]
    return ech

def search(blocks, limit_hits=50):
    NKs = [b[1] for b in blocks]
    U = 1 + sum(NKs)
    ents = [[e for e in b[3] if bin(e[1]).count('1') <= U] for b in blocks]
    order = sorted(range(len(blocks)), key=lambda i: len(ents[i]))
    # permuted act masks and rows, precomputed once per (entry, g)
    pm = [[[(pmask(PERM[gi], e[1]), [pmask(PERM[gi], v) for v in e[3]]) for gi in range(len(G))] for e in ents[i]] for i in range(len(blocks))]
    maxr = [max([e[2] for e in ents[i]], default=0) for i in range(len(blocks))]
    hits, nodes = [], 0
    def rec(pos, union, ech, choice):
        nonlocal nodes
        nodes += 1
        if pos == len(order):
            if len(ech) == bin(union).count('1') - 1:
                hits.append(list(choice))
            return
        i = order[pos]; rem = sum(maxr[order[q]] for q in range(pos + 1, len(order)))
        gs = [0] if pos == 0 else range(len(G))
        lim = len(ech) + rem + 1
        for ei, e in enumerate(ents[i]):
            lim_e = lim + e[2]
            pme = pm[i][ei]
            for gi in gs:
                am, rows = pme[gi]
                u2 = union | am
                if bin(u2).count('1') > lim_e:
                    continue
                ech2 = add_rows(ech, rows)
                if bin(u2).count('1') - 1 > len(ech2) + rem:
                    continue
                choice.append((i, e[0], gi)); rec(pos + 1, u2, ech2, choice); choice.pop()
                if len(hits) >= limit_hits:
                    return
    rec(0, 0, {}, [])
    return U, [len(e) for e in ents], nodes, hits

if __name__ == '__main__':
    files = sys.argv[2:]
    blocks = []
    pre = []
    for f in files:
        m, t = io64.load_txt(f); pre.append((m, t))
    amax = 1 + 64  # load all small-act entries; filtered later by U
    nks = []
    for f in files:
        NK, k, ents = load_block(f, 64)
        nks.append(NK); blocks.append((f, NK, k, ents))
    U, sizes, nodes, hits = search(blocks)
    res = {'blocks': files, 'NK': nks, 'U': U, 'entries': sizes, 'nodes': nodes, 'hits': hits}
    print(json.dumps({k: v for k, v in res.items() if k != 'hits'}), 'hits', len(hits))
    json.dump(res, open(sys.argv[1], 'w'))
