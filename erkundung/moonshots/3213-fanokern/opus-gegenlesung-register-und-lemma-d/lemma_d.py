#!/usr/bin/env python3
"""Numeric check of Fable's Lemma D (erkundung/a10-a12/fable-beweisarchitektur.md §8)
on real binary decompositions of <3,2,m>, in random frames over GF(2^16).

Lemma D needs only: binary alpha_t, characteristic 2, lambda_{0,t} != 0 for all t,
kappa = (v^[2])^T w != 0, and H = J cap a1^{-1} J cap a2^{-1} J.  It then claims
  (i)   U0(h) = sum_k (a^bin_k)^2 h_k  is injective on J^3 (Lemma F, binary basis),
  (ii)  for a linear H-relation sum_k a^bin_k h_k = 0, U0(h) lies in S = J P_1
        and vanishes on Y,
  (iii) hence u = dim(S cap F^Omega) >= dim K_1(H) = 3n - k_H.
All of (i)-(iii) hold in every frame with the two nonvanishing conditions, so a
random frame is a fair test (it is generic with high probability, but the claims
do not need genericity).

Own code, Python 3 standard library only. Reads decomposition files as data.
"""
import json, random, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]

# ---------------------------------------------------------------- GF(2^16)
POLY = 0x1100B  # x^16 + x^12 + x^3 + x + 1
Q = 1 << 16
EXP = [0] * (2 * Q); LOG = [0] * Q
x = 1
for i in range(Q - 1):
    EXP[i] = x; LOG[x] = i
    x <<= 1
    if x & Q: x ^= POLY
for i in range(Q - 1, 2 * Q): EXP[i] = EXP[i - (Q - 1)]
# primitivity of x (so the polynomial is irreducible): order is Q-1
assert len({EXP[i] for i in range(Q - 1)}) == Q - 1

def mul(a, b):
    return 0 if a == 0 or b == 0 else EXP[LOG[a] + LOG[b]]
def inv(a):
    assert a
    return EXP[(Q - 1) - LOG[a]]

def rank_rows(rows):
    """Rank of a list of row vectors over GF(2^16) (lists of ints)."""
    M = [list(r) for r in rows]
    rk = 0; ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = inv(M[rk][c]); M[rk] = [mul(iv, e) for e in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]; M[i] = [e ^ mul(f, g) for e, g in zip(M[i], M[rk])]
        rk += 1
    return rk

def nullspace(rows, ncol):
    """Basis of {y : rows * y = 0}."""
    M = [list(r) for r in rows]; piv_cols = []; rk = 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = inv(M[rk][c]); M[rk] = [mul(iv, e) for e in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]; M[i] = [e ^ mul(f, g) for e, g in zip(M[i], M[rk])]
        piv_cols.append(c); rk += 1
    free = [c for c in range(ncol) if c not in piv_cols]
    basis = []
    for f in free:
        y = [0] * ncol; y[f] = 1
        for i, c in enumerate(piv_cols):
            y[c] = M[i][f]  # char 2: -x = x
        basis.append(y)
    return basis

def transpose(cols):
    return [list(r) for r in zip(*cols)]

def colspace_rank(cols):
    return rank_rows(cols)

# ------------------------------------------------------------ decompositions
def load_json(rel):
    d = json.loads((ROOT / rel).read_text())
    m = d['m']; terms = []
    for p in d['products']:
        A = [[int(v) & 1 for v in row] for row in p['u']]   # 3 x 2
        B = [[int(v) & 1 for v in row] for row in p['v']]   # 2 x m
        C = [[int(v) & 1 for v in row] for row in p['w']]   # 3 x m
        terms.append((A, B, C))
    return m, terms

def load_txt(rel):
    lines = [l for l in (ROOT / rel).read_text().split('\n') if l.strip()]
    m = int(lines[0].split()[0]); terms = []
    for line in lines[1:]:
        a, b, c = line.split()
        A = [[int(a[2 * i + k]) for k in range(2)] for i in range(3)]
        B = [[int(b[k * m + l]) for l in range(m)] for k in range(2)]
        C = [[int(c[i * m + l]) for l in range(m)] for i in range(3)]
        terms.append((A, B, C))
    return m, terms

