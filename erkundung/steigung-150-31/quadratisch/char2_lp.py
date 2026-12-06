"""Exact LP over the profile sizes for the slope question in characteristic 2.

Normalisation m = 1.  Minimise x = 5r - 24m.  The slope is (24 + x*)/5.
All arithmetic uses fractions.Fraction; the simplex uses Bland's rule.
Every scenario prints the optimum, an optimal vertex and a dual certificate
that is re-checked exactly (sum of multiplied rows reproduces 6m <= k x).
"""
from fractions import Fraction as Fr
import itertools, sys

VARS = ["v", "g", "d", "e", "h", "s", "n", "x", "B", "R", "nu", "eps", "sig",
        "t", "EE", "dl"]
IX = {name: i for i, name in enumerate(VARS)}


def row(**kw):
    r = [Fr(0)] * len(VARS)
    for k, val in kw.items():
        r[IX[k]] += Fr(val)
    return r


def base_constraints():
    """(row, rhs, kind, label) with kind 'le' or 'eq'; m = 1 sits in rhs."""
    C = []
    # DIM1: x = v + g + 2d + 2e + h
    C.append((row(x=1, v=-1, g=-1, d=-2, e=-2, h=-1), 0, "eq", "DIM1"))
    # DIM2: 5s = 3m - 8x + 10g + 15d + 15e + 5h
    C.append((row(s=5, x=8, g=-10, d=-15, e=-15, h=-5), 3, "eq", "DIM2"))
    # n = s + v
    C.append((row(n=1, s=-1, v=-1), 0, "eq", "n=s+v"))
    return C


def free_chain():
    """Characteristic-free constraints taken from Paket 14 (bericht-14)."""
    C = []
    C.append((row(s=1, t=-1, B=-1), 0, "le", "s<=t+B"))
    C.append((row(t=2, B=-1, EE=-1), 0, "le", "2t<=B+EE"))
    C.append((row(t=2, B=-1, nu=-2), 0, "le", "2t<=B+2nu"))
    C.append((row(t=2, B=-1, R=-2), 0, "le", "2t<=B+2R"))
    C.append((row(EE=1, d=-1), 0, "le", "EE<=d"))
    C.append((row(EE=1, R=-2), 0, "le", "EE<=2R"))
    C.append((row(B=1, R=1, eps=-1, sig=-1), 0, "le", "B+R<=eps+sig"))
    C.append((row(eps=1, g=-1, d=-2), 0, "le", "eps<=g+2d"))
    C.append((row(nu=1, sig=1, g=-1, d=-2), 0, "le", "nu+sig<=g+2d"))
    C.append((row(nu=1, eps=-1), 0, "le", "nu<=eps"))
    C.append((row(t=1, s=-1), 0, "le", "t<=s"))
    C.append((row(t=1, n=-1, B=1), 0, "le", "t<=n-B"))
    C.append((row(B=1, n=-1), 0, "le", "B<=n"))
    return C


def r43():
    """New characteristic-free lemma R43 (this report, section 4)."""
    return [
        (row(s=1, B=-3, EE=-3, t=5, nu=-4), 0, "le", "R43a: s<=3B+3EE-5t+4nu"),
        (row(s=1, t=-1, B=-3, nu=-4), 0, "le", "R43b: s<=t+3B+4nu"),
    ]


def quadratic(delta_mode):
    """6(n-B) <= n + 5v + qY + 3 EE + dl, qY <= 4nu + h (Q12, Q18, Q20)."""
    C = [(row(n=5, B=-6, v=-5, nu=-4, h=-1, EE=-3, dl=-1), 0, "le",
          "Q18+Q12+Q20 with delta")]
    if delta_mode == "zero":
        C.append((row(dl=1), 0, "le", "delta=0 (2!=0)"))
    elif delta_mode == "D1":
        C.append((row(dl=1, h=-1, v=-1, B=-2), 0, "le", "delta<=h+v+2B"))
        C.append((row(dl=1, h=-1, v=-1, B=-1, t=-1), 0, "le", "delta<=h+v+B+t"))
    elif delta_mode == "hvB":
        C.append((row(dl=1, h=-1, v=-1, B=-1), 0, "le", "delta<=h+v+B (only if t-part vanishes)"))
    elif delta_mode == "free":
        C = []
    return C


