"""Sample rank-one perturbations preserving upper bounds on all star ranks."""
import sys
import numpy as np
from analyze import read, terms, SO, build, nullspace
from seqgen import intersect


def test(path):
    rng = np.random.default_rng(42)
    _, best, lines, caps, weights = list(read(path))[-1]
    w = np.array(weights)
    n, e = w.shape
    p = 10007
    spaces, constraints = [], []
    for c in range(12):
        ids = [t for t, l in enumerate(lines) if c in SO[l]]
        spaces.append(w[ids])
        ns = nullspace(w[ids].T, len(ids), p)
        block = np.zeros((len(ns), n), int)
        block[:, ids] = ns
        constraints.append(block)
    tried = 0
    for mask in range(1, 4095):
        inside = [i for i in range(12) if mask >> i & 1]
        outside = [i for i in range(12) if i not in inside]
        if len(inside) < 3 or any(caps[i] == e for i in outside):
            continue
        # Inside the mask, v is already in the star space. Elsewhere
        # the perturbing column must preserve all old dependencies.
        V = intersect([spaces[i] for i in inside], e, p)
        if not len(V):
            continue
        B = nullspace(np.vstack([constraints[i] for i in outside]), n, p)
        if len(B) <= e:
            continue
        for _ in range(2):
            b = rng.integers(p, size=len(B)) @ B % p
            v = rng.integers(p, size=len(V)) @ V % p
            new = (w + np.outer(b, v)) % p
            K = build(terms(lines, new), e, p)
            tried += 1
            if 3*K['m'] == 2*n-e and K['D'] == sum(caps) and K['z'] < best:
                best = K['z']
                print(path, mask, best, new.tolist())
    print(path, 'samples', tried, 'best including start', best, flush=True)


for path in sys.argv[1:]:
    test(path)