def brent_ok(m, terms):
    for i in range(3):
        for j in range(2):
            for k in range(2):
                for l in range(m):
                    acc = [[0] * m for _ in range(3)]
                    for A, B, C in terms:
                        if A[i][j] and B[k][l]:
                            for ii in range(3):
                                for ll in range(m):
                                    acc[ii][ll] ^= C[ii][ll]
                    want = [[1 if (j == k and ii == i and ll == l) else 0 for ll in range(m)] for ii in range(3)]
                    if acc != want:
                        return False
    return True

def left_rank(A):
    c0 = A[0][0] | A[1][0] << 1 | A[2][0] << 2
    c1 = A[0][1] | A[1][1] << 1 | A[2][1] << 2
    return 0 if not (c0 or c1) else (1 if (not c0 or not c1 or c0 == c1) else 2)

# ------------------------------------------------------------------- check
def check(name, m, terms, rng, special=False):
    r = len(terms)
    Omega = [t for t, (A, _, _) in enumerate(terms) if left_rank(A) == 2]
    Y = [t for t in range(r) if t not in Omega]
    while True:
        if special:
            # small subfield GF(2^s), s = special, embedded in GF(2^16)
            g = EXP[(Q - 1) // ((1 << special) - 1)]
            sub = [0] + [EXP[(LOG[g] * i) % (Q - 1)] for i in range((1 << special) - 1)]
            S0 = [[rng.choice(sub) for _ in range(3)] for _ in range(3)]
            v = [rng.choice(sub[1:]), rng.choice(sub[1:])]
        else:
            S0 = [[rng.randrange(Q) for _ in range(3)] for _ in range(3)]
            v = [rng.randrange(1, Q), rng.randrange(1, Q)]
        if rank_rows(S0) < 3: continue
        w = [v[1], v[0]]                      # v^T w = 0 in characteristic 2
        kappa = mul(mul(v[0], v[0]), w[0]) ^ mul(mul(v[1], v[1]), w[1])
        if not kappa: continue
        xs = [[S0[a][i] for a in range(3)] for i in range(3)]   # x_i = S0 e_i
        def lam(xvec, A):  # alpha_t(x v^T) = x^T A v
            s = 0
            for a in range(3):
                if xvec[a]:
                    s ^= mul(xvec[a], mul(A[a][0], v[0]) ^ mul(A[a][1], v[1]))
            return s
        lam0 = [lam(xs[0], A) for A, _, _ in terms]
        if all(lam0): break
    il0 = [inv(l) for l in lam0]
    a = [[mul(lam(xs[i], A), il0[t]) for t, (A, _, _) in enumerate(terms)] for i in range(3)]
    abin = [[mul(lam([1 if b == k else 0 for b in range(3)], A), il0[t])
             for t, (A, _, _) in enumerate(terms)] for k in range(3)]
    # J: columns Q[:, l], Q[t][l] = beta_t(w e_l^T) = sum_k w_k B_t[k][l]
    Qcols = [[mul(w[0], B[0][l]) ^ mul(w[1], B[1][l]) for (_, B, _) in terms] for l in range(m)]
    assert colspace_rank(Qcols) == m           # J(.) injective
    Nrows = nullspace(Qcols, r)               # left null space of Q: n Q = 0
    def diag(vec, col): return [mul(p, q) for p, q in zip(vec, col)]
    # H = Q * ker [N diag(a1) Q ; N diag(a2) Q]
    rows = []
    for i in (1, 2):
        DQ = [diag(a[i], c) for c in Qcols]
        for nrow in Nrows:
            rows.append([sum_dot(nrow, c) for c in DQ])
    ys = nullspace(rows, m)
    Hb = [[0] * r for _ in ys]
    for idx, y in enumerate(ys):
        col = [0] * r
        for l in range(m):
            if y[l]:
                col = [c ^ mul(y[l], q) for c, q in zip(col, Qcols[l])]
        Hb[idx] = col
    n = len(Hb)
    HP1 = Hb + [diag(a[1], h) for h in Hb] + [diag(a[2], h) for h in Hb]
    kH = colspace_rank(HP1) if Hb else 0
    Scols = Qcols + [diag(a[1], c) for c in Qcols] + [diag(a[2], c) for c in Qcols]
    dimS = colspace_rank(Scols)
    dimSY = colspace_rank([[c[t] for t in Y] for c in Scols]) if Y else 0
    u = dimS - dimSY
    # (i) U0 injective on J^3: rank of [abin0^2 Q | abin1^2 Q | abin2^2 Q] is 3m
    sq = [[mul(e, e) for e in ab] for ab in abin]
    U0cols = [diag(sq[k], c) for k in range(3) for c in Qcols]
    inj = colspace_rank(U0cols) == 3 * m
    # (ii') the identity behind 'vanishes on Y': at a Y site (abin_k)^2 = c_t abin_k
    #       for all k with one c_t; at an Omega site no such c_t exists
    def one_c(t):
        vals = [abin[k][t] for k in range(3)]
        nz = [x for x in vals if x]
        return bool(nz) and all(mul(x, x) == mul(nz[0], x) for x in vals)
    idY = all(one_c(t) for t in Y)
    idOm = sum(one_c(t) for t in Omega)
    # (ii'') a^bin_k H lies in J for every k (so (a^bin_k)^2 h_k lies in a^bin_k J, inside S)
    inJ = all(colspace_rank(Qcols + [diag(abin[k], h)]) == m for k in range(3) for h in Hb)
    # (ii) linear H-relations in the binary basis and their images
    relcols = [diag(abin[k], h) for k in range(3) for h in Hb]   # column (k, h)
    rel = nullspace(transpose(relcols), 3 * n) if Hb else []
    assert len(rel) == 3 * n - kH
    ok_in_S = ok_on_Y = True
    for coef in rel:
        img = [0] * r
        for k in range(3):
            for idx, h in enumerate(Hb):
                c = coef[k * n + idx]
                if c:
                    img = [e ^ mul(c, mul(s, hh)) for e, s, hh in zip(img, sq[k], h)]
        if any(img[t] for t in Y): ok_on_Y = False
        if colspace_rank(Scols + [img]) != dimS: ok_in_S = False
    print(f'{name + (f" (GF{1<<special})" if special else ""):18s} m={m:2d} r={r:2d} |Omega|={len(Omega):2d} n={n} k_H={kH:2d} '
          f'3n-k_H={3*n-kH} u={u} | U0 injective on J^3: {inj}; '
          f'relations {len(rel)}, images in S: {ok_in_S}, vanish on Y: {ok_on_Y}; '
          f'u >= 3n-k_H: {u >= 3*n-kH}; Y identity: {idY}, Omega sites with it: {idOm}; abin H in J: {inJ}')
    return inj and ok_in_S and ok_on_Y and u >= 3 * n - kH and idY and idOm == 0 and inJ

def sum_dot(row, col):
    s = 0
    for p, q in zip(row, col):
        if p and q: s ^= mul(p, q)
    return s

ALGS = [
    ('HK m=5', 'json', 'verfahren/3x2x5-r25-hk71.json'),
    ('HK m=6', 'json', 'verfahren/3x2x6-r30-hk71.json'),
    ('HK m=7', 'json', 'verfahren/3x2x7-r35-hk71.json'),
    ('HK m=8', 'json', 'verfahren/3x2x8-r40-hk71.json'),
    ('65er m=13', 'txt', 'erkundung/moonshots/3213-fanokern/69-gegen-65-pruefer/in65.txt'),
    ('69er m=13', 'json', 'erkundung/moonshots/3213-fanokern/frobenius-pruefer/bin69.json'),
]

def main():
    rng = random.Random(20261222)
    allok = True
    for name, kind, rel in ALGS:
        m, terms = (load_json if kind == 'json' else load_txt)(rel)
        assert brent_ok(m, terms), name
        for rep in range(3):
            allok &= check(name, m, terms, rng)
        for s in (4, 8):
            for rep in range(4):
                allok &= check(name, m, terms, rng, special=s)
    print('all checks hold:', allok)

if __name__ == '__main__':
    main()
