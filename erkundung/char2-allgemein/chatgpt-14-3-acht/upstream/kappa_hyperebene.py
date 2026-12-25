"""The hyperplane condition of (Z) applied to the M-level coupling model of kappa.

Reads a model line 'MODELL {json}' of ../opus-14-3-kappa/kopplung.py (M-level, no K).
For every ordered pair (P, Q) of points with M_{P,0}, M_{Q,0} != 0 and every choice of
hyperplanes M'_{P,0}, M'_{Q,0} it computes sum_{(p,q)} dim Z_{p,q} with the K-free part
of (Z): alpha outside M'_{P,0} is admissible at p = P only for q in {Q, P+Q}, alpha
outside M'_{Q,0} at p = Q only for q in {P, P+Q}.  Standard library only.
Usage: python3 kappa_hyperebene.py MODELFILE
"""
import sys
import os
import json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf2 import rank  # noqa: E402


def hyperplanes(sub):
    sub = set(sub)
    out, seen = [], set()
    for f in range(1, 16):
        h = frozenset(a for a in sub if bin(a & f).count("1") % 2 == 0)
        if 2 * (len(h) + 1) == len(sub) + 1 and h not in seen:
            seen.add(h)
            out.append(h)
    return out


def total(M, P, Q, HP, HQ):
    tot = 0
    for p in range(1, 8):
        for q in range(1, 8):
            if p == q:
                continue
            r = p ^ q
            al = [a for a in M[0][p - 1] if a in M[1][q - 1] and a in M[2][r - 1]]
            if p == P and q not in (Q, P ^ Q):
                al = [a for a in al if a in HP]
            if p == Q and q not in (P, P ^ Q):
                al = [a for a in al if a in HQ]
            tot += rank(al)
    return tot


def main(fn):
    line = open(fn).read().split("MODELL ")[1]
    M = json.loads(line)["M"]
    print("M-Ebene ohne Hyperebenenbedingung: sum dim Z =", total(M, 0, 0, set(), set()))
    best = 0
    for P in range(1, 8):
        for Q in range(1, 8):
            if P == Q or not M[0][P - 1] or not M[0][Q - 1]:
                continue
            b = max(total(M, P, Q, HP, HQ)
                    for HP in hyperplanes(M[0][P - 1]) for HQ in hyperplanes(M[0][Q - 1]))
            print("P=%d Q=%d: max sum dim Z = %d" % (P, Q, b))
            best = max(best, b)
    print("Maximum mit Hyperebenenbedingung:", best)


if __name__ == "__main__":
    main(sys.argv[1])
