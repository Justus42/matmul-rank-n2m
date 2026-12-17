# Rebuild an algorithm from the kernel stored in the meta block of a JSON file (Reye line numbers + integer weights),
# via Satz A (exact.py), and check all Brent equations exactly.  Usage: python3 rebuild.py reye_4x2x14_r89_q.json
import json, sys
from exact import kernel_to_algorithm, brent_check
from reye import reye, framed
pts, col, lines16 = reye()
FL = [tuple(tuple(int(x) for x in v) for v in framed(l)) for l in lines16]
d = json.load(open(sys.argv[1]))
lines, weights = d['meta']['lines'], d['meta']['weights']
e = len(weights[0])
m, alg = kernel_to_algorithm([dict(g=FL[L][0], h=FL[L][1], w=w) for L, w in zip(lines, weights)], e)
print('terms in kernel', len(lines), 'e', e, 'm', m, 'products', len(alg), 'Brent violations', brent_check(alg, 4, m))
