# Außerhalb der Stufen, ungeprüft, kein Status.
"""Optional part: the quantities l, h, Delta = 2h - l, d = m - h of the
normal form of section 1 of erkundung/n2n/chatgpt-spektralprinzip-n3.md, and
the slack of test (9) on the same decomposition.

Notation (F = K(z), K = GF(p)): f_x(y) = a(x) (.) B(y) in F^r, J = f_{x0}(Y),
x0 with a_t(x0) != 0 for all t, {x0, x1, x2} a basis of F^3,
F_i = f_{x_i} mod J, l = rank(F_1(Y) + F_2(Y)), N = ker F_1 cap ker F_2,
h = m - dim N, d = dim N, Delta = 2h - l, M = r - 4m.

Computed as ranks over F of matrices with entries in K[z]:
  rank f_{x0} = m            (so dim J = m),
  l = rank [f_e1 f_e2 f_e3] - m   (the span of all f_x(Y) does not depend on
                                   x0; it equals J + F_1(Y) + F_2(Y)),
  G = [[f_x1, -f_x0, 0], [f_x2, 0, -f_x0]]  (2r x 3m),  ker G = N (as f_x0
      is injective), so d = 3m - rank G and h = m - d.
x0 is chosen as an explicit vector of K[z]^3 whose coordinates are z-powers
with gaps (then a_t(x0) != 0 for every t with alpha_t != 0). For such an x0
every rank is exact over F (fraction-free elimination over K[z]).
Generic x0 (independent of z) is only estimated: z and x0 random in GF(p^k).

Also printed: rho = max_x rank(f_x mod J) estimated at random x (control
only), rank of W (W(c) = sum c_t w_t), the inequalities of section 1 and
2.2 as plain true/false values, and the slack (k-2) Delta + lambda_U - d of
(9) for all sets U of 2 and 3 directions (lambda_U exact as in diagnose.py).

Usage: python3 normalform.py [name ...]   (default: all decompositions of verfahren.py)
"""

import itertools
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gfpoly import POLY, ZechField, rank_bareiss  # noqa: E402
from verfahren import HINWEIS, all_verfahren  # noqa: E402
from diagnose import (EXT_DEGREE, write_json_with_note, b_matrix, b_matrix_ext, directions, dlabel,  # noqa: E402
                      left_classes, rank_mod_p)

RANDOM_TRIALS = 3
SEED = 777


def monomial(R, e):
    cs = [0] * e + [1]
    return R.from_coeffs(cs)


def x0_choices(R):
    """Explicit full-support choices (exponent gaps >= 2) with a basis
    completion by unit vectors."""
    z = lambda e: monomial(R, e)
    return [
        ("(1, z^2, z^4)", (z(0), z(2), z(4)), (1, 2)),
        ("(z^4, 1, z^2)", (z(4), z(0), z(2)), (0, 2)),
        ("(z^2, z^4, 1)", (z(2), z(4), z(0)), (0, 1)),
        ("(1, z^3, z^7)", (z(0), z(3), z(7)), (1, 2)),
    ]


def pencils(V, R):
    """L[t][i] = alpha_t(i,0) + z alpha_t(i,1) in K[z]."""
    return [[R.linear(al[i][0], al[i][1]) for i in range(3)] for (al, be, w) in V["terms"]]


def a_of(R, Lt, x):
    acc = R.zero
    for i in range(3):
        if not R.iszero(x[i]) and not R.iszero(Lt[i]):
            acc = R.add(acc, R.mul(x[i], Lt[i]))
    return acc


def f_matrix(R, Lp, B, x):
    out = []
    for t, row in enumerate(B):
        a = a_of(R, Lp[t], x)
        out.append([R.mul(a, b) for b in row])
    return out


def unit(R, i):
    return tuple(R.one if j == i else R.zero for j in range(3))


