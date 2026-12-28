# Positive control for the relation test of ralpha.py (the same example as the positive control
# of ../../opus-14-3-h6-punktrelation/src/lemma_check.py): seven inactives, one at every
# colour-0 point P, no local relation, and K spanned by the three r_alpha with S_P = {the member
# of (0, P)}.  Then sum_P P (x) a_P = 0 is a point relation in colour 0 by construction, and
# evaluate() must see exactly one point relation, in colour 0.
# A second case drops the r_alpha from K (K = K_loc = 0): then there is no relation.
# usage: control.py   (sets NIN=7 before importing ralpha)
import os, sys
os.environ['NIN'] = '7'
os.environ['TOT'] = '0'
os.environ['R'] = '3'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ralpha
Tp = [(p, 1 if p != 1 else 2, p ^ (1 if p != 1 else 2)) for p in range(1, 8)]
def run(with_ralpha):
    K = ralpha.Basis()
    if with_ralpha:
        for t in range(3):
            K.add(sum(ralpha.cval(i, 0) for i in range(7) if Tp[i][0] >> t & 1))
    res = ralpha.evaluate(Tp, K, [0])
    return K.r, res + '  point relations per colour ' + str(ralpha.LAST.get('per'))
for flag in (True, False):
    r, res = run(flag)
    print('r_alpha in K: %s  dim K = %d  result: %s' % ('yes' if flag else 'no', r, res))
