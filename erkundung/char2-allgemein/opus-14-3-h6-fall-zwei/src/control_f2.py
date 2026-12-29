# Positive control for the relation test of fall2.py (function evaluate with the extra value s1).
# Seven inactives, one in every colour-0 group (0, P), line (P, q_P).  P1 = 1.  K is spanned by
# r_beta for the three beta with beta(P1) = 0 (S_P = {the member of (0, P)}, P != P1), so
# sum_{P != P1} beta(P) a_P = 0, and s1 := sum_{P != P1, alpha1(P) = 1} a_P with alpha1(P1) = 1.
# Then sum_{P != P1} P (x) a_P + P1 (x) s1 = 0 is a point relation in colour 0 with s1 outside
# W^in_{0,P1} = <a_{P1}>.  The test must report exactly one relation, in colour 0 (per = [1, 0, 0]).
# Without s1 (s1 replaced by a_{P1}, falsified) the relation must disappear (per = [0, 0, 0]).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ['NIN'] = '7'; os.environ['TOT'] = '0'; os.environ['J'] = str(14 - 2)
sys.path.insert(0, HERE)
import fall2 as f2
ra = f2.ra
NIN = 7
f2.NIN = NIN; f2.TOT = 0; ra.NIN = NIN; ra.W = 2 * NIN
lines = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 1)]
Tp = [(p, q, p ^ q) for p, q in lines]
P1 = 1
member = {Tp[i][0]: i for i in range(NIN)}
K = ra.Basis()
betas = [b for b in range(1, 8) if bin(b & P1).count('1') % 2 == 0]
for b in betas:
    K.add(sum(ra.cval(member[p], 0) for p in range(2, 8) if bin(b & p).count('1') % 2))
a1 = [a for a in range(1, 8) if bin(a & P1).count('1') % 2][0]
s1 = K.red(sum(ra.cval(member[p], 0) for p in range(2, 8) if bin(a1 & p).count('1') % 2))
def per(Tp, K, extra):
    out = []
    for c in range(3):
        Rc = ra.Basis(); nb = 0
        for p in range(1, 8):
            vals = [K.red(ra.cval(i, c)) for i in range(NIN) if Tp[i][c] == p]
            if c == 0 and p == P1 and extra is not None: vals.append(extra)
            B = ra.Basis(); b = [v for v in vals if B.add(v)]
            nb += len(b)
            for v in b: Rc.add(ra.ten(p, v))
        out.append(nb - Rc.r)
    return out
print('dim K =', K.r, 'relations with s1:', per(Tp, K, s1), 'evaluate:', f2.evaluate(Tp, K, 0, P1, s1))
print('relations without s1 (falsified):', per(Tp, K, None))
