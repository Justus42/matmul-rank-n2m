"""Exact ranks of the rational kernel recorded in the JSON metadata."""
import json
import sys
from exactseq import FL, SO
from exact import rank, nullspace


def ranks(path):
    with open(path) as stream:
        meta = json.load(stream)['meta']
    lines, w = meta['lines'], meta['weights']
    e, ell = len(w[0]), len(lines)
    rows, sizes, caps = [], [], []
    for c in range(12):
        ids = [t for t, l in enumerate(lines) if c in SO[l]]
        sizes.append(len(ids))
        caps.append(rank([w[t] for t in ids]))
        for i in range(e):
            row = [0]*(2*ell)
            for t in ids:
                a = w[t][i]
                row[2*t:2*t+2] = [(0, a), (-a, 0), (a, -a)][SO[lines[t]].index(c)]
            rows.append(row)
    phi = nullspace(rows, 2*ell)
    parts = [[], [], [], []]
    for t, l in enumerate(lines):
        g, h = FL[l]
        r, s = ([v[2*t+i] for v in phi] for i in range(2))
        gh = [x+y for x, y in zip(g, h)]
        rs = [x-y for x, y in zip(r, s)]
        for block, (a, b) in zip(parts, [(g, r), (g, s), (h, r), (gh, rs)]):
            block.append([x*y for x in a for y in b])
    dims = list(map(rank, parts))
    total = rank(sum(parts, []))
    z = ell + sum(dims[1:]) - total
    print(path, 'sizes', sizes, 'caps', caps, 'D', sum(caps), 'rank R', rank(rows))
    print('m', len(phi), 'Q and colours', dims, 'span', total, 'z', z)
    assert sum(caps)-rank(rows) == e and z == 0 and 3*len(phi) == 2*ell-e


for path in sys.argv[1:]:
    ranks(path)
