"""Exact check of the integer certificate for 354 m <= 73 r in the row forms of the Lean tree.

Each row is a pair (lhs, rhs) of linear forms (dicts variable -> int); an inequality means
lhs <= rhs, an equation lhs = rhs. The certificate claims

    sum_ineq w * (rhs - lhs) + sum_eq w * (rhs - lhs) == 73 x - 18 m - 140 e - 55 h - 5 aS,

so that 73 x >= 18 m + 140 e + 55 h* + 5 a''_S >= 18 m, and with x = 5 r - 24 m this gives
365 r >= 1770 m, i.e. 73 r >= 354 m. Variable names follow the Lean names:
  x, m, v, g, d, e, h (= hStar), n, s (= dim V0), B (= bE), R (= rE l), EE (= dim EE),
  eps (= epsilon l), sig (= dim w_l(ker u_l)), nu (= nu l), dT (= delta), u (= uU = uDim),
  q (= qOm = qDim), us (= uS), ell (= ell = dim M_Y), DS (= dS), aS, qY, L (= dim HP2).
Only the Python standard library is used.
"""
from collections import defaultdict


def form(**kw):
    return dict(kw)


def sub(a, b):
    out = defaultdict(int)
    for k, c in a.items():
        out[k] += c
    for k, c in b.items():
        out[k] -= c
    return {k: c for k, c in out.items() if c}


def add_scaled(acc, w, f):
    for k, c in f.items():
        acc[k] += w * c


# (Lean name, lhs, rhs, kind)
ROWS = {
    # equations
    "DIM1 (slope_dimension_identities.1)":
        (form(x=1), form(v=1, g=1, d=2, e=2, h=1), "eq"),
    "DIM2 (slope_dimension_identities.2)":
        (form(s=5), form(m=3, x=-8, g=10, d=15, e=15, h=5), "eq"),
    "v = n - s (definition of v)":
        (form(v=1), form(n=1, s=-1), "eq"),
    "ell_eq":
        (form(ell=1), form(g=1, d=1, q=1, u=-1), "eq"),
    # inequalities lhs <= rhs
    "rank_EE_le": (form(EE=1), form(R=2), "le"),
    "bE_add_rE_le_eps_add_sig": (form(B=1, R=1), form(eps=1, sig=1), "le"),
    "nu_add_sigma_le": (form(nu=1, sig=1), form(g=1, d=2), "le"),
    "qOm_le": (form(q=1), form(g=1, d=1), "le"),
    "uS_add_nu_le": (form(us=1, nu=1), form(d=1, q=1), "le"),
    "dS_le": (form(DS=1), form(u=1, d=1, q=1), "le"),
    "rE_le_aS": (form(R=1), form(aS=1), "le"),
    "qY_le_ell": (form(qY=1), form(ell=1), "le"),
    "quadratic_target_bound": (form(L=1), form(n=1, v=5), "le"),
    "LPQ (hypothesis)": (form(n=6, B=-6), form(L=1, qY=1, EE=3, dT=1), "le"),
    "RET-v (hypothesis)":
        (form(dT=1), form(n=1, B=-1, v=4, qY=1, R=4, EE=-2, nu=2), "le"),
    "N0plus_moving": (form(s=2, B=1, R=1, aS=2), form(DS=3, nu=3), "le"),
    "eps_le_nu_add_uS": (form(eps=1), form(nu=1, us=1), "le"),
    "dS_le_u_add_uS_add_ell": (form(DS=1), form(u=1, us=1, ell=1), "le"),
}

WEIGHTS = {
    "DIM1 (slope_dimension_identities.1)": -25,
    "DIM2 (slope_dimension_identities.2)": -6,
    "v = n - s (definition of v)": 20,
    "ell_eq": 15,
    "rank_EE_le": 5,
    "bE_add_rE_le_eps_add_sig": 20,
    "nu_add_sigma_le": 20,
    "qOm_le": 50,
    "uS_add_nu_le": 25,
    "dS_le": 10,
    "rE_le_aS": 5,
    "qY_le_ell": 10,
    "quadratic_target_bound": 5,
    "LPQ (hypothesis)": 5,
    "RET-v (hypothesis)": 5,
    "N0plus_moving": 5,
    "eps_le_nu_add_uS": 20,
    "dS_le_u_add_uS_add_ell": 5,
}

TARGET = form(x=73, m=-18, e=-140, h=-55, aS=-5)


def main():
    acc = defaultdict(int)
    for name, w in WEIGHTS.items():
        lhs, rhs, kind = ROWS[name]
        if kind == "le":
            assert w >= 0, name
        add_scaled(acc, w, sub(rhs, lhs))
    got = {k: c for k, c in acc.items() if c}
    ok = got == TARGET
    print("combination:", dict(sorted(got.items())))
    print("target     :", dict(sorted(TARGET.items())))
    print("certificate", "OK" if ok else "FAILS")
    # 73 x >= 18 m with x = 5 r - 24 m:  365 r >= 1770 m  <=>  73 r >= 354 m
    assert 73 * 5 == 365 and 73 * 24 + 18 == 1770 and 1770 == 5 * 354 and 365 == 5 * 73
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
