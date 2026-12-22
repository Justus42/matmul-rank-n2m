"""Key set K_all, capacity C, cross channels, outer line, class quotient for all 14 classes.

Own code. Input: the local label families from lokal.py.  Output to stdout.
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f2 import rank, POINTS  # noqa: E402
import lokal  # noqa: E402

# Fable's table (fable-13-3-rest.md 5.2), canonical colour order: (beta, w, allowed t)
TABLE = {
    1: [(5, 5, (2,)), (5, 5, (2,)), (11, 10, (0,))],
    2: [(5, 5, (2,)), (5, 5, (2,)), (11, 11, (0,))],
    3: [(5, 5, (2,)), (6, 6, (2,)), (10, 9, (0,))],
    4: [(5, 5, (2,)), (6, 6, (2,)), (10, 10, (0,))],
    5: [(5, 5, (2,)), (7, 6, (2,)), (9, 9, (0, 1, 2))],
    6: [(5, 5, (2,)), (7, 7, (1, 2)), (9, 8, (1, 2))],
    7: [(5, 5, (2,)), (7, 7, (1, 2)), (9, 9, (0, 1, 2))],
    8: [(5, 5, (2,)), (8, 6, (2,)), (8, 8, (0, 1, 2))],
    9: [(5, 5, (2,)), (8, 7, (1, 2)), (8, 8, (0, 1, 2))],
    10: [(5, 5, (2,)), (8, 8, (0, 1, 2)), (8, 8, (0, 1, 2))],
    11: [(6, 6, (2,)), (6, 6, (2,)), (9, 9, (0, 1, 2))],
    12: [(6, 6, (2,)), (7, 6, (2,)), (8, 8, (0, 1, 2))],
    13: [(6, 6, (2,)), (7, 7, (1, 2)), (8, 8, (0, 1, 2))],
    14: [(7, 7, (1, 2)), (7, 7, (1, 2)), (7, 7, (1, 2))],
}
BIG_T0 = {1, 2, 3, 4}   # t = 0 in the big colour by Fable 5.1 (not by the budget)


def budget_t(beta, w):
    """t values with e = 3(w + t) - beta - 16 >= 0 (Fable Satz 2), t <= 2."""
    return tuple(t for t in range(3) if 3 * (w + t) - beta - 16 >= 0)


def mu(beta, w):
    return max(0, 16 + beta - 3 * w)


# ------------------------------------------------------------ key tables
PAIRS = [(p, q) for p in POINTS for q in POINTS if p != q]
LP = [(a, b) for a in range(4) for b in range(4) if (a, b) != (0, 0)]  # 15 label pairs


def _lab_table():
    """For allowed label sets s0, s1, s2 (4-bit masks incl. label 0) the list of (a, b)."""
    tab = {}
    for s0 in range(16):
        for s1 in range(16):
            for s2 in range(16):
                lst = [(a, b) for (a, b) in LP
                       if (s0 >> a) & 1 and (s1 >> b) & 1 and (s2 >> (a ^ b)) & 1]
                tab[(s0, s1, s2)] = (lst, rank(a | (b << 2) for a, b in lst))
    return tab


LABTAB = _lab_table()


def slots(mask):
    """28-bit label mask -> per point 4-bit mask, label 0 always allowed."""
    return {P: ((mask >> ((P - 1) * 4)) & 15) | 1 for P in POINTS}


def keys_and_capacity(m0, m1, m2):
    S0, S1, S2 = slots(m0), slots(m1), slots(m2)
    keys = []
    cap = 0
    for (p, q) in PAIRS:
        lst, r = LABTAB[(S0[p], S1[q], S2[p ^ q])]
        cap += r
        keys.extend((p, q, a, b) for (a, b) in lst)
    return keys, cap


def rho_bar(t, l, n, pc):
    """Right value mod W_c as t-bit int; n = (n1, n2) for t = 1."""
    if t == 2:
        return l
    if t == 1:
        P1, P2 = lokal.PKG[pc]
        g = (P1 if (l & 1) and n[0] else 0) ^ (P2 if (l & 2) and n[1] else 0)
        return 1 if g else 0
    return 0


def tens(x, rb, t):
    """x (x) rho_bar in A (x) F2^t as int (A-block k = coefficient of k-th coordinate)."""
    out = 0
    for k in range(t):
        if (rb >> k) & 1:
            out ^= x << (3 * k)
    return out


def pkg_corr(lab, t, n, pc):
    """C_c(lab) = sum_i lab_i P_i (x) rbar_{ic}."""
    P1, P2 = lokal.PKG[pc]
    if t == 2:
        return ((P1 if lab & 1 else 0)) ^ ((P2 if lab & 2 else 0) << 3)
    if t == 1:
        return (P1 if (lab & 1) and n[0] else 0) ^ (P2 if (lab & 2) and n[1] else 0)
    return 0


def cross_ok(keys, cols, pc):
    """Raw cross channels l_e (x) rbar_c, both e != c, rank >= mu_c.  cols: [(beta,w,t,n)]."""
    worst = []
    for c, (beta, w, t, n) in enumerate(cols):
        need = mu(beta, w)
        if need == 0:
            continue
        for e in range(3):
            if e == c:
                continue
            vecs = []
            for (p, q, a, b) in keys:
                ell = (p, q, p ^ q)
                lab = (a, b, a ^ b)
                vecs.append(tens(ell[e], rho_bar(t, lab[c], n, pc), t))
            r = rank(vecs)
            worst.append(r - need)
            if r < need:
                return False, worst
    return True, worst


def zq_ok(keys, cols, pc):
    """Class quotient (Fable Satz 1): images z_c of n^(c) in A (x) (W^_c/W_c), rank >= mu_c."""
    for c, (beta, w, t, n) in enumerate(cols):
        need = mu(beta, w)
        if need == 0:
            continue
        vecs = []
        for (p, q, a, b) in keys:
            ell = (p, q, p ^ q)
            lab = (a, b, a ^ b)
            rb = rho_bar(t, lab[c], n, pc)
            if c == 0:
                z = tens(q, rb, t) ^ pkg_corr(b, t, n, pc)
            elif c == 1:
                z = tens(p, rb, t) ^ pkg_corr(a, t, n, pc)
            else:
                z = tens(q, rb, t) ^ pkg_corr(b, t, n, pc)
            vecs.append(z)
        if rank(vecs) < need:
            return False
    return True


def outer_ok(keys, pc):
    if pc == "same":
        return True                       # relaxation: not used for equal package points
    line = {1, 2, 3}
    return any(not (p in line and q in line) for (p, q, a, b) in keys)


def normal_dim(masks):
    """dim of span of normal components of binary (n1, n2) with P.(l1 n1 + l2 n2) = 0."""
    cons = []
    for m in masks:
        for P in POINTS:
            for l in (1, 2, 3):
                if (m >> ((P - 1) * 4 + l)) & 1:
                    cons.append((P if l & 1 else 0) | ((P if l & 2 else 0) << 3))
    sols = [x for x in range(64) if all(bin(x & v).count("1") % 2 == 0 for v in set(cons))]
    comps = [x & 7 for x in sols] + [x >> 3 for x in sols]
    return rank(comps)


_FAM = {}


def fam(d, t, pc):
    k = (d, t, pc)
    if k not in _FAM:
        f, _ = lokal.family(d, t, pc, check=False)
        _FAM[k] = sorted(f)               # list of (mask, nkey)
    return _FAM[k]


def run_pattern(colspec, tpat, pc, with_normal=True):
    """colspec: [(beta, w)] in some order, tpat: t per colour."""
    fams = [fam(b - w, t, pc) for (b, w), t in zip(colspec, tpat)]
    res = {"models": 0, "maxkeys": 0, "maxcap": 0, "keys8": 0, "cap8": 0,
           "cross": 0, "cross_outer": 0, "zq": 0, "normal2": 0}
    survivors = []
    for combo in itertools.product(*fams):
        res["models"] += 1
        keys, cap = keys_and_capacity(*(m for m, _ in combo))
        res["maxkeys"] = max(res["maxkeys"], len(keys))
        res["maxcap"] = max(res["maxcap"], cap)
        if len(keys) >= 8:
            res["keys8"] += 1
        if cap < 8:
            continue
        res["cap8"] += 1
        cols = [(b, w, t, n) for ((b, w), t, (m, n)) in zip(colspec, tpat, combo)]
        ok, _ = cross_ok(keys, cols, pc)
        if not ok:
            continue
        res["cross"] += 1
        if not outer_ok(keys, pc):
            continue
        res["cross_outer"] += 1
        if zq_ok(keys, cols, pc):
            res["zq"] += 1
        if with_normal:
            nd = normal_dim([m for m, _ in combo])
            if nd >= 2:
                res["normal2"] += 1
        survivors.append((combo, cap, len(keys)))
    return res, survivors


def patterns(cls):
    spec = TABLE[cls]
    return list(itertools.product(*(ts for (_, _, ts) in spec)))


def check_table():
    """Allowed t from the budget alone versus Fable's column; report differences."""
    out = []
    for cls, spec in TABLE.items():
        for i, (b, w, ts) in enumerate(spec):
            bt = budget_t(b, w)
            if bt != ts:
                out.append((cls, i, (b, w), "budget", bt, "table", ts))
    return out


def main():
    print("== t column versus budget e_c >= 0 (differences only)")
    for row in check_table():
        print("  ", row)
    print("== per class, pattern, package points")
    hdr = ("cls", "t", "pc", "models", "maxkeys", "maxC", "keys>=8", "C>=8",
           "cross", "cross+outer", "+zq", "+normal>=2")
    print(" ".join(hdr))
    totals = {}
    for cls in TABLE:
        cs = [(b, w) for (b, w, _) in TABLE[cls]]
        for tp in patterns(cls):
            for pc in ("diff", "same"):
                r, _ = run_pattern(cs, tp, pc)
                print(cls, "".join(map(str, tp)), pc, r["models"], r["maxkeys"], r["maxcap"],
                      r["keys8"], r["cap8"], r["cross"], r["cross_outer"], r["zq"], r["normal2"])
                T = totals.setdefault(cls, {k: 0 for k in r})
                for k in r:
                    T[k] = max(T[k], r[k]) if k.startswith("max") else T[k] + r[k]
    print("== per class totals")
    for cls, T in totals.items():
        print(cls, T)


if __name__ == "__main__":
    main()
