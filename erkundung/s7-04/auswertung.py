#!/usr/bin/env python3
"""S7-04: summary of ergebnis.tsv (output of gegenprobe.py).

Usage: python3 -I auswertung.py ergebnis.tsv
Groups the accepted schemes by (m, length) and lists the alpha/beta rank
profiles. Also prints, for every accepted scheme, the sums
sum_t rank(alpha_t) and sum_t rank(beta_t) compared with 6m (observation only).
For schemes with ring GF(2) the ranks over F2 are used.
"""
import collections
import csv
import sys


def parse(h):
    out = {}
    for part in h.split("/"):
        k, v = part.split(":")
        out[k] = int(v)
    return out


rows = list(csv.reader(open(sys.argv[1]), delimiter="\t"))
head, rows = rows[0], rows[1:]
acc = [r for r in rows if r[7].startswith("ANGENOMMEN")]
print("Zeilen:", len(rows), "angenommen:", len(acc))
print("nicht geprueft:", collections.Counter(r[7] for r in rows if not r[7].startswith("ANGENOMMEN")))
groups = collections.defaultdict(list)
minsum = {}
for r in acc:
    m, L, ring = int(r[3]), int(r[4]), r[6]
    a = r[11] if ring == "GF(2)" else r[8]
    b = r[13] if ring == "GF(2)" else r[9]
    groups[(m, L)].append((a, b, r[0].split()[0]))
    pa, pb = parse(a), parse(b)
    sa = sum(int(k) * v for k, v in pa.items())
    sb = sum(int(k) * v for k, v in pb.items())
    key = (m, L)
    minsum[key] = (min(minsum.get(key, (10**9, 10**9))[0], sa - 6 * m),
                   min(minsum.get(key, (10**9, 10**9))[1], sb - 6 * m))
print()
print("m | Laenge | 5m? | (alpha, beta) -> Anzahl | Quellen | min(sum rank alpha - 6m) | min(sum rank beta - 6m)")
for (m, L) in sorted(groups):
    c = collections.Counter((a, b) for a, b, _ in groups[(m, L)])
    s = collections.Counter(src for _, _, src in groups[(m, L)])
    print(m, "|", L, "|", "ja" if L == 5 * m else "nein", "|",
          "; ".join(f"({a}, {b}) x{n}" for (a, b), n in sorted(c.items())), "|",
          ", ".join(f"{k} {v}" for k, v in sorted(s.items())), "|", minsum[(m, L)][0], "|", minsum[(m, L)][1])
