#!/usr/bin/env python3
"""Reserve table for the hypothesis (2 : K) != 0.

Exact arithmetic only (integers and fractions). No external packages.

Notation (as in SlopeDimensions.lean): x = 5r - 24m, defects v, g, d, e, h (= hStar),
s = dim V0, n = dim H = v + s, eps = dim range(u_l) <= g + 2d, nu <= eps.

Facts used (with their Lean sources, see bestandsaufnahme.md):
  DIM1  x = v + g + 2d + 2e + h                               (char-free)
  DIM2  5s = 3m - 8x + 10g + 15d + 15e + 5h                   (char-free)
  K39a  s > 0  -> v >= 2                                      (char-free)
  K39b  s >= 2 -> v >= 3                                      (char-free)
  KI    5s <= 12g + 24d + h - 2nu (+ slack)                   (W1 via T-18, and W2)
  K52   d = 0 -> 6n <= dim S + c,  dim S = r - 3m - g         (W1 via T-17, and W2)
  P11   d = 0 -> s = 0                                        (char-free, Paket 11)
  U14   d = 0 -> s <= 2g                                      (char-free, usp_le_g + zero_d_s_bound)

Scenarios:
  orig      : KI and K52 as in the code.
  W1H       : W1 only in the Hasse form (S n U).  Then KI is available only where d = 0
              (there brentU = brentQ = 0 by T-69 and T-70'), K52 stays (needs W2 only),
              P11 is available.  For d >= 1 the code bounds dim(S n U) nowhere.
  W1H+t     : as W1H, but assuming dim((ker u_l).map w_l) <= (eps - nu) + t for d >= 1,
              i.e. KI with slack 6t.  Hypothetical, used to measure the tolerance.
  W2+c      : KI with slack c, K52 with slack c.
  both+c    : W1H and W2+c together.
"""

from fractions import Fraction as Fr
from itertools import combinations, product

# ----------------------------------------------------------------------------
# Part 1: integral profile enumeration for fixed (m, r)
# ----------------------------------------------------------------------------


def profiles(m, r):
    """All integral (v,g,d,e,h,s,n) with DIM1, DIM2, nonnegativity."""
    x = 5 * r - 24 * m
    out = []
    if x < 0:
        return out
    for v, g, d, e in product(range(x + 1), repeat=4):
        h = x - v - g - 2 * d - 2 * e
        if h < 0:
            continue
        num = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * h
        if num < 0 or num % 5:
            continue
        s = num // 5
        out.append(dict(m=m, r=r, x=x, v=v, g=g, d=d, e=e, h=h, s=s, n=v + s))
    return out


def ki_ok(p, slack):
    # worst case over eps <= g + 2d and 0 <= nu <= eps is nu = 0, eps = g + 2d
    return 5 * p["s"] <= 12 * p["g"] + 24 * p["d"] + p["h"] + slack


def survives(p, uses, scen):
    """Does profile p survive all facts in `uses` under scenario scen?

    uses: subset of {"KI", "K39a", "K39b", "K52", "P11", "U14"} actually used by the proof
    scen: dict with keys c (W2 slack) and ki_d1 (KI slack for d >= 1, None = unusable)
    """
    v, g, d, s, n = p["v"], p["g"], p["d"], p["s"], p["n"]
    if "K39a" in uses and s > 0 and v < 2:
        return False
    if "K39b" in uses and s >= 2 and v < 3:
        return False
    if "KI" in uses and (d == 0 or scen["ki_d1"] is not None):
        slack = scen["c"] + (scen["ki_d1"] if d >= 1 else 0)
        if not ki_ok(p, slack):
            return False
    if "K52" in uses and d == 0:
        dimS = p["r"] - 3 * p["m"] - g
        if not 6 * n <= dimS + scen["c"]:
            return False
    if "P11" in uses and d == 0 and s != 0:
        return False
    if "U14" in uses and d == 0 and s > 2 * g:
        return False
    return True


