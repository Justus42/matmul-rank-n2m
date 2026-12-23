#!/usr/bin/env python3
"""Own re-computation (Python 3, stdlib) for the report opus-gegenlesung-m12-ohne-e11.

Part 1: profile arithmetic at m = 12, r = 59 (written from the hypotheses of
        `rest_arith` in paket-f2-rest, without its code): which (g,d,e) survive
        with and without the d = 0 bound 6n <= dim S, and which with 2g <= d+e.
Part 2: frame bridge arithmetic at m = 12 (K3 and K4 of opus-lean-rahmenbruecke.md):
        |Omega| for each surviving profile, equality in 12m <= 2r + |Omega| + |Omega'|.
Part 3: Astra's descent numbers (codex-astra-a11-a12-f2.md par. 3) for 8 <= m <= 12,
        m+1 <= k <= 13: possible colour ranks r_c and the maximal r_c - w_c.
No rank of a smaller width enters anywhere.
"""
from itertools import product


def part1(m=12, r=59):
    print(f"== Part 1: profiles at m={m}, r={r}, s=0")
    rows = []
    for rp in range(0, r + 1):  # frame length r' <= r
        x = 5 * rp - 24 * m
        kp = rp - 3 * m
        for g, d, e, h in product(range(0, 8), repeat=4):
            s = 0
            # DIM2: 5s = 3m - 8x + 10g + 15d + 15e + 5h*
            if 5 * s != 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * h:
                continue
            # DIM1: x = v + g + 2d + 2e + h*, v = n - s
            v = x - g - 2 * d - 2 * e - h
            n = v + s
            dimS = kp - g
            six = (d != 0) or (6 * n <= dimS)
            rows.append((rp, g, d, e, h, v, n, dimS, six, 2 * g <= d + e))
    for rp, g, d, e, h, v, n, dimS, six, fk in rows:
        print(f"r'={rp} (v,g,d,e,h*,n,s)=({v},{g},{d},{e},{h},{n},0) dimS={dimS} "
              f"six_n_le_S={'ok' if six else 'FAILS'} 2g<=d+e={'ok' if fk else 'FAILS'}")
    keep = [(v, g, d, e, h, n, 0) for rp, g, d, e, h, v, n, dimS, six, fk in rows if six]
    keep2 = [(v, g, d, e, h, n, 0) for rp, g, d, e, h, v, n, dimS, six, fk in rows if fk]
    print("surviving with six_n_le_S:", keep)
    print("surviving with 2g<=d+e  :", keep2)
    lean = [(3, 0, 0, 0, 4, 3, 0), (4, 0, 1, 0, 1, 4, 0)]
    print("equal to restProfiles 12 in paket-f2-rest:", sorted(keep) == sorted(lean))
    return keep


def part2(profiles, m=12, r=59):
    print(f"== Part 2: frame bridge at m={m}, r={r}")
    for (v, g, d, e, h, n, s) in profiles:
        lo = 6 * m - r                    # K4: 6m <= r + |Omega|
        hi = 6 * m + 4 * g + 4 * d - r    # K3: |Omega| + r <= 6m + 4g + 4d
        print(f"profile (v,g,d,e,h*,n,s)=({v},{g},{d},{e},{h},{n},{s}): "
              f"{lo} <= |Omega| <= {hi}")
        if g == 0 and d == 0:
            om = lo
            # count_le: 12m <= 2r + |Omega| + |Omega'|, Omega' subset Omega
            need = 12 * m - 2 * r - om
            print(f"  g=d=0: |Omega| = {om} = m+1; count_le forces |Omega'| >= {need} = |Omega|,"
                  f" so all right values on Omega are nonzero (T3)")
            print(f"  12m = {12*m}, 2r + |Omega| + |Omega'| = {2*r + om + om}: equality,"
                  f" hence (W1), (W2) for each colour, (W3) and sum dim D_c = dim V0 are equalities")
            print(f"  dim V = r - 3m = {r - 3*m} = 2m - 1 = {2*m - 1}; codim V0 = {om}")


def part3():
    print("== Part 3: Astra par. 3, colour ranks (k <= 3w_c - r_c, w_c <= r_c, "
          "r_c >= ceil(k/2), sum r_c <= 2m-1)")
    for m in range(8, 13):
        for k in range(m + 1, 14):
            lo = (k + 1) // 2
            # each r_c in [lo, 2m-1-2*lo]
            rc_vals = list(range(lo, 2 * m - 1 - 2 * lo + 1))
            triples = sorted({tuple(sorted(t)) for t in product(rc_vals, repeat=3)
                              if sum(t) <= 2 * m - 1})
            maxdef = None
            for rc in rc_vals:
                ws = [w for w in range(0, rc + 1) if k <= 3 * w - rc]
                if ws:
                    dfc = rc - min(ws)
                    maxdef = dfc if maxdef is None else max(maxdef, dfc)
            print(f"m={m} k={k} r_c in {rc_vals} triples={len(triples)} max(r_c-w_c)={maxdef}")


if __name__ == "__main__":
    prof = part1()
    part2(prof)
    part3()
