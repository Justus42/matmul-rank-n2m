"""Rationale Zertifikate für die Elimination der Defekte, normiert auf m=1."""
from fractions import Fraction as F


def certificate(label, x, d, projected, g=F(0), e=F(0), h=F(0), nu=F(0)):
    v = x - g - 2*d - 2*e - h
    n = (3 - 3*x)/5 + g + d + e
    s = n - v
    rank = (24 + x)/5
    space = rank - 3 - g
    budget = 12*(d + projected) + h - 2*nu
    assert min(v, n, s, g, d, e, h, nu) >= 0
    assert 5*s == budget and 6*n == space + budget
    assert 8*x + 12*projected - 3 - 10*g - 3*d - 15*e - 4*h - 2*nu == budget - 5*s
    assert (19*x + 30*d + 60*projected + 5*h - 9 - 35*g - 30*e - 10*nu
            == 5*(space + budget - 6*n))
    print(label, "x", x, "d", d, "t", projected, "v", v, "n", n,
          "s", s, "r", rank)


if __name__ == "__main__":
    certificate("t=0", F(13, 33), F(5, 99), F(0))
    certificate("4t=d", F(3, 8), F(1, 24), F(1, 96))
    x, d = F(6, 25), F(3, 25)
    n = (3 - 3*x)/5 + d
    s_dim = (9 + x)/5
    print("Q21, reines d: (6n-dim S)/d", (6*n - s_dim)/d)
