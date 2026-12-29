#!/usr/bin/env python3
"""Pilot 1 of opus-werkzeug-transfer: integer profile arithmetic over F_2.

Necessary integer conditions only, no algorithms are searched.
For r = 5m - k (k = saving) the profile is (g, d, e, h*, n) with
  m - 8k = 2g + 3d + 3e + h*,  n = 3k + g + d + e,  dim S = 2m - k - g.
Rows (all taken over from reviewed reports, see the report):
  R1  2g <= d + e                                   (2g <= d+e over F_2)
  R2  2n <= m                                       (Dot's checker)
  R3  d = 0  =>  6n <= dim S                        (null-defect theorem)
  R4  max(0, 3n - m) <= g + 2d - [g = 0 and d > 0]  (coupling price (K),(K+))
  R5  6n - dim S <= beta*(g + d)                    (Fable, Satz 1, beta = 24)
New filter (marks only, never excludes):
  H5  g = 0, d > 0 and the d = 0 variant (0, 0, d+e) fails R3
      => theta >= 1 in every basis.
Exact integer and Fraction arithmetic only.
"""
import sys
from fractions import Fraction

INF = None  # beta = INF means: row R5 switched off


def profiles(m, k, beta=24, use_r5=True, first=False):
    out = []
    rest = m - 8 * k
    if rest < 0:
        return out
    for g in range(rest // 2 + 1):
        for d in range((rest - 2 * g) // 3 + 1):
            for e in range((rest - 2 * g - 3 * d) // 3 + 1):
                h = rest - 2 * g - 3 * d - 3 * e
                n = 3 * k + g + d + e
                dimS = 2 * m - k - g
                if 2 * g > d + e:
                    continue
                if 2 * n > m:
                    continue
                if d == 0 and 6 * n > dimS:
                    continue
                alo = max(0, 3 * n - m)
                ahi = g + 2 * d - (1 if (g == 0 and d > 0) else 0)
                if alo > ahi:
                    continue
                if use_r5 and beta is not None and 6 * n - dimS > beta * (g + d):
                    continue
                out.append((g, d, e, h, n))
                if first:
                    return out
    return out


def theta_forced(m, k, prof):
    """H5 filter: True if theta >= 1 is forced (g = 0, d > 0, d=0 variant dies)."""
    g, d, e, h, n = prof
    if g != 0 or d == 0:
        return False
    # d=0 basis has the same n, h*, g and d+e (Satz I); e' = d + e
    dimS = 2 * m - k - g
    return 6 * n > dimS  # R3 fails for the d = 0 variant


def exists(m, k, beta=24, use_r5=True):
    return bool(profiles(m, k, beta, use_r5, first=True))


_cache = {}


def kmax(m, beta=24, use_r5=True):
    key = (m, beta, use_r5)
    if key not in _cache:
        best = 0
        for k in range(m // 8, 0, -1):
            if exists(m, k, beta, use_r5):
                best = k
                break
        _cache[key] = best
    return _cache[key]


def dot_B(m):
    """Dot's closed bound (B): R >= 5m - max(floor(2m/19), floor((m-2)/9))."""
    return 5 * m - max((2 * m) // 19, (m - 2) // 9)


def upper(m):
    """B-043: R <= 5m - floor(m/16) (any field, binary coefficients)."""
    return 5 * m - m // 16


def main():
    ok = True
    print("== Teil A: Gegenprobe gegen Dots (B) ohne Zeile R5, m = 1..700 ==")
    bad = [m for m in range(1, 701) if 5 * m - kmax(m, use_r5=False) != max(dot_B(m), 0)]
    print("Abweichungen:", bad[:10], "Anzahl", len(bad))
    ok &= not bad

    print("== Teil B: Gegenprobe gegen Fables Tafel (beta = 24) ==")
    fable = {209: 1023, 218: 1067, 227: 1111, 371: 1815, 380: 1859}
    for m, want in fable.items():
        got = 5 * m - kmax(m, 24)
        print(f"m={m}: R >= {got} (Fable: {want})", "ok" if got == want else "ABWEICHUNG")
        ok &= got == want
    first = min(m for m in range(1, 701) if kmax(m, 24) < kmax(m, use_r5=False))
    print("erste Breite mit Verbesserung durch R5:", first)
    ok &= first == 209
    nimp = sum(1 for m in range(1, 701) if kmax(m, 24) < kmax(m, use_r5=False))
    print("Breiten bis 700 mit Verbesserung:", nimp, "(Fable: 105)")
    ok &= nimp == 105

    print("== Teil C: Positivtest, bekannte binaere Bloecke muessen ueberleben ==")
    # (name, m, k, g, n, h*) from opus-vh-ersparnis-eins/referenz.txt and
    # fable-sechzehner-eins/referenz.txt; d + e = n - 3k - g, theta = 0.
    blocks = [("79er", 16, 1, 0, 5, 2), ("84er", 17, 1, 0, 5, 3),
              ("89er", 18, 1, 0, 5, 4), ("79er+79er", 32, 2, 0, 10, 4),
              ("79er+84er", 33, 2, 0, 10, 5), ("79er x3", 48, 3, 0, 15, 6)]
    for name, m, k, g, n, h in blocks:
        de = n - 3 * k - g
        prof0 = (g, 0, de, h, n)  # theta = 0 => a basis with d = 0 (H5)
        alive = prof0 in profiles(m, k)
        print(f"{name}: m={m} k={k} (g,d,e,h*,n)={prof0} ueberlebt: {alive}")
        ok &= alive

    print("== Teil D: Profile mit k >= 2 fuer 16 <= m <= 40 (beta = 24) ==")
    for m in range(16, 41):
        for k in range(2, m // 8 + 1):
            ps = profiles(m, k)
            if ps:
                marks = ["theta>=1" if theta_forced(m, k, p) else
                         ("straff" if p[1] == 0 and p[2] == 0 and p[0] == 0 else "-")
                         for p in ps]
                print(f"m={m} r={5*m-k} k={k}: " +
                      "; ".join(f"{p}:{mk}" for p, mk in zip(ps, marks)))
    print("== Teil E: m = 20 im Einzelnen ==")
    ps20 = profiles(20, 2)
    print("untere Schranke:", 5 * 20 - kmax(20), " obere (B-043):", upper(20))
    for p in ps20:
        g, d, e, h, n = p
        dimS = 2 * 20 - 2 - g
        print(f"  {p}: dim S={dimS}, 6n-dimS={6*n-dimS}, theta>=1 erzwungen: {theta_forced(20, 2, p)}")
    ok &= sorted(ps20) == [(0, 0, 0, 4, 6), (0, 1, 0, 1, 7)]
    ok &= kmax(20) == 2 and upper(20) == 99

    print("== Teil F: Randfamilie g=e=0, d=1 bei m = 9k+2: H5 erzwingt theta >= 1 ==")
    fam_ok = True
    for k in range(1, 23):
        m = 9 * k + 2
        p = (0, 1, 0, k - 1, 3 * k + 1)
        if p in profiles(m, k):
            fam_ok &= theta_forced(m, k, p)
    print("alle ueberlebenden Randprofile k <= 22 mit theta >= 1:", fam_ok)
    ok &= fam_ok

    print("== Teil G: Steigung als Funktion von beta (Ecke nach Fable 8) ==")
    for beta in (24, 17, 12, 8, 6):
        mk = 9 + Fraction(1, beta - 4)
        slope = 5 - 1 / mk
        f = min((m for m in range(1, 1201) if kmax(m, beta) < kmax(m, use_r5=False)),
                default=None)
        print(f"beta={beta}: m/k >= {mk}, Steigung >= {slope} ~ {float(slope):.6f}, "
              f"erste verbesserte Breite (m <= 1200): {f}")
    print("ERGEBNIS:", "OK" if ok else "FEHLER")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
