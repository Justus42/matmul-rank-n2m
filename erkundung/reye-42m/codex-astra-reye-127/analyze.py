"""Recompute modular statistics and local obstructions for the search log."""
from collections import Counter
import sys
import numpy as np
from kp import build, rank, nullspace
from exactseq import FL, SO


def read(path):
    ell = int(path.split('.')[0])
    e = 4 if ell == 20 else (ell-3)//5
    for row in open(path):
        it, z, *raw = map(int, row.split())
        lines = raw[12:12+ell]
        weights = np.array(raw[12+ell:]).reshape(ell, e).tolist()
        yield it, z, lines, raw[:12], weights


def terms(lines, weights):
    return [dict(g=FL[l][0], h=FL[l][1], w=w) for l, w in zip(lines, weights)]


def analyze(row):
    it, z, lines, caps, weights = row
    e = len(weights[0])
    p = 10007
    K = build(terms(lines, weights), e, p)
    assert K['z'] == z and K['D'] == sum(caps) and 3*K['m'] == 2*len(lines)-e
    local = []
    for c, cap in enumerate(caps):
        ids = [t for t, l in enumerate(lines) if c in SO[l]]
        assert rank([weights[t] for t in ids], p) == cap
        rows = [np.kron(weights[t], normal) for t in ids
                for normal in nullspace(FL[lines[t]], 4, p)]
        local.append(3*cap-rank(rows, p))
    print(it, 'm', K['m'], 'z', z, 'D', K['D'], 'P', K['dimP'],
          'span', K['rall'], 'local', local)
    print('multiplicities', [Counter(lines)[l] for l in range(16)])


def support(row):
    it, z, lines, caps, weights = row
    e = len(weights[0])
    p = 10007
    psi = []
    for l, w in zip(lines, weights):
        for v in nullspace(FL[l], 4, p):
            for c in SO[l][:2]:
                d = np.zeros(12, int)
                d[c], d[SO[l][2]] = 1, -1
                psi.append(np.kron(d, np.kron(w, v)))
    N = nullspace(np.array(psi).T, 4*len(lines), p)
    print('Psi nullity', len(N), 'support',
          Counter(l for i, l in enumerate(lines) if N[:, 4*i:4*i+4].any()))
    active = {l for i, l in enumerate(lines) if N[:, 4*i:4*i+4].any()}
    if len(active) == 3:
        from seqgen import intersect
        spaces = [np.array([w for i, w in zip(lines, weights) if i == l])
                  for l in sorted(active)]
        print('common weight basis', intersect(spaces, e, p).tolist())


if __name__ == '__main__':
    for path in sys.argv[1:]:
        print(path)
        row = list(read(path))[-1]
        analyze(row)
        support(row)
