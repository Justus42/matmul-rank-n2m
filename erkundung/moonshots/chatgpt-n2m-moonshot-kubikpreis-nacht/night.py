#!/usr/bin/env python3
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pilot import *
def cap(U,V):
    P=pivot(V)
    return basis([lin(U,f) for f in kernel([reduce(x,P) for x in U])])
def pickvecs(T,m,c):
    return [t[2] for t in T if av(t[0],c)]
def inner_detail(T,m):
    r=len(T);C=[t[2] for t in T]
    pubs=[];locs=[];deltas=[];over=[]
    for c in (1,2,3):
        q,E,D,K=data(T,m,c)
        loc=[]
        for x in range(1,8):
            inds=[j for j in E if av(T[j][0],c)==x]
            loc += [sum(((v>>i)&1)<<j for i,j in enumerate(inds))for v in kernel([C[j] for j in inds])]
        Kglobal=[sum(((v>>i)&1)<<j for i,j in enumerate(E))for v in K]
        pubs.append(Kglobal);locs.append(loc);deltas.append(q['delta']);over.append(q['overlap'])
        assert len(Kglobal)-len(loc)==q['overlap']
    tri=sum(map(len,pubs))-rank(sum(pubs,[]))
    triloc=sum(map(len,locs))-rank(sum(locs,[]))
    u=len(komega(T))-rank([C[j]for j in komega(T)])
    indep=rank([ten(a,w,3*m)for a,b,w in T])==r
    if indep:
        assert triloc<=2*u and tri<=sum(over)+2*u
        if not any(deltas):assert tri==0
    return (len(komega(T)),u,tuple(deltas),tuple(over),tri,triloc,rank(sum(pubs,[])),r-3*m)
def outer_detail(T,m,z):
    label=[sum(((a&sum(1<<(2*i+j)for i in range(3)if z>>i&1)).bit_count()%2)<<j for j in range(2))for a,b,w in T]
    P=[basis([b for (a,b,w),l in zip(T,label) if l==x]) for x in (1,2,3)]
    p=[len(V)for V in P]
    assert rank(sum(P,[]))==2*m
    g=len(cap(cap(P[0],P[1]),P[2]))
    pairs=[len(cap(P[i],P[j])) for i,j in itertools.combinations(range(3),2)]
    E,d,K,e,delta,t=outer(T,m,z)
    rows=[ten(x,b,2*m)for x,S in zip((1,2,3),P)for b in S]
    epsdual=rank(rows)-2*m
    assert t==sum(p)-2*m and epsdual==t-g and 2*g<=t and epsdual<=delta
    if t==2*delta:assert all(k==g for k in pairs) and g==delta
    return tuple(p),g,tuple(pairs),epsdual,delta,t,t-2*g
def coupled_weighted(T,m,verify=True):
 C=[w for a,b,w in T];O=komega(T)
 Q=[];tr=[];ep=[]
 for c in (1,2,3):
  E=[j for j,t in enumerate(T) if av(t[0],c)]
  V=[C[j] for j in E];X=[av(T[j][0],c)for j in E]
  K=kernel(V)
  weighted=[ten(x,v,3*m) for x,v in zip(X,V)]
  Q.append(basis([lin(weighted,k)for k in K]))
  WW=basis(trans(V,3*m));MW,H,_=parts(WW,X,3)
  tr.append(len(H)-len(WW));ep.append(len(MW)-len(WW))
  assert len(Q[-1])==rank(WW+MW)-len(WW)
  assert len(Q[-1])<=min(tr[-1],2*ep[-1]) and tr[-1]<=2*len(Q[-1])
 u=len(O)-rank([C[j] for j in O])
 bound=sum(map(len,Q))-rank(sum(Q,[]))
 if verify:
  assert rank([ten(a,w,3*m)for a,b,w in T])==len(T)
  assert u<=bound<=min(len(Q[c])+len(Q[d])for c,d in itertools.combinations(range(3),2))
 return u,tuple(tr),tuple(ep),tuple(map(len,Q)),bound

def test_abstract():
 # Three rank-two matrices, one shared output. Each two-color bound is tight.
 def matrix(x,y):
  return sum(((x>>i&1)<< (2*i)) | ((y>>i&1)<<(2*i+1)) for i in range(3))
 A=[matrix(1,2),matrix(1,6),matrix(5,2)]
 T=[(a,1,1)for a in A]
 assert all(j in komega(T)for j in range(3))
 result=coupled_weighted(T,1)
 assert result==(2,(1,1,1),(1,1,1),(1,1,1),2)
 print('abstract sharp coupling, actual AC-independent (not Brent)',result)
 rng=random.Random(3012)
 for i in range(2000):
  T=[]
  for j in range(rng.randrange(1,17)):
   a=rng.randrange(1,64);v=rng.randrange(1,8)
   if rank([ten(x,w,3)for x,b,w in T]+[ten(a,v,3)])>len(T):T.append((a,1,v))
  coupled_weighted(T,1)
 print('abstract AC-independent random tests',2000)
def main():
    for name in NAMES:
        T=load(name);brent(T,16)
        print(name,'inner',inner_detail(T,16))
        print('weighted u,t,epsdual,a,bound',coupled_weighted(T,16))
        print('outer', [outer_detail(T,16,z)for z in range(1,8)])
    T=[tuple(x)for x in json.load(open('coupled246.json'))[3]];brent(T,32)
    print('246 inner',inner_detail(T,32))
    print('246 weighted',coupled_weighted(T,32,False))
    print('246 outer',[outer_detail(T,32,z)for z in range(1,8)])
    # abstract triangle residual: three plane lines in 2-space, no common core and one relation.
    P=[[1],[2],[3]];assert len(cap(cap(P[0],P[1]),P[2]))==0 and sum(map(len,P))-rank(sum(P,[]))==1
    print('abstract triangle residual',1)
    test_abstract()
if __name__=='__main__':main()