def scenarios():
    # c: slack of W2 (in KI and in K52); ki_d1: extra slack of KI for d >= 1 (None = KI unusable)
    yield "orig", dict(c=0, ki_d1=0)
    yield "W1H", dict(c=0, ki_d1=None)
    for t in (1, 2, 3):
        yield f"W1H+t={t}", dict(c=0, ki_d1=6 * t)
    for c in (1, 2, 3):
        yield f"W2+c={c}", dict(c=c, ki_d1=0)
    for c in (1, 2, 3):
        yield f"both+c={c}", dict(c=c, ki_d1=None)


def fmt(p):
    return "(v,g,d,e,h*,n,s)=({v},{g},{d},{e},{h},{n},{s})".format(**p)


def finite_case(name, m, r, uses, extra=()):
    print(f"\n== {name}: m={m}, r={r}, x={5*r-24*m}, facts used: {sorted(uses)}")
    for label, scen in scenarios():
        for add in [()] + [tuple(extra)] if extra else [()]:
            u = set(uses) | set(add)
            surv = [p for p in profiles(m, r) if survives(p, u, scen)]
            tag = label + (" +" + "+".join(add) if add else "")
            verdict = "holds" if not surv else "BREAKS"
            shown = "; ".join(fmt(p) for p in surv[:4]) + (" ..." if len(surv) > 4 else "")
            print(f"  {tag:22s} {verdict:7s} {shown}")


# ----------------------------------------------------------------------------
# Part 2: one above Yang, x in [2, 6]
# ----------------------------------------------------------------------------


def yang_plus_one_failures(ms, uses, scen):
    """Return list of m in ms for which some admissible profile survives."""
    bad = []
    for m in ms:
        for x in range(2, 7):
            if (24 * m + x) % 5:
                continue
            r = (24 * m + x) // 5
            if any(survives(p, uses, scen) for p in profiles(m, r)):
                bad.append(m)
                break
    return bad


def yang_plus_one():
    print("\n== One above Yang (24m+7 <= 5R), short lengths 2 <= x <= 6")
    big = range(3, 401)
    sets = {
        "m>=17 proof (KI,K39a,K39b,K52)": {"KI", "K39a", "K39b", "K52"},
        "m>=17 proof + P11": {"KI", "K39a", "K39b", "K52", "P11"},
        "m=12,13 proof (K39b,K52)": {"K39b", "K52"},
        "m=12,13 proof, K52 replaced by P11": {"K39b", "P11"},
        "only char-free facts (K39a,K39b,P11)": {"K39a", "K39b", "P11"},
    }
    for name, uses in sets.items():
        print(f"  -- {name}")
        for label, scen in scenarios():
            bad = yang_plus_one_failures(big, uses, scen)
            bad12 = [m for m in bad if m in (12, 13)]
            bad17 = [m for m in bad if m >= 17]
            # threshold: smallest m0 such that no failure in [m0, 400]
            m0 = (max(bad) + 1) if bad else 3
            print(f"     {label:12s} m=12/13 fail: {bad12 or '-'}; "
                  f"failures m>=17 (first 8): {bad17[:8] or '-'}; all m >= {m0} hold (checked to 400)"
                  + ("  [no threshold below 400]" if bad and max(bad) >= 395 else ""))
    print("  -- residues mod 5 of failing m in [17, 400], and failing m in [3, 60]")
    for name, uses in {
        "m>=17 proof + P11": {"KI", "K39a", "K39b", "K52", "P11"},
        "only char-free facts (K39a,K39b,P11)": {"K39a", "K39b", "P11"},
        "only char-free facts (K39a,K39b,U14)": {"K39a", "K39b", "U14"},
    }.items():
        for label, scen in scenarios():
            if name.startswith("only") and label != "orig":
                continue  # these facts do not depend on W1, W2
            bad = yang_plus_one_failures(range(3, 401), uses, scen)
            res = sorted({m % 5 for m in bad if m >= 17})
            small = [m for m in bad if m <= 60]
            print(f"     {name:38s} {label:12s} residues {res}; failing m <= 60: {small}")
    # analytic tail: for m with 3m - 48 > 16*6 + 6 + slack the KI alone contradicts s
    print("     tail argument: s >= (3m-8x)/5 >= (3m-48)/5 and KI gives 5s <= 12g+24d+h+slack <= 72+slack,"
          " so KI alone contradicts once 3m > 120 + slack (m >= 46 for slack <= 18).")


