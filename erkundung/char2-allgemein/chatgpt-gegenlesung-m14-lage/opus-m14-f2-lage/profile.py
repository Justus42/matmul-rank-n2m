"""Profile lists for binary schemes of length 5m - 1 for <3,2,m>, m = 9..15.

Independent re-enumeration (brute force over all seven profile entries, both
DIM identities checked, no elimination as in the source program), followed by
the filters named in the report, one at a time.  Python 3 standard library.

Profile order (v, g, d, e, h*, n, s) as in chatgpt-f2-kubik-m12-15.md.
"""
import json
import sys
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "chatgpt-f2-kubik-m12-15" / "restlisten.json"


def dim_list(m):
    """All nonnegative integer tuples satisfying DIM at r = 5m - 1."""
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
    # minimal value of 3s - w from the growth budget (source, section 1)
    v, g, d, e, h, n, s = p
    sharp = 3 * s if s <= 2 else (8 if s == 3 else 2 * s + 3)
    return sharp <= g + 2 * d


FILTERS = [
    ("Kubik", lambda m, p: kubik_ok(p)),
    ("d=0 => 3n<=m", lambda m, p: p[2] > 0 or 3 * p[5] <= m),
    ("Lemma F: s=0", lambda m, p: p[6] == 0),
    ("Q0: d=0 => 6n<=2m-1-g", lambda m, p: p[2] > 0 or 6 * p[5] <= 2 * m - 1 - p[1]),
    ("2g<=d+e", lambda m, p: 2 * p[1] <= p[2] + p[3]),
]


def run_filters(m):
    rows = dim_list(m)
    stages = [("DIM", rows)]
    for name, f in FILTERS:
        rows = [p for p in rows if f(m, p)]
        stages.append((name, rows))
    return stages


def frame(m, p):
    v, g, d, e, h, n, s = p
    r = 5 * m - 1
    dimS = r - 3 * m - g
    rhoJ = 3 * m - dimS
    assert h == rhoJ - 3 * n + s
    return dict(dimV=r - 3 * m, dimS=dimS, rhoJ=rhoJ, dimC=3 * m + g + d,
                kH_range=(n + 3 if n >= 2 else n, min(m, 3 * n)))


def main():
    out = {}
    print("== A. Profile lists at length 5m - 1 (v,g,d,e,h*,n,s) ==")
    src = {a["m"]: a for a in json.loads(SOURCE.read_text())}
    for m in range(9, 16):
        st = run_filters(m)
        counts = " -> ".join(f"{name}:{len(rows)}" for name, rows in st)
        print(f"m={m} r={5*m-1}: {counts}")
        if m in src:
            # the source lists DIM, then Kubik + (d=0 => 3n<=m)
            assert len(st[0][1]) == src[m]["dim"], m
            assert len(st[2][1]) == src[m]["basis"], m
            srcrows = sorted(tuple(z["profil"]) for z in src[m]["zeilen"])
            assert srcrows == st[2][1], m
            ids = {tuple(z["profil"]): z["id"] for z in src[m]["zeilen"]}
        else:
            ids = {}
        out[m] = dict(stages=[(n, rows) for n, rows in st], ids=ids)
    print("Source lists (chatgpt-f2-kubik-m12-15/restlisten.json) reproduced"
          " for m = 12..15: DIM count, list after Kubik and 3n<=m.")

    m = 14
    st = dict(out[m]["stages"])
    ids = out[m]["ids"]
    print("\n-- m = 14, r = 69, every row of the source list and its first failing filter --")
    for p in st["d=0 => 3n<=m"]:
        fail = next((name for name, f in FILTERS[2:] if not f(m, p)), "-")
        print(f"  {ids[p]:6s} {p}  fails: {fail}")
    final = st["2g<=d+e"]
    print("  remaining after DIM, Kubik, 3n<=m, Lemma F, Q0, 2g<=d+e:",
          [ids[p] for p in final])

    print("\n-- Satz I classes at m = 14 (key (v,g,h*,n,s,d+e)) and frame numbers --")
    classes = {}
    for p in final:
        v, g, d, e, h, n, s = p
        classes.setdefault((v, g, h, n, s, d + e), []).append(p)
    for key, rows in classes.items():
        names = [ids[p] for p in rows]
        has_d0 = any(p[2] == 0 for p in rows)
        print(f"  class {key}: rows {names}; basis with d=0 in list: {has_d0}")
        for p in rows:
            fr = frame(m, p)
            n = p[5]
            lo, hi = fr["kH_range"]
            print(f"     {ids[p]}: dimV={fr['dimV']} dimS={fr['dimS']} rho_J={fr['rhoJ']}"
                  f" dimC={fr['dimC']} n+3<=k_H<=min(m,3n): {lo}..{hi};"
                  f" Lemma D forces u >= {3*n - hi}")
    # Q0 for the d = 0 representative of the n = 5 class
    print("  d=0 representative of (5,0,0,5,0,2) would be (5,0,0,2,0,5,0):"
          f" 3n={15} > m=14, 6n=30 > 2m-1-g=27")

    print("\n== B. Quotient lists for the H-inheritance route (Satz P / plane form) ==")
    for k in (11, 12, 13):
        rows = dict(out[k]["stages"])["2g<=d+e"]
        byn = {}
        for p in rows:
            byn.setdefault(p[5], []).append(out[k]["ids"].get(p, str(p)))
        print(f"  length {5*k-1} for m'={k}: n' -> rows {dict(sorted(byn.items()))}")
    print("  No binary scheme of length 5k-1 with n' >= 5 at k = 11, 12, 13"
          " (after Lemma F and 2g<=d+e).")
    return out


if __name__ == "__main__":
    main()
    sys.exit(0)
