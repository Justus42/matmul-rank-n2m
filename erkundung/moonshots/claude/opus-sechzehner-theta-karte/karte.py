"""Part A of the report: which profiles carry the class theta >= 1 for k = 1, m = 13, 14, 15.

Rank-free arithmetic only.  Steps:
 1. DIM rows at r = 5m - 1 after Lemma F (s = 0, v = n):
      h* = m - 8 - 2g - 3(d + e) >= 0,  n = 3 + g + d + e,  2n <= m,
    then the filters quoted from chatgpt-f2-architektur.md section 1.1 (K, Q0, d = 0 => 3n <= m)
    and 2g <= d + e (SK).  The result is compared with architecture.json (same repository).
 2. Satz I classes: rows with equal (g, h*, n, d + e) are one class of product spans.
    A class contains a span with theta = 0 only if it contains an admissible row with d = 0
    (Fable (H4): theta = 0 and g = 0 give a basis with d = 0).  Classes without such a row
    lie wholly in theta >= 1.
 3. Local tuples (k_H, L, u, d_Omega, q) of architecture.json: in theta >= 1 the identity
    theta + sigma_3 = g + u + d_Omega + q (report, section 2) removes the tuples with
    u = d_Omega = q = 0 and bounds theta by u + d_Omega + q in every other tuple.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
ARCH = os.path.join(ROOT, "erkundung", "char2-allgemein", "chatgpt-f2-architektur", "architecture.json")

NAMES = {  # IDs of chatgpt-f2-kubik-m12-15.md section 2, keyed by (m, g, d, e)
    (13, 0, 0, 0): "13.1", (13, 0, 0, 1): "13.2", (13, 0, 1, 0): "13.3",
    (14, 0, 0, 0): "14.1", (14, 0, 0, 1): "14.2", (14, 0, 1, 0): "14.3", (14, 0, 1, 1): "14.7",
    (14, 0, 2, 0): "14.8",
    (15, 0, 0, 0): "15.1", (15, 0, 0, 1): "15.2", (15, 0, 1, 0): "15.3", (15, 0, 1, 1): "15.9",
    (15, 0, 2, 0): "15.10",
}


def rows(m, k=1):
    """Rows (g, d, e, h*, n) after Lemma F, K, Q0, d = 0 => 3n <= m and SK."""
    out = []
    for g in range(0, m):
        for d in range(0, m):
            for e in range(0, m):
                hs = m - 8 * k - 2 * g - 3 * (d + e)
                if hs < 0:
                    continue
                n = 3 * k + g + d + e
                if 2 * n > m:                                   # Lemma F
                    continue
                if m < 9 * k + 2 * g + d + 3 * e:               # K (coupling price)
                    continue
                if d == 0 and 6 * n > 2 * m - k - g:            # Q0: 6n <= dim S
                    continue
                if d == 0 and 3 * n > m:                        # d = 0 => 3n <= m
                    continue
                if 2 * g > d + e:                               # SK
                    continue
                out.append((g, d, e, hs, n))
    return out


def main():
    with open(ARCH) as fh:
        arch = json.load(fh)
    good = True
    for m in (13, 14, 15):
        rs = rows(m)
        ref = sorted(tuple(x["profile"][1:]) for x in arch[str(m)] if x["SK"])
        mine = sorted(rs)
        same = ref == mine
        good &= same
        print("m = %d: %d rows after the filters, equal to architecture.json: %s" % (m, len(rs), same))
        classes = {}
        for (g, d, e, hs, n) in rs:
            classes.setdefault((g, hs, n, d + e), []).append((g, d, e, hs, n))
        for key in sorted(classes, key=lambda t: (t[2], t[3])):
            g, hs, n, de = key
            members = classes[key]
            names = [NAMES.get((m, x[0], x[1], x[2]), "?") for x in members]
            has_d0 = any(x[1] == 0 for x in members)
            if de == 0:
                verdict = "theta = 0 only"
            elif has_d0:
                verdict = "theta = 0 (tight basis, d = 0) or theta >= 1 (then every basis has d >= 1: %s)" % (
                    ", ".join(nm for nm, x in zip(names, members) if x[1] >= 1))
            else:
                verdict = "theta >= 1 only (no admissible d = 0 row)"
            print("   class (g, h*, n, d+e) = %s: rows %s -> %s" % (key, ", ".join(names), verdict))
        # local tuples
        for x in arch[str(m)]:
            if "local" not in x:
                continue
            loc = x["local"]
            zero = [t for t in loc if t[2] + t[3] + t[4] == 0]
            hist = {}
            for t in loc:
                if t[2] + t[3] + t[4]:
                    s = t[2] + t[3] + t[4]
                    hist[s] = hist.get(s, 0) + 1
            print("   %-5s %2d local tuples (k_H, L, u, d_Omega, q); u = d_Omega = q = 0: %d (removed in theta >= 1);"
                  " remaining %2d, by bound theta + sigma_3 = u + d_Omega + q: %s"
                  % (x["id"], len(loc), len(zero), len(loc) - len(zero), dict(sorted(hist.items()))))
    print("all checks passed" if good else "CHECK FAILED")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
