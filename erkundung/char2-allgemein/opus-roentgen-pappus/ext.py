"""Embed a scheme over GF(2), GF(3) or GF(4) into an extension field, to
evaluate frame quantities at a generic (random) frame parameter s."""
import numpy as np
from ff import Field
from scheme import load

def load_ext(path):
    S = load(path)
    F0 = S['F']
    if F0.p == 3:
        E = Field(3, 6); emb = np.array([0, 1, 2], dtype=np.int32)
    else:
        E = Field(2, 8)
        if F0.k == 1:
            emb = np.array([0, 1], dtype=np.int32)
        else:
            om = next(x for x in range(2, 256) if E.ADD[E.MUL[x, x], E.ADD[x, 1]] == 0)
            emb = np.array([0, 1, om, E.ADD[om, 1]], dtype=np.int32)
            assert E.MUL[om, om] == E.ADD[om, 1]
    for key in ('U', 'V', 'W'):
        S[key] = emb[S[key]]
    S['F'] = E; S['F0'] = F0
    return S
