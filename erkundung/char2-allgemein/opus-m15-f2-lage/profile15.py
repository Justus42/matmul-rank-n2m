"""Profile list of a hypothetical binary scheme of length 74 for <3,2,15>,
recomputed from the definitions, compared with the two sources, and the
numbers used in the report (Satz-I classes, k_H tuples, Lemma S table,
quotient lists for Satz P / Satz P').

Sources compared:
  chatgpt-f2-kubik-m12-15/restlisten.json   (DIM, Kubik, 3n <= m)
  chatgpt-f2-architektur/architecture.json  (k-form after K, K+, Q0, SK)
Standard library only.
"""
import json
import sys
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
KUBIK = HERE.parent / "chatgpt-f2-kubik-m12-15" / "restlisten.json"
ARCH = HERE.parent / "chatgpt-f2-architektur" / "architecture.json"


def dim_list(m):
    r = 5 * m - 1
    x = 5 * r - 24 * m
    out = []
    for v, g, d, e, h in product(range(x + 1), repeat=5):
        if v + g + 2 * d + 2 * e + h != x:
            continue
        num = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * h
        if num < 0 or num % 5:
            continue
        s = num // 5
        out.append((v, g, d, e, h, v + s, s))
    return sorted(out)


def kubik_ok(p):
    v, g, d, e, h, n, s = p
    sharp = 3 * s if s <= 2 else (8 if s == 3 else 2 * s + 3)
    return sharp <= g + 2 * d


FILTERS = [
    ("Kubik", lambda m, p: kubik_ok(p)),
    ("d=0 => 3n<=m", lambda m, p: p[2] > 0 or 3 * p[5] <= m),
    ("Lemma F: s=0", lambda m, p: p[6] == 0),
    ("Q0", lambda m, p: p[2] > 0 or 6 * p[5] <= 2 * m - 1 - p[1]),
    ("2g<=d+e", lambda m, p: 2 * p[1] <= p[2] + p[3]),
]


def stages(m):
    rows = dim_list(m)
    st = [("DIM", rows)]
    for name, f in FILTERS:
        rows = [p for p in rows if f(m, p)]
        st.append((name, rows))
    return st


def rest(m):
    return stages(m)[-1][1]


def local_tuples(m, p):
    """(k_H, L, u, d_Omega, q) after the architecture's local filters
    (K, K+, (G3), T_H, HP3 budget), recomputed here with the same rules."""
    v, g, d, e, h, n, s = p
    k = 1
    S = 2 * m - k
    lo, hi = max(0, 3 * n - m), g + 2 * d
    if g == 0 and d > 0:
        hi -= 1
    out = []
    for rho in range(lo, hi + 1):
        kh = 3 * n - rho
        for L, u, do, q in product(range(3 * n, S + 1), range(2 * d + 1),
                                   range(d + 1), range(d + 1)):
            if kh > m or u < rho or u > do + q:
                continue
            if rho > 0 and rho >= do + q:
                continue
            if L > 6 * n - 3 * rho or not 3 * n <= 3 * kh - L <= m + k:
                continue
            if kh == m and L != S:
                continue
            if S - L > 3 * (m - kh):
                continue
            a = 3 * kh - L
            HP3lo = max(3 * kh, L - u + 3 * n)
            HP3hi = min(3 * m + d, 10 * n, 3 * L)
            if rho > 0:
                HP3hi = min(HP3hi, 10 * n - 6)
            if HP3lo > HP3hi:
                continue
            if HP3lo + 6 * (m - kh) - 3 * (m + k - a) - e > 3 * m + d:
                continue
            if kh == m and not HP3lo <= 3 * m + d <= HP3hi:
                continue
            out.append((kh, L, u, do, q))
    return out


