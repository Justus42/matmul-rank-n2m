"""Finite tests of the exact and defect-robust Fano colour projectors."""
from itertools import product
from random import Random
from collections import Counter
from model import basis,rank,null,cross
from check import Bker,Blin,Bcoords,ten,brent,mask,moving
from framebase import gadget
import json

PSEQ=range(1,8)
L={n:[p for p in PSEQ if not ((n&p).bit_count()%2)]for n in PSEQ}
def dot(a,b):return (a&b).bit_count()%2
def span(X):return basis(list(X))
def coords(B,x):
 y=Bcoords(B,x)
 assert y is not None
 return y
def within(B,x):return rank(list(B)+[x])==len(B)
def extend(B,S):
 B=list(B);res=[]
 for x in S:
  if not within(B,x):B.append(x);res.append(x)
 return res
def intersect(S,n):
 return null([v for T in S for v in null(T,n)],n)
def comp(f,g):return [Blin(f,x)for x in g]
def add(f,g):return [x^y for x,y in zip(f,g)]
def shift(f,i):return [x<<i for x in f]
def proj(B,blocks,n):
 X=sum(blocks,[]);assert rank(X)==len(X)==len(B) and rank(X+list(B))==len(B)
 ids=[((1<<len(C))-1)<<sum(len(D)for D in blocks[:i])for i,C in enumerate(blocks)]
 return [[Blin(X,coords(X,x)&ids[i])for x in B]for i in range(len(blocks))]
def evalp(P,H,x):return Blin(P,coords(H,x))
def coefmap(G,m,x,p):
 if not p:return 0
 j=next(j for j in range(3)if p>>j&1)
 return sum(dot(g>>(m*j)&((1<<m)-1),x)<<i for i,g in enumerate(G))

def alg_data(T,m):
 assert brent(T,m);left=[];rows=[]
 for a,b,c in T:
  p=sum((a>>(2*i)&1)<<i for i in range(3));q=sum((a>>(2*i+1)&1)<<i for i in range(3));x=b>>m;y=b&((1<<m)-1)
  row=[(p,x),(q,y),(p^q,x^y)];left.append(row)
  for P,R in row:
   for j in range(3):
    for k in range(j+1,3):
     rows.append((R<<(m*j)if P>>k&1 else 0)^(R<<(m*k)if P>>j&1 else 0))
 G=null(rows,3*m);dat=[];extra=[]
 for row in left:
  (p,x),(q,y),_=row
  if cross(p,q):
   hs=[coefmap(G,m,x,P)for P,x in row];assert len(set(hs))==1
   dat.append((cross(p,q),(p,q,p^q),hs[0]))
  else:
   for c,(P,x) in enumerate(row):
    if P:extra.append((P,c,coefmap(G,m,x,P)))
 return len(G),dat,extra

