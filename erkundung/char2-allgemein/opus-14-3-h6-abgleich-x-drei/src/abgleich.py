# Part A of order opus-14-3-h6-abgleich-x-drei: assign the x.3 quantities of Dot's theorem
# (chatgpt-f2-x-drei-satz.md, -zwei.md, -drei.md) to every row of the old remainder register
# ../opus-14-3-h6-fall-zwei/ref/register.txt and classify the open rows:
#   (i)   in Rest 1 (theta = 1, (u, d_Omega, q) = (0, 0, 1)), excluded relative to X3 I-III;
#   (ii)  in Rest 2 (theta = 1, (u, d_Omega, q) != (0, 0, 1));
#   (iii) theta >= 2;
#   (iv)  not assignable.
# Dictionary (report, section 3):
#   frame of every row: m = 14, r = 5m - 1 = 69, dim V = 2m - 1 = 27, beta = 25 (OGL section 2),
#     pi' = dim V - beta;  u = 0 (title of the strand);
#   pair basis: |Omega| = 17 (OGL section 2, OST section 2), |Omega| = m + 1 + u + d_Omega + q and
#     a_Y = 2 pi' - u - d_Omega - q (H6 section 1, D3 section 2), so d_Omega + q = 2, i.e. (1, 1);
#   theta = sum_c delta_c - pi' with delta_c = 2 - dim K_c over the label types K = (K_0, K_1, K_2)
#     of D = F2^2 (ONB section 3.1); the bound T2: theta <= u + d_Omega + q (Theta-Karte);
#   the strand u = 0, rho' = 1 is the u = 0 part of H6 at theta >= 2 (ONB sections 2, 3.1): theta = 2.
# Environment (falsified conditions for counter-checks): OMEGA (default 17), BETA (default 25),
#   Q fixes q_Omega when |Omega| leaves it open, NOSTRAND=1 drops the strand condition theta >= 2 (then theta is only bounded by T2 and the types).
# usage: python3 abgleich.py register.txt  > register_x3.txt
import os, sys
from itertools import product
M = 14
R = 5 * M - 1
DIMV = 2 * M - 1
BETA = int(os.environ.get('BETA', '25'))
OMEGA = int(os.environ.get('OMEGA', '17'))
U = 0
NOSTRAND = os.environ.get('NOSTRAND') == '1'
PI = DIMV - BETA
# pair basis: 2 beta pair members, |Omega| Omega, a_Y active Y: r = 2 beta + |Omega| + a_Y
AY = R - 2 * BETA - OMEGA
s = OMEGA - (M + 1) - U                 # d_Omega + q
assert AY == 2 * PI - U - s, (AY, PI, s)
# d_Omega, q in {0, 1}; u <= d_Omega + q (E2); both = 1 iff s = 2
tuples = [(U, d, q) for d in (0, 1) for q in (0, 1) if d + q == s]
if 'Q' in os.environ: tuples = [t for t in tuples if t[2] == int(os.environ['Q'])]
assert len(tuples) == 1, tuples
TUP = tuples[0]
# label types of D = F2^pi' (pi' = 2): subspaces of F2^2
SP = [frozenset([0]), frozenset([0, 1]), frozenset([0, 2]), frozenset([0, 3]), frozenset(range(4))]
def dim(k): return len(k).bit_length() - 1
def supp(K, a): return tuple(c for c in range(3) if a not in K[c])
thetas = {}
assert PI == 2 or NOSTRAND or os.environ.get('BETA'), PI
nlab = 1 << PI
for K in product(SP, repeat=3):
    if PI != 2: break
    if K[0] & K[1] & K[2] != {0}: continue
    th = sum(2 - dim(k) for k in K) - PI
    # Y labels 1, ..., 2 - u: support exactly two colours (one null colour); every label >= 2 colours
    ys = range(1, 3 - U)
    if any(len(supp(K, a)) < 2 for a in range(1, nlab)): continue
    if any(len(supp(K, a)) != 2 for a in ys): continue
    thetas.setdefault(th, 0); thetas[th] += 1
T2 = sum(TUP)                                # theta <= u + d_Omega + q
admissible = sorted(t for t in thetas if 1 <= t <= T2 and (NOSTRAND or t >= 2))
print('# frame: m=%d r=%d dimV=%d beta=%d pi=%d |Omega|=%d a_Y=%d tuple(u,dO,q)=%s T2: theta<=%d' % (
    M, R, DIMV, BETA, PI, OMEGA, AY, TUP, T2))
print('# label types by theta (ordered colours, u=0): %s; admissible theta: %s' % (
    ' '.join('%d:%d' % kv for kv in sorted(thetas.items())), admissible))
def classify(th_set):
    if not th_set: return 'iv', 'no admissible theta'
    if all(t >= 2 for t in th_set): return 'iii', 'theta>=2'
    if th_set == [1]:
        return ('i', 'Rest 1') if TUP == (0, 0, 1) else ('ii', 'Rest 2')
    return 'iv', 'theta not fixed: %s' % th_set
cls, why = classify(admissible)
print('# kappa0 k r Fall j Tot slackS | theta u dO q pi | collisions | class')
n_open = 0; count = {}
for line in open(sys.argv[1]):
    if line.startswith('kappa0'): continue
    f = line.split()
    if len(f) < 8 or not f[0].isdigit(): continue
    if f[7] != 'open': continue
    n_open += 1
    th = '/'.join(map(str, admissible)) if admissible else '-'
    print('%2s %s %s %-2s %2s %2s %s | %s %d %d %d %d | not fixed by the row (label type (0,2,2) or (1,1,2), Y at one or two points) | (%s) %s' % (
        f[0], f[1], f[2], f[3], f[4], f[5], f[6], th, TUP[0], TUP[1], TUP[2], PI, cls, why))
    count[cls] = count.get(cls, 0) + 1
print('# open rows: %d; classes: %s' % (n_open, ' '.join('(%s)=%d' % kv for kv in sorted(count.items()))))
