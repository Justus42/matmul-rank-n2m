# Controls for the report ../opus-14-3-h6-u-null-gesaettigt.md.
# 1. Positive control: a hand-made configuration with a point relation in colour 2
#    (seven inactive Omega, one at every colour-2 point, the three affine-plane sums of
#    their colour-2 rights put into K) must be seen by model_g.analyse as exactly one
#    point relation in colour 2 (it may fail later checks).  Falsifies the claim
#    "analyse never reports a point relation".
# 2. Column types of binary two-dimensional codes of length 14 and minimum weight 9
#    (kappa0 = 14, dim ker T = 2): (z, a, b, c) = numbers of columns of type 0, (1,0),
#    (0,1), (1,1).  Prints every type; z = 0 in all of them.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from model_g import ModelG, analyse

T = []
for p in range(1, 8):
    for (a, b) in OTYPES:
        if a ^ b == p:
            T.append((a, b, p)); break
masks = [sum(1 << (p - 1) for p in range(1, 8) if p >> j & 1) for j in range(3)]
mod = ModelG(T, [[], [], masks])
r, info = analyse(mod, 2)
rel = info['rel'] if info and 'rel' in info else None
print('control point relation: dimX %d verdict %s rel %s' % (mod.dimX, r, rel))
print('point relation detected: %s' % ('yes' if rel == [0, 0, 1] else 'no'))
types = []
for z in range(15):
    for a in range(15):
        for b in range(15):
            c = 14 - z - a - b
            if c < 0: continue
            if a + c >= 9 and b + c >= 9 and a + b >= 9:
                types.append((z, a, b, c))
print('[14,2,>=9] column types (z,a,b,c): %s' % ' '.join('(%d,%d,%d,%d)' % t for t in types))
print('zero column possible: %s' % ('yes' if any(t[0] for t in types) else 'no'))