# ----------------------------------------------------------------------------
# Part 3: slopes by exact LP (vertex enumeration with fractions)
# ----------------------------------------------------------------------------


def solve(A, b):
    """Solve square system A y = b exactly; None if singular."""
    n = len(A)
    M = [list(map(Fr, A[i])) + [Fr(b[i])] for i in range(n)]
    for col in range(n):
        piv = next((i for i in range(col, n) if M[i][col] != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        for i in range(n):
            if i != col and M[i][col] != 0:
                f = M[i][col] / M[col][col]
                M[i] = [a - f * c for a, c in zip(M[i], M[col])]
    return [M[i][n] / M[i][i] for i in range(n)]


def lp_max(names, obj, eqs, les):
    """max obj.y s.t. eqs (A y = b), les (A y <= b), y >= 0. Bounded assumed."""
    nv = len(names)
    rows = [(a, bb) for a, bb in les] + [([-1 if j == i else 0 for j in range(nv)], 0) for i in range(nv)]
    best, arg = None, None
    need = nv - len(eqs)
    for sub in combinations(range(len(rows)), need):
        A = [a for a, _ in eqs] + [rows[i][0] for i in sub]
        b = [bb for _, bb in eqs] + [rows[i][1] for i in sub]
        y = solve(A, b)
        if y is None:
            continue
        if any(sum(Fr(a[j]) * y[j] for j in range(nv)) > bb for a, bb in rows):
            continue
        val = sum(Fr(obj[j]) * y[j] for j in range(nv))
        if best is None or val > best:
            best, arg = val, y
    return best, dict(zip(names, arg)) if arg else None


def slope_from_mu(mu):
    """x = 5r - 24m <= m/mu  =>  r/m >= (24 + 1/mu)/5."""
    return (24 + 1 / mu) / 5


def slopes():
    print("\n== Slopes (asymptotic, x normalised to 1; constants do not change the slope)")
    names = ["m", "v", "g", "d", "e", "h", "s", "nu", "eps"]
    idx = {k: i for i, k in enumerate(names)}

    def row(**kw):
        a = [0] * len(names)
        for k, val in kw.items():
            a[idx[k]] = val
        return a

    BIG = 10 ** 6
    cap = (row(m=1), BIG)  # cap to detect unbounded problems
    dim1 = (row(v=1, g=1, d=2, e=2, h=1), 1)
    dim2 = (row(s=5, m=-3, g=-10, d=-15, e=-15, h=-5), -8)
    epsle = (row(eps=1, g=-1, d=-2), 0)
    nule = (row(nu=1, eps=-1), 0)
    obj = row(m=1)

    variants = {
        # 5s <= 12 eps - 2 nu + h  (original KI, eps <= g + 2d)
        "606/125 orig (KI)": [(row(s=5, eps=-12, nu=2, h=-1), 0)],
        # sigma <= eps: 5s <= h + 12 eps + 4 nu
        "606/125, W1 Hasse with hypothetical sigma <= eps": [(row(s=5, eps=-12, nu=-4, h=-1), 0)],
        # W2 diagonal fully lost (dim K2 <= qY + 3 dim EE + 3 dim HE): 2s <= 3v + 12eps - 2nu + h
        "606/125, W2 diagonal lost (+3 dim HE)": [(row(s=2, v=-3, eps=-12, nu=2, h=-1), 0)],
        # no KI at all
        "606/125 without KI": [],
    }
    for name, extra in variants.items():
        mu, arg = lp_max(names, obj, [dim1, dim2], [epsle, nule, cap] + extra)
        if mu is None or mu >= BIG:
            print(f"  {name:52s} unbounded: no bound on m/x beyond x >= 0, i.e. only slope 24/5")
            continue
        sl = slope_from_mu(mu)
        print(f"  {name:52s} max m/x = {mu}, slope r/m >= {sl} = {float(sl):.6f}")

    # Paket f: s <= 6 eps', eps' = dim E <= 3(g+d)
    names_f = ["m", "v", "g", "d", "e", "h", "s", "E"]
    idf = {k: i for i, k in enumerate(names_f)}

    def rowf(**kw):
        a = [0] * len(names_f)
        for k, val in kw.items():
            a[idf[k]] = val
        return a

    d1 = (rowf(v=1, g=1, d=2, e=2, h=1), 1)
    d2 = (rowf(s=5, m=-3, g=-10, d=-15, e=-15, h=-5), -8)
    Ele = (rowf(E=1, g=-3, d=-3), 0)
    for name, extra in {
        "2115/440 orig (s <= 6 dim E)": [(rowf(s=1, E=-6), 0)],
        "2115/440, W3 lost (s <= dim W + 4 dim E, dim W <= s)": [],
    }.items():
        mu, _ = lp_max(names_f, rowf(m=1), [d1, d2], [Ele, (rowf(m=1), BIG)] + extra)
        if mu is None or mu >= BIG:
            print(f"  {name:52s} unbounded: no bound on m/x beyond x >= 0, i.e. only slope 24/5")
            continue
        sl = slope_from_mu(mu)
        print(f"  {name:52s} max m/x = {mu}, slope r/m >= {sl} = {float(sl):.6f}")


def additive_constants():
    """Effect of a constant slack on the two slope theorems, and where they beat Yang."""
    print("\n== Constant slack in the slope theorems")

    def ceil_div(a, b):
        return -((-a) // b)

    # 606/125: 6m <= 25x + 2*Delta  <=>  606 m <= 125 r + 2 Delta   (Delta = slack in KI)
    for c in (0, 1, 2, 3):
        first = None
        last_not = None
        for m in range(1, 2001):
            yang = ceil_div(24 * m + 2, 5)
            new = ceil_div(606 * m - 2 * c, 125)
            if new > yang:
                first = first or m
            else:
                last_not = m
        print(f"  606m <= 125R + {2*c:2d}: beats Yang's ceiling first at m={first}; "
              f"from m={last_not+1 if last_not else 1} on for every m (checked to 2000)")
    print("  (W1H+t enters KI with slack 6t, hence 606m <= 125R + 12t; W2+c gives 606m <= 125R + 2c)")
    for t in (1, 2, 3):
        last_not = max(m for m in range(1, 2001)
                       if ceil_div(606 * m - 12 * t, 125) <= ceil_div(24 * m + 2, 5))
        print(f"  606m <= 125R + {12*t:2d}: above Yang's ceiling for every m >= {last_not+1} (checked to 2000)")
    # 2115/440 with s <= 6 dim E + c gives 3m <= 88x + c, i.e. 2115 m <= 440 r + c
    for c in (0, 1, 2, 3):
        first = None
        last_not = None
        for m in range(1, 4001):
            yang = ceil_div(24 * m + 2, 5)
            new = ceil_div(2115 * m - c, 440)
            if new > yang:
                first = first or m
            else:
                last_not = m
        print(f"  2115m <= 440R + {c}: beats Yang's ceiling first at m={first}; "
              f"from m={last_not+1 if last_not else 1} on for every m (checked to 4000)")


def check_derivations():
    """Spot checks of the hand derivations used in the report."""
    print("\n== Spot checks of derived inequalities")
    # quadratic_master from KI + DIM1 + DIM2 (with slack Delta):
    # 6m + 9v + 5g + 48e + 17h + 4nu <= 25x + 2 Delta
    ok = True
    for v, g, d, e, h, nu in product(range(4), repeat=6):
        x = v + g + 2 * d + 2 * e + h
        for m in range(0, 40):
            num = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * h
            if num % 5:
                continue
            s = num // 5
            for D in (0, 1, 2, 3, 6):
                ki = 5 * s <= 12 * g + 24 * d + h - 2 * nu + D
                master = 6 * m + 9 * v + 5 * g + 48 * e + 17 * h + 4 * nu <= 25 * x + 2 * D
                if ki and not master:
                    ok = False
    print(f"  KI(+D) & DIM1 & DIM2 => master(+2D): {'ok' if ok else 'FAILED'}")
    # profile margins at K52 for <3,2,9> profiles A and B
    for name, (n, g) in {"A": (3, 0), "B": (4, 1)}.items():
        print(f"  <3,2,9> profile {name}: 6n = {6*n}, dim S = 17 - g = {17-g}, margin = {17-g-6*n}")


# ----------------------------------------------------------------------------
# Part 4: what a weak, characteristic-free kernel inequality for d >= 1 would give
# ----------------------------------------------------------------------------


def weak_ki_ok(p, variant, K):
    """Weak kernel inequality, only required for d >= 1 (d = 0 is covered by P11)."""
    v, g, d, h, s = p["v"], p["g"], p["d"], p["h"], p["s"]
    if variant == "KI+K":  # 5s <= 12g + 24d + h + K
        return 5 * s <= 12 * g + 24 * d + h + K
    if variant == "diag+K":  # W2 diagonal lost: 2s <= 3v + h + 12(g + 2d) + K
        return 2 * s <= 3 * v + h + 12 * (g + 2 * d) + K
    if isinstance(variant, tuple) and variant[0] == "lin":  # s <= A x + B
        A, B = variant[1], variant[2]
        return s <= A * p["x"] + B
    raise ValueError(variant)


def weak_holds(m, r, variant, K):
    for p in profiles(m, r):
        if p["s"] > 0 and p["v"] < 2:
            continue
        if p["s"] >= 2 and p["v"] < 3:
            continue
        if p["d"] == 0 and p["s"] != 0:
            continue
        if p["d"] >= 1 and not weak_ki_ok(p, variant, K):
            continue
        return False, p
    return True, None


def weak_kernel():
    print("\n== Weak char-free kernel inequality for d >= 1, together with K39a, K39b, P11")
    for variant in ("KI+K", "diag+K"):
        print(f"  -- variant {variant}")
        maxK20 = max((K for K in range(0, 60) if weak_holds(20, 97, variant, K)[0]), default=None)
        print(f"     <3,2,20>, r = 97: " + (f"holds for K <= {maxK20}" if maxK20 is not None
                                               else "breaks already at K = 0"))
        for K in (0, 1, 2, 3, 6, 12, 18, 30):
            bad = []
            for m in range(17, 401):
                for x in range(2, 7):
                    if (24 * m + x) % 5:
                        continue
                    if not weak_holds(m, (24 * m + x) // 5, variant, K)[0]:
                        bad.append(m)
                        break
            m0 = max(bad) + 1 if bad else 17
            print(f"     one above Yang, K = {K:2d}: failing m in [17,400]: {bad or '-'}; all m >= {m0} hold")


def linear_fallback():
    print("\n== Fallback: any char-free bound s <= A x + B for d >= 1 (with K39a, K39b, P11)")
    for A, B in ((1, 0), (3, 0), (3, 5), (6, 0)):
        mu = Fr(8 + 5 * A, 3)  # 3m - 8x <= 5s <= 5Ax + 5B, asymptotically m/x <= (8+5A)/3
        sl = slope_from_mu(mu)
        bad = []
        for m in range(17, 401):
            for x in range(2, 7):
                if (24 * m + x) % 5:
                    continue
                if not weak_holds(m, (24 * m + x) // 5, ("lin", A, B), 0)[0]:
                    bad.append(m)
                    break
        print(f"  A={A}, B={B}: slope r/m >= {sl} = {float(sl):.6f}; one above Yang fails for "
              f"m in {bad or '-'} (m in [17,400]); <3,2,20>: "
              f"{'holds' if weak_holds(20, 97, ('lin', A, B), 0)[0] else 'breaks'}")


if __name__ == "__main__":
    finite_case("<3,2,9> (SmallRanksNine)", 9, 44, {"KI", "K39a", "K39b", "K52"}, extra=("P11",))
    finite_case("<3,2,9>, profile route of Paket 11 (no KI)", 9, 44, {"K39a", "K39b", "K52", "P11"})
    finite_case("<3,2,20> (SmallRanks)", 20, 97, {"KI", "K39a"}, extra=("K39b", "P11"))
    finite_case("<3,2,14> (SmallRanks, with hTwo)", 14, 68, {"KI", "K39a"})
    finite_case("<3,2,14> (SmallRanksAnyChar)", 14, 68, {"K39b", "U14"})
    yang_plus_one()
    slopes()
    additive_constants()
    check_derivations()
    weak_kernel()
    linear_fallback()