def check(n,dat,extra=(),tag=''):
 assert rank([ten(l,h,n)for l,_,h in dat])==3*n
 Hp={p:[[]for c in range(3)]for p in PSEQ}
 for l,ps,h in dat:
  assert set(ps)==set(L[l])
  for c,p in enumerate(ps):Hp[p][c].append(h)
 for p,c,h in extra:Hp[p][c].append(h)
 Hp={p:[span(X)for X in H]for p,H in Hp.items()}
 Hs={p:span(sum(H,[]))for p,H in Hp.items()}
 S=[span(ten(ten(p,p,3),h,n)for p in PSEQ for h in Hp[p][c])for c in range(3)]
 assert rank(sum(S,[]))==6*n
 Delta=sum(map(len,S))-6*n
 A=intersect(list(Hs.values()),n);a=len(A)
 E0={p:extend(A,intersect([Hs[q]for q in PSEQ if q!=p],n))for p in PSEQ}
 B=A+sum(E0.values(),[])
 assert rank(B)==len(B)==n
 for p in PSEQ:assert rank(A+sum((E0[q]for q in PSEQ if q!=p),[]))==len(Hs[p])
 # common colour splitting
 ac=[intersect([Hp[p][c]for p in PSEQ],n)for c in range(3)]
 deltaP={p:sum(map(len,Hp[p]))-len(Hs[p])for p in PSEQ}
 assert sum(deltaP.values())+a-sum(map(len,ac))==Delta
 J=[]
 for c in range(3):J.append(extend(sum(J,[]),ac[c]))
 W=extend(sum(J,[]),A);eta=len(W)
 assert eta<=Delta and 6*sum(deltaP.values())<=7*Delta
 Pi={};F=[]
 for p in PSEQ:
  H=Hs[p];C=[j[:]for j in J]
  for c in range(3):C[c]+=extend(sum(C,[]),Hp[p][c])
  assert rank(sum(C,[]))==len(H)
  pi=proj(H,C,n)
  # exact overlap-projection space from all original point colour relations
  groups=Hp[p];G=sum(groups,[])
  for rel in Bker(G):
   off=0
   for c in range(3):
    mask0=(1<<len(groups[c]))-1;F.append(Blin(groups[c],rel>>off&mask0));off+=len(groups[c])
  Kparts=[span(evalp(pi[c],H,w)for w in W)for c in range(3)]
  Kp=sum(Kparts,[]);F+=Kp
  I=[intersect([Kparts[c],J[c]],n)for c in range(3)]
  I[0]+=W
  for c in range(3):assert rank(I[c])==len(I[c])
  assert rank(sum(I,[]))==len(sum(I,[]))
  I[0]+=extend(sum(I,[]),Kp)
  # complement in each old colour containing the remaining common vectors
  for c in range(3):
   X=Kparts[c]+extend(Kparts[c],J[c])
   I[c]+=X[len(Kparts[c]):]
   I[c]+=extend(X,C[c])
  pi=proj(H,I,n);Pi[p]=pi
  for c in range(3):
   for j in range(3):
    assert all(evalp(pi[c],H,x)==(x if c==j else 0)for x in J[j])
   assert all(evalp(pi[c],H,x)==(x if c==0 else 0)for x in W)
 F=span(F);assert len(F)<=25*Delta
 for l,ps,h in dat:
  for c in range(3):
   for j,p in enumerate(ps):assert within(F,evalp(Pi[p][c],Hs[p],h)^(h if c==j else 0))
 # coordinate projection E; exception sections E0 are now disjoint slots
 e=n-a
 def ec(x):return coords(B,x)>>a
 def hc(x):return coords(B,x)&((1<<a)-1)
 Eb={p:[ec(x)for x in E0[p]]for p in PSEQ}
 Evec=sum(E0.values(),[])
 Fbar=span(ec(x)for x in F)
 # build global maps by linear interpolation at three points excluding Q.
 Maps=[]
 for c in range(2):
  mats=[[0]*e for j in range(3)]
  for q in PSEQ:
   U=extend([], [p for p in PSEQ if p!=q]);assert len(U)==3
   for x in E0[q]:
    ix=ec(x).bit_length()-1
    Y=[ec(evalp(Pi[p][c],Hs[p],x)^x)for p in U]
    for j in range(3):mats[j][ix]=Blin(Y,coords(U,1<<j))
    for p in PSEQ:
     if p==q:continue
     err=ec(evalp(Pi[p][c],Hs[p],x)^x)^Blin([mats[j][ix]for j in range(3)],p)
     assert within(Fbar,err)
  Maps+=mats
 Bg=span(Fbar+[Blin(A,x)for A in Maps for x in Fbar])
 assert len(Bg)<=7*len(Fbar)
 for i,A0 in enumerate(Maps):
  T=add(comp(A0,A0),A0);assert all(within(Bg,v)for v in T)
  for B0 in Maps[:i]:assert all(within(Bg,v)for v in add(comp(A0,B0),comp(B0,A0)))
 K=Bg[:]
 while True:
  Q=span(K+[Blin(A0,x)for A0 in Maps for x in K])
  if len(Q)==len(K):break
  K=Q
 assert len(K)<=64*len(Bg)
 Kq={q:intersect([K,Eb[q]],e)for q in PSEQ}
 assert sum(map(len,Kq.values()))==len(K)
 # exact joint spectral decomposition of the quotient
 Qbase=K+extend(K,[1<<i for i in range(e)])
 def quotient(x):return coords(Qbase,x)>>len(K)
 qdim=e-len(K)
 mats=[[quotient(Blin(A0,x))for x in Qbase[len(K):]]for A0 in Maps]
 for i,A0 in enumerate(mats):
  assert comp(A0,A0)==A0
  for B0 in mats[:i]:assert comp(A0,B0)==comp(B0,A0)
 qs=[]
 for bits in range(64):
  Q=[1<<i for i in range(qdim)]
  for i,A0 in enumerate(mats):
   Q=[Blin(A0,x)^(0 if bits>>i&1 else x)for x in Q]
  bb=len(span(Q));l1=bits&7;l2=bits>>3
  if bb:
   assert l1 and l2 and l1!=l2
   q=cross(l1,l2);assert q and all(within(span(quotient(x)for x in Eb[q]),y)for y in Q)
   qs.append(bb)
 assert sum(qs)==qdim
 Uraw=[hc(x)for x in F]
 for p in PSEQ:
  for c in range(2): # third follows from sum
   for q in PSEQ:
    if q!=p:
     for x in Kq[q]:Uraw.append(hc(evalp(Pi[p][c],Hs[p],Blin(Evec,x))))
 assert rank(Uraw)<=25*Delta+12*len(K)
 # take colour invariant closure in the common space
 HJ=[span(hc(x)for x in J[0]+W),span(hc(x)for x in J[1]),span(hc(x)for x in J[2])]
 pj=proj([1<<i for i in range(a)],HJ,a)
 U=span(Blin(pj[c],x)for x in Uraw for c in range(3))
 assert len(U)<=3*(25*Delta+12*len(K))
 assert len(U)==a,('common surviving',tag,n,a,Delta,len(K),len(U))
 assert a<=403275*Delta
 print(tag,'H,common,Delta,point defects,common defect,error,closure,common killed,eigen quotient',n,a,Delta,sum(deltaP.values()),eta,len(F),len(K),len(U),qdim)