def quantities_exact(V, R, Lp, B, x0, compl):
    m, r = V["m"], V["r"]
    f0 = f_matrix(R, Lp, B, x0)
    support = sum(1 for t in range(r) if not R.iszero(a_of(R, Lp[t], x0)))
    rank_f0 = rank_bareiss(f0, R)
    fe = [f_matrix(R, Lp, B, unit(R, i)) for i in range(3)]
    span = rank_bareiss([fe[0][t] + fe[1][t] + fe[2][t] for t in range(r)], R)
    f1, f2 = fe[compl[0]], fe[compl[1]]
    zero = [R.zero] * m
    neg = lambda row: [R.neg(x) for x in row]
    G = [f1[t] + neg(f0[t]) + zero for t in range(r)] + \
        [f2[t] + zero + neg(f0[t]) for t in range(r)]
    rank_G = rank_bareiss(G, R)
    l = span - m
    d = 3 * m - rank_G
    h = m - d
    return dict(support=support, rank_f0=rank_f0, span=span, rank_G=rank_G, l=l, h=h, d=d,
                Delta=2 * h - l)


def quantities_random(V, F, rng):
    """Same quantities for random z and random x0 in GF(p^k) (estimate of the
    generic values), plus an estimate of rho."""
    m, r, p = V["m"], V["r"], V["p"]
    z = F.random_element(rng)
    Bz = b_matrix_ext(V, F, z)
    lin = []
    for (al, be, w) in V["terms"]:
        lin.append([F.add(F.from_int(al[i][0]), F.mul(z, F.from_int(al[i][1]))) for i in range(3)])

    def fmat(x):
        out = []
        for t in range(r):
            a = -1
            for i in range(3):
                a = F.add(a, F.mul(x[i], lin[t][i]))
            out.append([F.mul(a, b) for b in Bz[t]])
        return out

    x0 = [F.random_element(rng) for _ in range(3)]
    f0 = fmat(x0)
    support = sum(1 for row in f0 if any(v >= 0 for v in row))
    rank_f0 = F.rank(f0)
    one = F.from_int(1)
    e = [[one if j == i else -1 for j in range(3)] for i in range(3)]
    fe = [fmat(ei) for ei in e]
    span = F.rank([fe[0][t] + fe[1][t] + fe[2][t] for t in range(r)])
    zero = [-1] * m
    neg = lambda row: [F.neg(x) for x in row]
    G = [fe[1][t] + neg(f0[t]) + zero for t in range(r)] + \
        [fe[2][t] + zero + neg(f0[t]) for t in range(r)]
    rank_G = F.rank(G)
    xr = [F.random_element(rng) for _ in range(3)]
    fr = fmat(xr)
    rho = F.rank([f0[t] + fr[t] for t in range(r)]) - m
    l = span - m
    d = 3 * m - rank_G
    h = m - d
    return dict(support=support, rank_f0=rank_f0, span=span, rank_G=rank_G, l=l, h=h, d=d,
                Delta=2 * h - l, rho_est=rho)


def lambdas(V, R, B):
    p = V["p"]
    dirs = directions(p)
    cls = left_classes(V, dirs)
    out = {}
    for k in (2, 3):
        rows = []
        for U in itertools.combinations(range(len(dirs)), k):
            Us = set(U)
            RU = [t for t in range(V["r"]) if not (cls[t][1] & Us)]
            rows.append(([dlabel(dirs[j]) for j in U], rank_bareiss([B[t] for t in RU], R)))
        out[k] = rows
    return out


