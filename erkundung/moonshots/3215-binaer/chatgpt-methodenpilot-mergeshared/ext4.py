#!/usr/bin/env python3
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from extension import *
from math import comb

def intersection_candidates(Q,k):
 keys=sorted(Q);P={a:piv(B) for a,B in Q.items()};H=Counter();cand=set()
 def rec(U,pos,need):
  if need==0:
   H[len(U)]+=1
   if len(U)>20:raise RuntimeError(('large intersection',len(U)))
   cand.update(bitspan(U)[1:]);return
  if not U:H[0]+=comb(len(keys)-pos,need);return
  for i in range(pos,len(keys)-need+1):
   a=keys[i];V=[combvec(U,x) for x in ker([red(v,P[a]) for v in U])]
   rec(V,i+1,need-1)
 for i in range(len(keys)-k+1):rec(Q[keys[i]],i+1,k-1)
 assert sum(H.values())==comb(len(keys),k)
 return cand,H

def run4(T,m,F,z):
 J,terms,w,other,V,W=outspan(T,m,F,z);n=len(V);assert len(W)==n-1
 K=components(W,F,w);r0=rk([x for X in K.values() for x in X]);need=n-r0;assert need==4
 P=piv(W);Q={a:basis([red(lift(a,1<<j,w),P) for j in range(w)])for a in sorted(F-{0})}
 cand,H=intersection_candidates(Q,need);orig=next(red(v,P) for v in V if red(v,P));good=[]
 for q in sorted(cand):
  U=components(W+[q],F,w)
  if rk([v for X in U.values() for v in X])==n:good.append(q)
 assert orig in good
 # If unique span, check pure spaces directness (groups unique).
 origsum=sum(map(len,components(V,F,w).values()))
 return cand,H,good,orig,origsum,(J,terms,w,other,V,W)

if __name__=='__main__':
 S=subspaces()
 for f in NAMES:
  T=load(f);cnt=Counter();mut=[];nleft=0
  for F in sorted(S[4],key=lambda x:tuple(sorted(x))):
   if fullwindow(T,F,16) is not None:continue
   terms=[t for t in T if t[0] in F];n=len(terms);z=1 if rk([c for a,b,c in terms])==n-1 else (2 if rk([b for a,b,c in terms])==n-1 else 0)
   if not z:nleft+=1;continue
   cand,H,good,orig,origsum,dat=run4(T,16,F,z);cnt[(len(cand),len(good),origsum-n)]+=1
   if len(good)>1 or origsum!=n:mut.append((tuple(sorted(F)),n,len(good),origsum-n));print('4D NEW MUTABLE',f,mut[-1],flush=True)
   for q in good:
    if q!=orig:
     J,terms,w,other,V,W=dat;U=rebuild(T,J,terms,w,other,V,W+[q],F,z);assert len(U)==79;verify(U,16);r,arg,s=nextbest(U,16)
     if r>=5:V=check_cut(U,16,*arg,79-r);print('FOUND',f,F,q,arg,len(V));json.dump(V,open('ext4hit.json','w'));raise SystemExit
  print('4D defect1',f,'hist (candidates,pure extensions,pure surplus)',sorted(cnt.items()),'remaining defect>=2',nleft,'mutable',mut,flush=True)
