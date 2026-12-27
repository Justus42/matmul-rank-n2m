"""Loss-line projected one-transporter classification and lift degrees.
Finite rank computations over F2 remain valid over any extension.
"""
from linear import *
from collections import Counter
import json
R=pt(1,1,5)^pt(2,2,5)^pt(4,4,5)
X=ker([R],15)
H=basis([sum(1<<(15*i+5*i+j) for i in range(3)) for j in range(5)]+[pt(p,R,15) for p in (1,2,4)])
def ev(G,x):return sum(dot((G>>(15*k))&32767,x)<<k for k in range(3))
def con(p,L,N=None):return [pt(n,pt(p,e,5),15) for n in (ker([p],3) if N is None else N) for e in L]
def K(S):
    return basis(red(v,H) for v in ker([g for p in S for g in con(p,ker([p],5))],45))
def embed(g):
    return sum(((g>>(9*i+3*j))&7)<<(15*i+5*j) for i in range(3) for j in range(3))
# core 3 labels test basis, two missing (1,2)
G0=(813571,2388017,9447985)
assert len(K((3,4,5,6,7)))==3
assert basis(red(embed(x),H) for x in G0)==K((3,4,5,6,7))
assert len(K((1,2,3,5,6,7)))==1
cases=[('one',K((1,2,3,5,6,7))[0])]
for a,b in product((0,1),repeat=2):cases.append(('two'+str(a)+str(b),embed(G0[2]^(G0[0] if a else 0)^(G0[1] if b else 0))))
cases.append(('rank1',pt(1,pt(1,8,5),15)))
def fibres(G):
    return tuple(ker([p]+[sum(dot(G,pt(n,pt(p,1<<g,5),15))<<g for g in range(5)) for n in ker([p],3)],5) for p in range(1,8))
def lifts(Ls):
    for p0 in range(1,8):
        Eq=[e for p,L in enumerate(Ls,1) for e in con(p,L,ker([p,p0],3))]
        V=basis(red(v,H) for v in ker(Eq,45))
        rank1=basis(red(pt(p0,x,15),H) for x in X)
        # no rank-one perturbation violates projected relaxed conditions
        assert all(not red(v,V) for v in rank1)
        yield p0,V,rank1
def run(out):
    C=Counter();F=open(out,'w')
    for typ,G in cases:
        L=fibres(G)
        I=ker([x for p in L for x in ker(p,5)],5)
        assert sum(map(len,L))-len(I)==24
        assert set(I)<={8,16}
        for d in range(len(I)+1):
          # independent cuts on I, normalized to the first d free label coords
          for pp in product(range(1,8),repeat=d):
            Ls=tuple(ker([*ker(B,5),*[I[j] for j,p in enumerate(pp) if p==a]],5) for a,B in enumerate(L,1))
            ii=ker([x for B in Ls for x in ker(B,5)],5)
            assert sum(map(len,Ls))-len(ii)==24
            assert rk(pt(a,l,5) for a,B in enumerate(Ls,1) for l in B)==14
            for p0,V,A in lifts(Ls):
              D=basis((*A,red(G,H)))
              assert all(not red(v,V) for v in D)
              ex=basis(red(v,D) for v in V)
              C[typ,d,len(ex)]+=1
              F.write(json.dumps(dict(typ=typ,G=G,cuts=pp,p0=p0,projected=Ls,lift_extra=ex),sort_keys=True,separators=(',',':'))+'\n')
        print(typ,'deficits',[4-len(x) for x in L],'I',I,flush=True)
    print('hist',sorted(C.items()),flush=True)
if __name__=='__main__':run(__import__('sys').argv[1])
