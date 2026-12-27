# Point-line step of Satz 1 and the register of the remaining cases.
# Points of PG(2,2) are the nonzero vectors 1..7 of F2^3, lines are {p, q, p^q}.
# A D-inactive k sits in a special colour-0 group (point P = p_k), its column c_k is not on
# its line.  A non-special relation inactive i (column c_i = p_i) needs a D-inactive k with
# q_k = q_i and a D-inactive k' with r_k' = r_i (Lemma U).  Given the possible lines of the
# D-inactives, this program lists which non-special points p_i are reachable.
from itertools import combinations
PTS = range(1, 8)
def lines_through(P):
    return [frozenset((P, x, P ^ x)) for x in PTS if x != P and x < P ^ x]
def reach(dlines, special):
    # dlines: list of (P, line) with P the colour-0 point of the D-inactives on that line
    Q = set(); R = set()
    for P, l in dlines:
        for x in l:
            if x != P: Q.add(x); R.add(x)   # q_k, r_k: both orientations allowed
    return sorted(set(p for q in Q for r in R if q != r for p in [q ^ r] if p not in special))
out = []
# case A: one special point P, all D columns on one line la through P -> D lines are the other two
for P in PTS:
    for la in lines_through(P):
        dl = [(P, l) for l in lines_through(P) if l != la]
        out.append(('A', P, tuple(sorted(la)), reach(dl, {P})))
mA = max(len(x[3]) for x in out)
print('case A (one special point, D columns on one line through it): max reachable non-special points =', mA)
# case B: one special point, D on all three lines
mB = max(len(reach([(P, l) for l in lines_through(P)], {P})) for P in PTS)
print('case B (one special point, D on three lines): max reachable =', mB)
# case C: two special points, each with a 1-dim code (D on two lines through each point)
mC = 0; cnt = {}
for P1, P2 in combinations(PTS, 2):
    for l1 in lines_through(P1):
        for l2 in lines_through(P2):
            dl = [(P1, l) for l in lines_through(P1) if l != l1] + [(P2, l) for l in lines_through(P2) if l != l2]
            k = len(reach(dl, {P1, P2}))
            cnt[k] = cnt.get(k, 0) + 1; mC = max(mC, k)
print('case C (two special points, D columns on one line through each): reachable counts', sorted(cnt.items()))
