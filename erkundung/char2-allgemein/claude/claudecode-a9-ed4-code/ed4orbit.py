"""ed4orbit.py -- control: are the orbit directions of the residual affine group (y -> d*y + e*(x+1), fixing E: x=0 and X=(1,1,0))
tangent to the zero set?  Tested at the control points of ed4gen (T = identity).  Only the point coordinates of the tangent are given;
the remaining coordinates (n, c) are solved from J * (tau, rest) = 0."""
import sys
from ed4check import *
lines = [l for l in open(sys.argv[1]) if l.startswith("SOL")][:int(sys.argv[2])]
for line in lines:
    k, pts, n1, n2, c, t = parse(line); f = F(k); Num.f = f
    J, nv, ne = jacobian(f, pts, [(n1, n2)], c, t)
    r = rank(f, J)
    for name, tau in (("Streckung y->d*y", [(0, y) for (x, y) in pts]), ("Scherung y->y+e*(x+1)", [(0, x ^ 1) for (x, y) in pts])):
        tv = [v for xy in tau for v in xy]                          # 14 point coordinates (x,y per point)
        # solve J[:,14:] * rest = J[:,:14] * tv
        rhs = [0] * ne
        for i in range(ne):
            s = 0
            for j in range(14): s ^= f.mul(J[i][j], tv[j])
            rhs[i] = s
        Jr = [row[14:] for row in J]
        r1 = rank(f, Jr); r2 = rank(f, [row + [b] for row, b in zip(Jr, rhs)])
        print("k=%d  %s: tangent to zero set (to first order)? %s   (rank J_rest %d, augmented %d)" % (k, name, r1 == r2, r1, r2))
    # for the record: tangent vector with point part of the translation-like direction in x is not allowed (would move E or X)
