"""Print the ids of the generated rows of one defect tuple and label type.

Usage: select.py u theta d0 d1 d2   (delta sorted ascending, e.g. 2 2 0 2 2)
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen

u, theta = int(sys.argv[1]), int(sys.argv[2])
want = tuple(sorted(int(x) for x in sys.argv[3:6]))
for i, r in enumerate(gen.rows()):
    ds = tuple(sorted(2 - gen.dim(frozenset(k)) for k in r[4]))
    if r[0] == u and r[1] == theta and ds == want:
        print(i)
