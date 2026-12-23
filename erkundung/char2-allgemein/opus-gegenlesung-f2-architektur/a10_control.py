# Positive control for the colour test: over all 11-subsets of the Omega types of
# the first surviving image (not only the full-rank ones), and over smaller
# subsets, count how many admit a direct colouring. A test that never succeeds
# would be worthless as evidence.
import sys
from itertools import combinations
sys.argv = [sys.argv[0], sys.argv[1]]
src = open('a10_color.py').read().split('images = []')[0]
exec(src)
images = [[int(x) for x in l.split('basis')[1].split()] for l in open(sys.argv[1]) if l.startswith('n=3 dim=3 pointcond=1 mixed=1')]
T = omega_types(images[0])
for size in (5, 7, 9, 11):
    tot = ok = okfull = full = 0
    for I in combinations(T, size):
        tot += 1
        fr = rank([t['row'] for t in I]) == size
        c, _ = colour_backtrack(I)
        ok += c; full += fr; okfull += (c and fr)
    print(f"size {size}: subsets {tot}, colourable {ok}, with independent augmented rows {full}, both {okfull}")
