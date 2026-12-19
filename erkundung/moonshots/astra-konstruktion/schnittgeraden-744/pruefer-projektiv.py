#!/usr/bin/env python3
"""Verify the same 744-column certificate with all of P^1(F_17)."""
import json
from collections import defaultdict
from pruefer import load, H, M, N, P

def verify(data):
    q = 17
    pts, lines = data["points"], data["lines"]
    assert data["parameters"] == list(range(q+1))
    # Parameter q represents [1:0]; finite t represents [t:1].
    def L(t):
        return [1,0] if t==q else [-t%q,1]
    def coef(I):
        v = [1]
        for t in I:
            a,b = L(t)
            v = [((a*v[j] if j < len(v) else 0) +
                  (b*v[j-1] if j else 0)) % q for j in range(len(v)+1)]
        return v
    def ev(t,w):
        return w[-1] if t==q else sum(c*pow(t,j,q) for j,c in enumerate(w))%q
    def outer(i,j):
        u = [int(r==N-1) if i==q else pow(i,P*r,q) for r in range(N)]
        v = [int(c==P-1) if j==q else pow(j,c,q) for c in range(P)]
        return [a*b%q for a in u for b in v]
    a = [coef(I) for I in pts]
    inc = defaultdict(list)
    for i,I in enumerate(pts):
        for j,t in enumerate(I):
            inc[tuple(I[:j]+I[j+1:])].append((i,t))
    assert set(inc) == set(map(tuple, lines))
    sums = [[[0]*(H+1) for _ in range(H+1)] for _ in range(M)]
    supported = set()
    for S, vertices in inc.items():
        w = S[0]
        d = coef((*S,w))
        for t,v in vertices:
            den = ev(v,d)
            assert den
            factor = pow(den,-1,q)
            for s,u in vertices:
                B = [factor*x%q for x in outer(u,v)]
                if s==t:
                    for j in range(H+1):
                        for l in range(H+1):
                            sums[s][j][l] = (sums[s][j][l]+d[j]*B[l])%q
                else:
                    assert (s,t) not in supported
                    supported.add((s,t))
                    a0,a1=L(u); b0,b1=L(v); d0,d1=L(w)
                    iv=pow((a0*b1-a1*b0)%q,-1,q)
                    alpha=(d0*b1-d1*b0)*iv%q
                    beta=(a0*d1-a1*d0)*iv%q
                    Q=[alpha*z%q for z in B]
                    Pblock=[-beta*z%q for z in B]
                    for j in range(H+1):
                        for l in range(H+1):
                            assert (a[t][j]*Pblock[l]-a[s][j]*Q[l]+d[j]*B[l])%q==0
    for s in range(M):
        j0=next(j for j,x in enumerate(a[s]) if x)
        iv=pow(a[s][j0],-1,q)
        J=[((j0==l)-sums[s][j0][l])*iv%q for l in range(H+1)]
        for j in range(H+1):
            for l in range(H+1):
                assert (a[s][j]*J[l]+sums[s][j][l])%q == (j==l)
    return dict(p=q, projective=True,points=M,lines=len(lines),
                multiplications=data["claimed_multiplications"],
                explicit_coefficients=(len(supported)+M)*(H+1)**2,
                implicit_zero_coefficients=(M*(M-1)-len(supported))*(H+1)**2)

if __name__=="__main__":
    print(json.dumps(verify(load()),sort_keys=True))

