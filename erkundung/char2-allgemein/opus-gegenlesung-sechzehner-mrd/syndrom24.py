"""Rebuild of the 24 x 33 K4 syndrome (report normalsyndrom, section 3.1)."""
import gf2
from fano import line, pdot

N0 = 4
CENTRAL = line(N0)                     # points on the omitted normal's line
OUTER = [P for P in range(1, 8) if P not in CENTRAL]
frames = []
for n in range(1, 8):
    if n == N0:
        continue
    pts = line(n)
    cen = [P for P in pts if P in CENTRAL][0]
    out = [P for P in pts if P != cen]
    for P1 in out:
        P2 = cen ^ P1
        frames.append((n, cen, P1, P2))
frames.sort()
boxes = sorted([(P, 0) for P in CENTRAL] + [(Q, c) for Q in OUTER for c in (1, 2)])
bidx = {b: i for i, b in enumerate(boxes)}
cols = [0] * 33
for fi, (n, P0, P1, P2) in enumerate(frames):
    Ps = (P0, P1, P2)
    for c in (1, 2):
        row = 2 * fi + (c - 1)
        for b in ((P0, 0), (Ps[c], c)):
            for j in range(3):
                if (n >> j) & 1:
                    cols[3 * bidx[b] + j] ^= 1 << row
print("L (24 x 33): rank", gf2.rank(cols))
Q = gf2.nullspace(cols, 24)
print("cokernel dim", len(Q))
table = {(4, 1): 0x223, (4, 2): 0x44c, (5, 1): 0x2020c0, (5, 2): 0x404030,
         (6, 1): 0x82000c, (6, 2): 0x140003, (7, 1): 0x88c00, (7, 2): 0x11300}
mine = {}
for (Pq, c) in table:
    fr = [fi for fi, f in enumerate(frames) if f[1 + c] == Pq]
    r = 0
    for fi in fr:
        r |= 1 << (2 * fi + (2 - c))      # row of the other outer colour
    r |= 1 << (2 * fr[0] + (c - 1))       # first own row
    mine[(Pq, c)] = r
print("own r_e equal to the report's hex table:", mine == table)
synd = {e: tuple(gf2.dot(q, mine[e]) for q in Q) for e in mine}
vals = set(synd.values())
print("eight syndromes identical:", len(vals) == 1, "; nonzero:", any(next(iter(vals))))
colpiv = gf2.reduce_basis(cols)
print("r_e + r_e' in image of L for all pairs:",
      all(gf2.in_span(colpiv, mine[a] ^ mine[b]) for a in mine for b in mine))
print("no single r_e in image of L:", not any(gf2.in_span(colpiv, v) for v in mine.values()))
kerL = gf2.nullspace(gf2.transpose(cols, 24), 33)
triv = [sum(1 << (3 * i + j) for i in range(11)) for j in range(3)] + [boxes[i][0] << (3 * i) for i in range(11)]
print("ker L (dim %d) = 3 global + 11 point-parallel:" % len(kerL),
      gf2.rank(kerL) == gf2.rank(triv) == gf2.rank(kerL + triv) == 14)