def synthetic(seed):
 rng=Random(seed);n=12;labels=[]
 for j in range(n):
  q=rng.randrange(1,8)
  a,b=rng.sample([v for v in PSEQ if not dot(v,q)],2)
  # three forms with common kernel q
  labels.append((q,a,b))
 B=[]
 while len(B)<n:
  h=rng.randrange(1,1<<n)
  if rank(B+[h])>len(B):B.append(h)
 dat=[]
 for i,(q,a,b) in enumerate(labels):
  for l in PSEQ:
   if not dot(q,l):continue
   ps=tuple(next(p for p in L[l]if not dot(v,p))for v in (a,b,a^b))
   dat.append((l,ps,B[i]))
 # mixed coefficient terms with same frame, no fake colour conflicts
 D={}
 for l,ps,h in dat:D.setdefault((l,ps),[]).append(h)
 for (l,ps),X in D.items():
  if len(X)>1:dat.append((l,ps,X[0]^X[1]))
 return n,dat
if __name__=='__main__':
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
 check(*alg_data(T,16),tag='genuine79')
 check(*alg_data(gadget(T,16),16),tag='genuine86')
 TT,m=moving();check(*alg_data(TT,m),tag='nonminimal121')
 for seed in range(4):check(*synthetic(99+seed),tag='mixed aligned test '+str(seed))
 # Explicit counterexample: point-colour direct alone not enough, H*=H, dimension2.
 P=[None,[-1,0,1,-1],[-1,2,2,2],[-1,1,1,1],[-1,-1,2,0],[-1,0,0,0],[-1,2,-1,1],[-1,-1,1,2]]
 A=[]
 for l,ls in L.items():
  for h in (1,2,3):
   if {P[p][h]for p in ls}=={0,1,2}:
    A.append((l,tuple(next(p for p in ls if P[p][h]==c)for c in range(3)),h))
 check(2,A,tag='point-direct countermodel')
 for seed in range(6):
  rng=Random(1000+seed);n=5;D=[]
  for l,ls in L.items():
   for i in range(7):
    ps=ls[:];rng.shuffle(ps);D.append((l,ps,rng.randrange(1,1<<n)))
  check(n,D,tag='large colour-overlap '+str(seed))