def simplex_min(c, A_le, b_le, A_eq, b_eq):
    """min c.z, A_le z <= b_le, A_eq z = b_eq, z >= 0.  Exact, Bland's rule.
    Returns (value, z, y_le, y_eq) with duals such that
    c - y_le A_le - y_eq A_eq >= 0 componentwise and y_le <= 0."""
    nv = len(c)
    rows = []
    rhs = []
    # slack for <=, artificial for every row (after sign fix)
    nle, neq = len(A_le), len(A_eq)
    m_ = nle + neq
    ncol = nv + nle + m_
    sign = []
    for i in range(nle):
        r = list(A_le[i]) + [Fr(0)] * nle + [Fr(0)] * m_
        r[nv + i] = Fr(1)
        bi = Fr(b_le[i])
        sg = 1
        if bi < 0:
            r = [-a for a in r]
            bi = -bi
            sg = -1
        r[nv + nle + i] = Fr(1)
        rows.append(r)
        rhs.append(bi)
        sign.append(sg)
    for i in range(neq):
        r = list(A_eq[i]) + [Fr(0)] * nle + [Fr(0)] * m_
        bi = Fr(b_eq[i])
        sg = 1
        if bi < 0:
            r = [-a for a in r]
            bi = -bi
            sg = -1
        r[nv + nle + nle + i] = Fr(1)
        rows.append(r)
        rhs.append(bi)
        sign.append(sg)
    basis = [nv + nle + i for i in range(m_)]

    def run(cost, allowed):
        while True:
            # reduced costs
            cb = [cost[j] for j in basis]
            red = []
            for j in range(ncol):
                if not allowed[j]:
                    red.append(Fr(0))
                    continue
                z = sum(cb[i] * rows[i][j] for i in range(m_))
                red.append(cost[j] - z)
            enter = None
            for j in range(ncol):
                if allowed[j] and red[j] < 0 and j not in basis:
                    enter = j
                    break
            if enter is None:
                return
            best = None
            for i in range(m_):
                if rows[i][enter] > 0:
                    ratio = rhs[i] / rows[i][enter]
                    if best is None or ratio < best[0] or (ratio == best[0] and basis[i] < basis[best[1]]):
                        best = (ratio, i)
            if best is None:
                raise RuntimeError("unbounded")
            piv = best[1]
            pv = rows[piv][enter]
            rows[piv] = [a / pv for a in rows[piv]]
            rhs[piv] = rhs[piv] / pv
            for i in range(m_):
                if i != piv and rows[i][enter] != 0:
                    f = rows[i][enter]
                    rows[i] = [a - f * b for a, b in zip(rows[i], rows[piv])]
                    rhs[i] = rhs[i] - f * rhs[piv]
            basis[piv] = enter

    # phase 1
    cost1 = [Fr(0)] * (nv + nle) + [Fr(1)] * m_
    run(cost1, [True] * ncol)
    if sum(rhs[i] for i in range(m_) if basis[i] >= nv + nle) != 0:
        return None
    # drive artificials out where possible
    for i in range(m_):
        if basis[i] >= nv + nle:
            for j in range(nv + nle):
                if rows[i][j] != 0 and j not in basis:
                    pv = rows[i][j]
                    rows[i] = [a / pv for a in rows[i]]
                    rhs[i] = rhs[i] / pv
                    for k in range(m_):
                        if k != i and rows[k][j] != 0:
                            f = rows[k][j]
                            rows[k] = [a - f * b for a, b in zip(rows[k], rows[i])]
                            rhs[k] = rhs[k] - f * rhs[i]
                    basis[i] = j
                    break
    cost2 = list(c) + [Fr(0)] * nle + [Fr(0)] * m_
    allowed = [True] * (nv + nle) + [False] * m_
    for i in range(m_):
        if basis[i] >= nv + nle:
            allowed[basis[i]] = True  # stays at zero (redundant row)
    run(cost2, allowed)
    z = [Fr(0)] * ncol
    for i in range(m_):
        z[basis[i]] = rhs[i]
    val = sum(c[j] * z[j] for j in range(nv))
    return val, z[:nv]


