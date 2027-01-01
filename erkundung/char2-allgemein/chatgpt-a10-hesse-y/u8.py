#!/usr/bin/env python3
# Construct a local, non-Brent Hesse witness at pair rank 8, over F13.
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hesse import *
import ast

def construct(p=13):
 rng=Random(1398);F=Fhesse();raw=assess(F,p)
 R=[]
 for a,b,sol in raw:
  h=sol[:3];x,y=sol[3:];R.extend([tensor(a,h,p)+[x],tensor(b,h,p)+[-y%p]])
 for trial in range(1,10001):
  tt=[rng.randrange(p) for _ in range(8)]
  M=list(map(list,zip(*R)))+list(map(list,zip(*[[t*x%p for x in r] for t,r in zip([x for t in tt for x in (t,t)],R)])))
  _,K=rankker(M,16,p)
  if len(K)<2:continue
  u,v=K[:2]
  if any((u[2*i]*v[2*i+1]-u[2*i+1]*v[2*i])%p==0 for i in range(8)):continue
  dat=[]
  for i,(a,b,sol) in enumerate(raw):
   A=lincomb([a,b],u[2*i:2*i+2],p);B=lincomb([a,b],v[2*i:2*i+2],p)
   x=(u[2*i]*sol[3]-u[2*i+1]*sol[4])%p;y=(-v[2*i]*sol[3]+v[2*i+1]*sol[4])%p
   dat.append((A,B,list(sol[:3])+[x,y]))
  a1,b1,a2,b2=[tuple(rng.randrange(p) for _ in range(3)) for i in range(4)]
  extra=[(a1,b1),(a2,b2),(vecadd(a1,a2,p),vecadd(b1,b2,p))]
  if rank([cross(a,b,p) for a,b in extra],p)<3:continue
  dat.extend((a,b,[0,0,1,0,0]) for a,b in extra)
  if any(not any(a) for a,b,s in dat):continue
  pts=[norm(a,p) for a,b,s in dat]
  if len(set(pts))!=11:continue
  Pairs=[];N=[];T=[];Z=[];Joint=[]
  for a,b,sol in dat:
   h=sol[:3];x,y=sol[3:]
   va=[a[i]*a[j]%p for i,j in MON];vb=[b[i]*b[j]%p for i,j in MON];vab=[(a[i]*b[j]+b[i]*a[j])%p for i,j in MON]
   for i,Q in enumerate(F,1):
    assert dot(h,[dot(r,va,p) for r in Q],p)==a[i]*x%p
    assert dot(h,[dot(r,vab,p) for r in Q],p)==(b[i]*x-a[i]*y)%p
    assert dot(h,[dot(r,vb,p) for r in Q],p)==-b[i]*y%p
   q=tensor(a,h,p)+[x];pp=[-r%p for r in tensor(b,h,p)]+[y];Pairs.append(q+pp)
   row=theta(F,a,b,sol,p);T.append(row);N.append(row[:9]);z=tensor(a,q,p);l=[(u-v)%p for u,v in zip(tensor(b,q,p),tensor(a,pp,p))];nn=[-v%p for v in tensor(b,pp,p)];Z.append(z);Joint.append(z+l+nn)
  rr=(rank(Pairs,p),rank(N,p),rank(T,p),rank(Z,p),rank(Joint,p))
  if rr!=(8,9,11,11,11):continue
  print('u8 local input',trial,rr,'no Y');print('t',tt)
  for d in dat:print(tuple(map(tuple,d)))
  return dat
 raise AssertionError('no local witness in test budget')
if __name__=='__main__':construct()
