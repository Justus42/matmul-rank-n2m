"""Defect-two projected transporters, five full Fano points, core 3 labels."""
from linear import *
from collections import Counter
R=pt(1,1,3)^pt(2,2,3)^pt(4,4,3)
H=basis([sum(1<<(9*i+3*i+j) for i in range(3)) for j in range(3)]+[pt(p,R,9) for p in (1,2,4)])
def ev(G,x):return sum(dot((G>>(9*k))&511,x)<<k for k in range(3))
def con(p):return [pt(n,pt(p,e,3),9) for n in ker([p],3) for e in ker([p],3)]
def K(S):return basis(red(v,H) for v in ker([g for p in S for g in con(p)],27))
def mat(p,G):return [[dot(G,pt(n,pt(p,e,3),9)) for e in ker([p],3)] for n in ker([p],3)]
def detcoef(p,B):
    D=[]
    A=[mat(p,x) for x in B]
    for i in range(len(B)):
        for j in range(i,len(B)):
            a,b=A[i],A[j]
            D.append((a[0][0]*b[1][1]^a[0][1]*b[1][0])^(b[0][0]*a[1][1]^b[0][1]*a[1][0]) if i!=j else a[0][0]*a[1][1]^a[0][1]*a[1][0])
    return D
for p,q in [(1,2)]:
    B=K(set(range(1,8))-{p,q})
    assert B==(813571,2388017,9447985)
    assert detcoef(p,B)==[1,0,1,0,0,0] and detcoef(q,B)==[0,0,0,1,1,0]
    print('two missing',p,q,'basis',B)
    print('local matrices p', [mat(p,x) for x in B])
    print('local matrices q', [mat(q,x) for x in B])
    print('det coefficient p,q',detcoef(p,B),detcoef(q,B))
    print('binary points ranks',[(j,rk([cross(p,ev(g,pt(p,e,3))) for e in ker([p],3)]),rk([cross(q,ev(g,pt(q,e,3))) for e in ker([q],3)])) for j,g in enumerate(span(B))])
# choose c=e0, phi=e0*. Eigenpoints p=1,2,4,6; others 3,5,7.
C=K((1,2,4,6))
constraints=[pt(n,pt(p,e,3),9) for p in (3,5,7) for n in ker([p,1],3) for e in ker([p],3)]
D=basis(lincomb(C,v) for v in ker([sum(dot(g,w)<<i for i,g in enumerate(C)) for w in constraints],len(C)))
RR=basis(red(pt(1,y,9),H) for y in range(1,512))
assert len(D)==3 and all(not red(v,RR) for v in D)
assert basis(red(pt(1,pt(1,1<<i,3),9),H) for i in range(3))==D
print('t1 core allowed',len(C),len(D),'rank-one subspace',len(RR),'intersection',len(D)+len(RR)-rk((*D,*RR)))
