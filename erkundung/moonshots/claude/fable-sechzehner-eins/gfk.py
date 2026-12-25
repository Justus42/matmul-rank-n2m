"""Linear algebra over GF(2^16) (lists of ints, log tables) and over GF(2) (Python ints as bit vectors).

Only the standard library.  The modulus x^16 + x^12 + x^3 + x + 1 is the one used in
erkundung/moonshots/claude/opus-vh-ersparnis-eins/gf.py; x is checked to be primitive at import.
"""
MOD = (1 << 16) | (1 << 12) | (1 << 3) | (1 << 1) | 1
Q = (1 << 16) - 1
EXP = [0] * (2 * Q)
LOG = [0] * (Q + 1)
_x = 1
for _i in range(Q):
    EXP[_i] = _x
    LOG[_x] = _i
    _x <<= 1
    if _x >> 16:
        _x ^= MOD
assert _x == 1 and len(set(EXP[:Q])) == Q, "x is not primitive"
for _i in range(Q, 2 * Q):
    EXP[_i] = EXP[_i - Q]


def mul(a, b):
    if a == 0 or b == 0:
        return 0
    return EXP[LOG[a] + LOG[b]]


def inv(a):
    return EXP[(Q - LOG[a]) % Q]


def rref(rows, ncols):
    """Reduced row echelon form over GF(2^16).  Returns (rows, pivot columns)."""
    rows = [list(r) for r in rows]
    piv = []
    rk = 0
    for col in range(ncols):
        p = None
        for i in range(rk, len(rows)):
            if rows[i][col]:
                p = i
                break
        if p is None:
            continue
        rows[rk], rows[p] = rows[p], rows[rk]
        pr = rows[rk]
        if pr[col] != 1:
            li = Q - LOG[pr[col]]
            pr = [EXP[LOG[x] + li] if x else 0 for x in pr]
            rows[rk] = pr
        nz = [(j, LOG[pr[j]]) for j in range(col, ncols) if pr[j]]
        for i in range(len(rows)):
            if i != rk:
                f = rows[i][col]
                if f:
                    lf = LOG[f]
                    ri = rows[i]
                    for j, lj in nz:
                        ri[j] ^= EXP[lf + lj]
        piv.append(col)
        rk += 1
        if rk == len(rows):
            break
    return rows[:rk], piv


def rank(rows, ncols):
    return len(rref(rows, ncols)[1]) if rows else 0


def nullspace(rows, ncols):
    """Basis of {x in K^ncols : <row, x> = 0 for all rows}."""
    if not rows:
        return [[1 if j == i else 0 for j in range(ncols)] for i in range(ncols)]
    red, piv = rref(rows, ncols)
    pset = set(piv)
    out = []
    for f in range(ncols):
        if f in pset:
            continue
        x = [0] * ncols
        x[f] = 1
        for i, pc in enumerate(piv):
            x[pc] = red[i][f]
        out.append(x)
    return out


# ---------------------------------------------------------------- GF(2), bit vectors

def echelon2(rows):
    """Echelon basis as dict leading bit -> row."""
    piv = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v
                break
    return piv


def rank2(rows):
    return len(echelon2(rows))


def in_span2(piv, v):
    while v:
        h = v.bit_length() - 1
        if h not in piv:
            return False
        v ^= piv[h]
    return True


def nullspace2(rows, ncols):
    """Basis of {x in F_2^ncols : <row, x> = 0 for all rows}."""
    piv = echelon2(rows)
    hs = sorted(piv)
    for h in hs:
        for h2 in hs:
            if h2 != h and (piv[h2] >> h) & 1:
                piv[h2] ^= piv[h]
    out = []
    for f in range(ncols):
        if f in piv:
            continue
        x = 1 << f
        for h, row in piv.items():
            if (row >> f) & 1:
                x |= 1 << h
        out.append(x)
    return out


def intersect2(a_rows, b_rows):
    """Basis of span(a_rows) cap span(b_rows) over F_2."""
    piv = {}
    out = []
    na = len(a_rows)
    for idx, v in enumerate(list(a_rows) + list(b_rows)):
        tr = 1 << idx
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h][0]
                tr ^= piv[h][1]
            else:
                piv[h] = (v, tr)
                break
        if v == 0:
            w = 0
            for i in range(na):
                if (tr >> i) & 1:
                    w ^= a_rows[i]
            out.append(w)
    return list(echelon2(out).values())


def nullspace2_rows(vectors):
    """Basis of the linear dependencies among the given bit vectors (bit i of x = vector i used)."""
    piv = {}
    out = []
    for idx, v in enumerate(vectors):
        tr = 1 << idx
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h][0]
                tr ^= piv[h][1]
            else:
                piv[h] = (v, tr)
                break
        if v == 0:
            out.append(tr)
    return out