def main():
    names = sys.argv[1:] or [V["name"] for V in all_verfahren()]
    Vs = [V for V in all_verfahren() if V["name"] in names]
    fields = {}
    rng = random.Random(SEED)
    collected = []
    print(HINWEIS)
    print()
    for V in Vs:
        p, m, r = V["p"], V["m"], V["r"]
        q = p
        R = POLY[p]
        if p not in fields:
            fields[p] = ZechField(p, EXT_DEGREE[p])
        F = fields[p]
        t0 = time.time()
        print("Verfahren %s über GF(%d), m = %d, r = %d, M = r - 4m = %d" % (V["name"], p, m, r, r - 4 * m))
        Wm = [[w[i][l] for (al, be, w) in V["terms"]] for i in range(3) for l in range(m)]
        print("  Rang von W (3m x r über GF(%d)): %d (3m = %d)" % (p, rank_mod_p(Wm, p), 3 * m))
        Lp = pencils(V, R)
        B = b_matrix(V, R)
        lam = lambdas(V, R, B)
        exact = []
        randoms = []
        for label, x0, compl in x0_choices(R):
            t = time.time()
            Q = quantities_exact(V, R, Lp, B, x0, compl)
            exact.append((label, Q))
            print("  exakt über K(z), x0 = %-14s Träger %d/%d, rank f0 = %d, l = %d, h = %d, d = %d, "
                  "Delta = %d  (rank[f_e1 f_e2 f_e3] = %d, rank G = %d)  %.1fs"
                  % (label, Q["support"], r, Q["rank_f0"], Q["l"], Q["h"], Q["d"], Q["Delta"],
                     Q["span"], Q["rank_G"], time.time() - t))
        for i in range(RANDOM_TRIALS):
            Q = quantities_random(V, F, rng)
            randoms.append(Q)
            print("  Zufallsstelle %d in GF(%d^%d) (z und x0 zufällig): Träger %d/%d, rank f0 = %d, "
                  "l = %d, h = %d, d = %d, Delta = %d, rho (Schätzung, zufälliges x) = %d"
                  % (i + 1, p, EXT_DEGREE[p], Q["support"], r, Q["rank_f0"], Q["l"], Q["h"], Q["d"],
                     Q["Delta"], Q["rho_est"]))
        M = r - 4 * m
        entry = {"name": V["name"], "p": p, "m": m, "r": r, "M": M, "exact": [], "random": randoms}
        for label, Q in exact:
            l, h, d, D = Q["l"], Q["h"], Q["d"], Q["Delta"]
            e = r - 5 * m
            checks = [
                ("l <= M", l <= M),
                ("h <= m", h <= m),
                ("(1) 2m + h <= l + 2M", 2 * m + h <= l + 2 * M),
                ("(1) 2e >= h - l", 2 * e >= h - l),
                ("Delta >= 0", D >= 0),
                ("(4) d <= (q^3+1) Delta", d <= (q ** 3 + 1) * D),
                ("(6) d <= (q^2+q-1) Delta", d <= (q * q + q - 1) * D),
            ]
            print("  Ungleichungen bei x0 = %s: %s" % (label, ", ".join("%s: %s" % (a, "ja" if b else "nein")
                                                                       for a, b in checks)))
            ex = dict(Q, x0=label, checks={a: b for a, b in checks}, slack={})
            for k in (2, 3):
                sl = [((k - 2) * D + lv - d, U) for U, lv in lam[k]]
                mn = min(s for s, _ in sl)
                neg = sum(1 for s, _ in sl if s < 0)
                arg = [U for s, U in sl if s == mn]
                ex["slack"][str(k)] = {"min": mn, "argmin": arg, "negative": neg, "n_sets": len(sl)}
                print("    (9) mit k = %d: Schlupf (k-2)Delta + lambda_U - d, min %d bei %s; "
                      "Mengen mit negativem Schlupf: %d von %d"
                      % (k, mn, "; ".join("{" + ",".join(U) + "}" for U in arg[:6]) +
                         (" ..." if len(arg) > 6 else ""), neg, len(sl)))
            entry["exact"].append(ex)
        entry["seconds"] = round(time.time() - t0, 1)
        collected.append(entry)
        print("  Laufzeit %.1fs" % (time.time() - t0))
        print(flush=True)
    write_json_with_note(os.path.join(HERE, "ausgabe", "normalform.json"), {"verfahren": collected})


if __name__ == "__main__":
    main()
