"""Local consequences of (T2) (report, section 3).

local_independent(frames, a, P, pl, K): for a colour a without defect (w_a = r_a) the classes of
the places at (P, a) are independent in (F_2^3 / P) (x) G_{P,a}, where G_{P,a} = F_2^pl / K.  The
class of a place t is [l_b(t) (x) rho_a(t)] for any colour b != a; modulo P (x) G_{P,a} it only
depends on the line of t.

local_options(frames, a, P, pl, tau, k): all subspaces K of F_2^pl of dimension k that contain the
T-group tau (if tau), contain no vector of weight one (T3), and pass local_independent.  Subspaces
are generated as row spaces in reduced echelon form; the result lists them as global bit masks.
"""
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modell import echelon, rank, tensor

_CACHE = {}


def _quotient(n, kbasis):
    """Images of the unit vectors of F_2^n in F_2^n / span(kbasis), as bit masks."""
    piv = echelon(kbasis)
    hs = sorted(piv)
    for h in hs:
        for h2 in hs:
            if h2 != h and (piv[h2] >> h) & 1:
                piv[h2] ^= piv[h]
    free = [j for j in range(n) if j not in piv]
    idx = {j: i for i, j in enumerate(free)}
    img = [0] * n
    for j in free:
        img[j] = 1 << idx[j]
    for h, row in piv.items():
        v = row ^ (1 << h)
        x = 0
        while v:
            b = v & -v
            x ^= 1 << idx[b.bit_length() - 1]
            v ^= b
        img[h] = x
    return img, len(free)


def _indep_local(others, P, kloc, n):
    """others[i]: a second point of the line of local place i; kloc: local kernel basis."""
    img, g = _quotient(n, kloc)
    base = [tensor(P, 1 << j, g) for j in range(g)]
    vecs = [tensor(others[i], img[i], g) for i in range(n)]
    return rank(base + vecs) - g == n


def local_independent(frames, a, P, pl, K):
    b = (a + 1) % 3
    others = [frames[t][b] for t in pl]
    n = len(pl)
    kloc = [sum(1 << i for i, t in enumerate(pl) if (k >> t) & 1) for k in K]
    return _indep_local(others, P, kloc, n)


def _subspaces(n, k):
    """All k-dimensional subspaces of F_2^n as lists of reduced echelon rows (pivot = lowest bit)."""
    for pivs in combinations(range(n), k):
        frees = [[j for j in range(p + 1, n) if j not in pivs] for p in pivs]
        total = sum(len(f) for f in frees)
        for mask in range(1 << total):
            rows = []
            pos = 0
            for p, f in zip(pivs, frees):
                v = 1 << p
                for j in f:
                    if (mask >> pos) & 1:
                        v |= 1 << j
                    pos += 1
                rows.append(v)
            yield rows


def _span(rows):
    out = [0]
    for r in rows:
        out += [x ^ r for x in out]
    return out


def local_options(frames, a, P, pl, tau, k):
    """tau: global bit mask of the T-group at (P, a) or 0."""
    n = len(pl)
    b = (a + 1) % 3
    others = tuple(frames[t][b] for t in pl)
    tl = sum(1 << i for i, t in enumerate(pl) if (tau >> t) & 1)
    key = (others, P, tl, k, n)
    if key not in _CACHE:
        res = []
        if not (tl and k == 0):
            for rows in _subspaces(n, k):
                sp = _span(rows)
                if tl and tl not in sp:
                    continue
                if any(x and (x & (x - 1)) == 0 for x in sp):
                    continue
                if not _indep_local(others, P, rows, n):
                    continue
                res.append(rows)
        _CACHE[key] = res
    out = []
    for rows in _CACHE[key]:
        out.append([sum(1 << pl[i] for i in range(n) if (r >> i) & 1) for r in rows])
    return out
