"""Fixed-seed run: model calibration, short searches, counter-check.

usage: python3 lauf.py modell | suche | gegenprobe
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modell import Model
from suche import Search


def modell():
    cases = [((1, 0, None, None), 27), ((2, 0, None, None), 54), ((3, 0, None, None), 81),
             ((0, 1, 7, None), 48), ((0, 1, 1, 1), 46), ((3, 1, None, None), 141)]
    for args, want in cases:
        M = Model(*args)
        S = Search(M, 0)
        d, c = S.dim(), S.covers()
        print("Rmax", args, "m", M.m, "dim", d, "covers", c)
        assert d == want and c


def suche():
    for args, rounds, seed in [((1, 0, None, None), 300, 1), ((0, 1, 1, 1), 6000, 11)]:
        M = Model(*args)
        S = Search(M, seed)
        t = time.time()
        b = S.run(rounds)
        c = S.covers()
        print("search", args, "rounds", rounds, "seed", seed, "best", b, "covers", c)
        assert c and S.dim() == b
        print("  seconds", round(time.time() - t), file=sys.stderr)


def gegenprobe():
    M = Model(1, 0, falsch=True)
    assert Search(M, 0).covers(), "falsified tau is not contained in R_max"


if __name__ == "__main__":
    {"modell": modell, "suche": suche, "gegenprobe": gegenprobe}[sys.argv[1]]()