def certificate(constraints, obj):
    """Exact dual check: find multipliers by solving the dual LP, then verify."""
    # dual of  min obj.z  s.t. A_le z <= b_le, A_eq z = b_eq, z >= 0:
    # max  b_le.y + b_eq.w  s.t. A_le^T y + A_eq^T w <= obj, y <= 0, w free.
    # write y = -p (p >= 0), w = w1 - w2.
    le = [(r, b) for r, b, k, _ in constraints if k == "le"]
    eq = [(r, b) for r, b, k, _ in constraints if k == "eq"]
    nvar = len(VARS)
    # variables: p (len le), w1, w2 (len eq)
    ncol = len(le) + 2 * len(eq)
    A = []
    bb = []
    for j in range(nvar):
        rr = [-le[i][0][j] for i in range(len(le))]
        rr += [eq[i][0][j] for i in range(len(eq))]
        rr += [-eq[i][0][j] for i in range(len(eq))]
        A.append(rr)
        bb.append(obj[j])
    cost = [Fr(le[i][1]) for i in range(len(le))]  # minimise b_le.p - b_eq.w
    cost += [-Fr(eq[i][1]) for i in range(len(eq))]
    cost += [Fr(eq[i][1]) for i in range(len(eq))]
    res = simplex_min(cost, A, bb, [], [])
    val, z = res
    p = z[:len(le)]
    w = [z[len(le) + i] - z[len(le) + len(eq) + i] for i in range(len(eq))]
    # verify: obj - sum(-p_i * le_i) - sum(w_i * eq_i) >= 0 componentwise
    comb = [Fr(0)] * nvar
    for i in range(len(le)):
        for j in range(nvar):
            comb[j] += -p[i] * le[i][0][j]
    for i in range(len(eq)):
        for j in range(nvar):
            comb[j] += w[i] * eq[i][0][j]
    slack = [obj[j] - comb[j] for j in range(nvar)]
    assert all(sv >= 0 for sv in slack), slack
    bound = sum(-p[i] * Fr(le[i][1]) for i in range(len(le))) + \
        sum(w[i] * Fr(eq[i][1]) for i in range(len(eq)))
    labels_le = [lab for r, b, k, lab in constraints if k == "le"]
    labels_eq = [lab for r, b, k, lab in constraints if k == "eq"]
    used = [(labels_le[i], p[i]) for i in range(len(le)) if p[i] != 0]
    used += [(labels_eq[i], w[i]) for i in range(len(eq)) if w[i] != 0]
    return bound, used


def solve(name, constraints):
    obj = row(x=1)
    A_le = [r for r, b, k, _ in constraints if k == "le"]
    b_le = [b for r, b, k, _ in constraints if k == "le"]
    A_eq = [r for r, b, k, _ in constraints if k == "eq"]
    b_eq = [b for r, b, k, _ in constraints if k == "eq"]
    val, z = simplex_min(obj, A_le, b_le, A_eq, b_eq)
    dual_val, used = certificate(constraints, obj)
    assert dual_val == val, (dual_val, val)
    slope = (24 + val) / 5
    print(f"== {name}")
    print(f"   x*/m = {val}   slope = {slope} = {float(slope):.7f}")
    print("   vertex (per m):", {VARS[j]: z[j] for j in range(len(VARS)) if z[j] != 0})
    print("   dual multipliers (x >= value certified):")
    for lab, mu in used:
        print(f"      {mu}  * [{lab}]")
    return val


if __name__ == "__main__":
    B0 = base_constraints()
    res = {}
    res["S0  2!=0: chain + Q21 (delta=0)"] = B0 + free_chain() + quadratic("zero")
    res["S1  any char: Paket-14 chain only"] = B0 + free_chain()
    res["S2  char 2: chain + Q18 with delta<=min(h+v+2B,h+v+B+t)"] = B0 + free_chain() + quadratic("D1")
    res["S3  char 2: chain + Q18 with delta<=h+v+B (t-part assumed 0)"] = B0 + free_chain() + quadratic("hvB")
    res["S4  any char: chain + R43"] = B0 + free_chain() + r43()
    res["S5  char 2: chain + R43 + Q18 delta<=min(h+v+2B,h+v+B+t)"] = B0 + free_chain() + r43() + quadratic("D1")
    res["S6  2!=0: chain + R43 + Q21"] = B0 + free_chain() + r43() + quadratic("zero")
    res["S7  char 2: chain + R43 + Q18 delta<=h+v+B (t-part assumed 0)"] = B0 + free_chain() + r43() + quadratic("hvB")
    for name, C in res.items():
        solve(name, C)
