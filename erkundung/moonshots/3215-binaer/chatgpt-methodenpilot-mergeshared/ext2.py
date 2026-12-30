#!/usr/bin/env python3
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from extension import *

def ext2(T,m,F,z=1):
 J,terms,w,other,V,W=outspan(T,m,F,z);n=len(V);assert len(W)==n-2
 P=piv(W);Q={a:basis([red(lift(a,1<<j,w),P) for j in range(w)])for a in sorted(F-{0})}
 K=components(W,F,w);r0=rk([x for X in K.values() for x in X]);need=n-r0;assert need==8
 D={}
 for k in (2,3,4,5):
  C=Counter();cand=set()
  for cols in itertools.combinations(sorted(Q),k):
   U=Q[cols[0]]
   for a in cols[1:]:U=intersect_basis(U,Q[a])
   C[len(U)]+=1;assert len(U)<=10;cand.update(bitspan(U)[1:])
  D[k]=cand;print('defect2 intersection order',k,'dims',sorted(C.items()),'nonzero q',len(cand))
 assert not D[5]
 # A one-dimensional extension gains at most 4 colors, less than n−1−r0=7.
 # A two-dimensional extension needs >=8 summed image dimensions. Thus
 # it contains at least one direction in >=3 images, another in >=2.
 # This enumeration is complete even in the full ambient quotient.
 planes={tuple(sorted((x,y,x^y))) for x in D[3] for y in D[2] if x!=y}
 Qp={a:piv(B) for a,B in Q.items()};mult={}
 def memberships(x):
  if x not in mult:mult[x]=sum(1<<j for j,(a,B) in enumerate(Qp.items()) if red(x,B)==0)
  return mult[x]
 hist=Counter();cand=[]
 for x,y,z0 in sorted(planes):
  A,B,C=map(memberships,(x,y,z0));v=A.bit_count()+B.bit_count()+C.bit_count()-(A&B&C).bit_count();hist[v]+=1
  if v>=need:cand.append((x,y,z0))
 orig=tuple(sorted(bitspan(basis([red(v,P) for v in V]))[1:]));assert len(orig)==3
 good=[]
 for S in cand:
  U=W+list(S[:2]);K=components(U,F,w)
  if rk([v for X in K.values() for v in X])==n:good.append(S)
 assert orig in good
 print('defect2',tuple(sorted(F)),'target rank',n-2,'pure core',r0,'plane cands',len(planes),'capacity hist',sorted(hist.items()),'capacity >=8',len(cand),'pure extensions',len(good),'new',len(good)-1,flush=True)
 new=[]
 for S in good:
  U=W+list(S[:2]);dim=sum(map(len,components(U,F,w).values()))
  if S==orig:print('original color sum',dim,n);assert dim==n;continue
  T2=rebuild(T,J,terms,w,other,V,U,F,z);verify(T2,m);new.append((S,T2))
 return new
if __name__=='__main__':
 for f in ('s0','s3','s4','s5'):
  T=load(f);F=frozenset((0,5,10,15,34,39,40,45));out=ext2(T,16,F);cnt=Counter()
  for S,U in out:
   assert len(U)==79;r,arg,s=nextbest(U,16);cnt[r]+=1
   if r>=5:
    V=check_cut(U,16,*arg,79-r);print('NEW',f,S,arg,len(V));json.dump(V,open('ext2hit.json','w'));raise SystemExit
  print(f,'new plane extensions',len(out),'cut hist',sorted(cnt.items()))
