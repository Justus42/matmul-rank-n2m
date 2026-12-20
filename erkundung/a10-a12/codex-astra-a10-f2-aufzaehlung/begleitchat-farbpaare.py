# Begleitchat: unabhängige Nachzählung des letzten Schritts aus codex-astra-a10-f2-aufzaehlung.md §6
# (einfache Geraden mit Normalen 1,2,4; doppelte 3,5,6,7; je Punkt ein ungeordnetes Farbpaar).
from itertools import product, combinations_with_replacement
P = range(1, 8)
line = lambda n: [p for p in P if bin(n & p).count('1') % 2 == 0]
pairs = list(combinations_with_replacement(range(3), 2))
singles, doubles = [1, 2, 4], [3, 5, 6, 7]
ok = ok_d = 0
for a in product(pairs, repeat=7):
    A = dict(zip(P, a))
    if any(sorted(c for p in line(n) for c in A[p]) != [0, 0, 1, 1, 2, 2] for n in doubles):
        continue
    ok_d += 1
    if all(any(set(s) == {0, 1, 2} for s in product(*[A[p] for p in line(n)])) for n in singles):
        ok += 1
print("total", 6**7, "after doubles", ok_d, "after singles", ok)