def main():
    src = {a["m"]: a for a in json.loads(KUBIK.read_text())}
    arch = json.loads(ARCH.read_text())
    print("== A. Profile chain, length 5m - 1 ==")
    for m in (13, 14, 15):
        st = stages(m)
        print(f"m={m}: " + " -> ".join(f"{n}:{len(r)}" for n, r in st))
        assert len(st[0][1]) == src[m]["dim"]
        assert sorted(tuple(z["profil"]) for z in src[m]["zeilen"]) == st[2][1]
    m = 15
    ids = {tuple(z["profil"]): z["id"] for z in src[m]["zeilen"]}
    st = dict(stages(m))
    print("\n-- m = 15: rows after Kubik and 3n <= m, first failing filter --")
    for p in st["d=0 => 3n<=m"]:
        fail = next((nm for nm, f in FILTERS[2:] if not f(m, p)), "-")
        print(f"  {ids[p]:6s} {p}  fails: {fail}")
    final = rest(m)
    print("  rest:", [ids[p] for p in final])
    # comparison with the architecture's k-form
    arows = {r["id"]: r for r in arch["15"]}
    for p in final:
        v, g, d, e, h, n, s = p
        kform = [1, g, d, e, h, n]
        a = arows[ids[p]]
        assert a["profile"] == kform and a["SK"], ids[p]
    assert sorted(r["id"] for r in arch["15"] if r["SK"]) == sorted(ids[p] for p in final)
    print("  equal to the architecture's list after SK (k-form (1,g,d,e,h*,n)).")

    print("\n== B. Frame numbers and Satz-I classes at m = 15 ==")
    r = 74
    for p in final:
        v, g, d, e, h, n, s = p
        dimV = r - 3 * m
        dimS = dimV - g
        rhoJ = 3 * m - dimS
        lo = n + 3 if n >= 2 else n
        hi = min(m, 3 * n)
        print(f"  {ids[p]:6s} {p}: dimV={dimV} dimS={dimS} rho_J={rhoJ}"
              f" dimC={3*m+g+d} class(v,g,h*,n,s,d+e)={(v,g,h,n,s,d+e)}"
              f" k_H in {lo}..{hi}; (G3) k_H >= 3n-1 = {3*n-1}")
    print("  d=0 representative of class (5,0,1,5,0,2) is (5,0,0,2,1,5,0):"
          f" 6n = 30 > 2m-1-g = 29 (Q0)")
    print("  d=0 representative of class (4,0,4,4,0,1) is 15.2 = (4,0,0,1,4,4,0)")

    print("\n== C. Local tuples (k_H, L, u, d_Omega, q), l0 = d_Omega + q - u ==")
    sat_killed = {}
    for p in final:
        if p[2] == 0:
            continue
        name = ids[p]
        loc = local_tuples(m, p)
        a = arows[name]
        assert sorted(map(tuple, a["local"])) == sorted(
            (kh, L, u, do, q, do + q - u) for kh, L, u, do, q in loc), name
        print(f"  {name}: {len(loc)} tuples (= architecture)")
        n = p[5]
        for t in loc:
            kh, L, u, do, q = t
            rho = 3 * n - kh
            l0 = do + q - u
            sat = (rho > 0 and rho <= 2 and u == rho and l0 == 0)
            tag = "  falls (saturation, Ziel-B section 1.3)" if sat else ""
            if sat:
                sat_killed.setdefault(name, []).append(t)
            print(f"     k_H={kh} L={L} u={u} dO={do} q={q} rho_H={rho} l0={l0}{tag}")
    print("  remaining after the saturation lemma:",
          {nm: len(local_tuples(m, p)) - len(sat_killed.get(nm, []))
           for nm, p in ((ids[p], p) for p in final if p[2] > 0)})

    print("\n== D. Lemma S at m = 15, r = 74: f_j <= 74 - 3j - R(15 - j) ==")
    R = {1: 6, 2: 11}
    for j in range(1, 15):
        k = 15 - j
        exact = R.get(k, 5 * k)
        weak = 5 * k - 1 if k >= 11 else exact
        print(f"  j={j:2d} k={k:2d}: with R={exact}: f_j <= {74-3*j-exact}"
              f" (2j-1 = {2*j-1}); with B-040 R>={weak}: f_j <= {74-3*j-weak}")

    print("\n== E. Quotient lists for Satz P (j=1) and Satz P' (j=2) ==")
    for k in (13, 14):
        st_k = rest(k)
        idk = {tuple(z["profil"]): z["id"] for z in src[k]["zeilen"]}
        byn = {}
        for p in st_k:
            byn.setdefault(p[5], []).append(idk[p])
        print(f"  length {5*k-1} at m'={k}: n' -> {dict(sorted(byn.items()))}")
    print("  j=1 (f_1 = 2, quotient a 69er with n' = n, k_H' = k_H <= 14):")
    print("     n=3 (15.1): straight quotient -> 14.1 (falls);"
          " n=4 (15.3): 14.2 or 14.3; n=5 (15.9, 15.10): 14.7 or 14.8,"
          " and only if k_H = 14 (k_H = 15 > 14 = m').")
    print("  j=2 (f_2 = 4, quotient a 64er with n' in {n-1, n}):")
    print("     n=4: 13.1, 13.2, 13.3; n=5: 13.2, 13.3.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
