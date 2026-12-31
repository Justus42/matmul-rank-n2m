#!/usr/bin/env python3
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ext4 import *

def membership_pairs(Q):
 Qp={a:piv(B) for a,B in Q.items()};M={};H=Counter()
 for a,b in combinations(sorted(Q),2):
  U=[combvec(Q[a],k)for k in ker([red(x,Qp[b])for x in Q[a]])];H[len(U)]+=1
  assert len(U)<=16
  for x in bitspan(U)[1:]:M[x]=M.get(x,0)|(1<<a)|(1<<b)
 return M,H,Qp

def ext4d2(T,m,F,z):
 J,terms,w,other,V,W=outspan(T,m,F,z);n=len(V);assert len(W)==n-2
 P=piv(W);Q={a:basis([red(lift(a,1<<j,w),P) for j in range(w)])for a in sorted(F-{0})}
 K=components(W,F,w);r0=rk([x for X in K.values() for x in X]);need=n-r0
 M,H,Qp=membership_pairs(Q);mult=Counter(x.bit_count() for x in M.values());mx=max(mult);assert mx<need-1 and need>=7 and mx+2<need
 # mx+2<need: at least one >=3 and another >=2. If all <=2 capacity<=6.
 # Thus every candidate plane has a generating pair from these two lists.
 hi=[x for x,v in M.items() if v.bit_count()>=3];cand=set();ntry=0
 for x in hi:
  A=M[x];a=A.bit_count()
  for y,B in M.items():
   if x==y:continue
   d=y^x;b=B.bit_count();C=M.get(d,0);c0=C.bit_count() if C else 1
   if a+b+c0<need:continue
   if not C:
    # if d not in M, at most one colour; test iff could satisfy threshold.
    C=sum(1<<j for j,R in Qp.items() if red(d,R)==0)
   cap=a+b+C.bit_count()-(A&B&C).bit_count();ntry+=1
   if cap>=need:cand.add(tuple(sorted((x,y,d))))
 orig=tuple(sorted(bitspan(basis([red(v,P) for v in V]))[1:]));good=[]
 for U in sorted(cand):
  B=components(W+list(U[:2]),F,w)
  if rk([v for X in B.values() for v in X])==n:good.append(U)
 assert orig in good
 origsum=sum(map(len,components(V,F,w).values()))
 return cand,good,orig,origsum,(J,terms,w,other,V,W),(need,len(M),len(hi),ntry)
if __name__=='__main__':
 S=subspaces()
 for f in NAMES:
  T=load(f);cnt=Counter();mut=[];nleft=0
  for F in sorted(S[4],key=lambda x:tuple(sorted(x))):
   if fullwindow(T,F,16) is not None:continue
   terms=[t for t in T if t[0] in F];n=len(terms);d1=n-rk([b for a,b,c in terms]);d2=n-rk([c for a,b,c in terms]);
   if min(d1,d2)==1:continue
   z=1 if d2==2 else (2 if d1==2 else 0)
   if not z:nleft+=1;continue
   cand,good,orig,origsum,dat,stats=ext4d2(T,16,F,z);cnt[(len(cand),len(good),origsum-n)]+=1
   if len(good)>1 or origsum!=n:mut.append((tuple(sorted(F)),n,len(good),origsum-n));print('4D NEW MUTABLE',f,mut[-1],stats,flush=True)
   for q in good:
    if q!=orig:
     J,terms,w,other,V,W=dat;U=rebuild(T,J,terms,w,other,V,W+list(q[:2]),F,z);assert len(U)==79;verify(U,16);r,arg,s=nextbest(U,16)
     if r>=5:V=check_cut(U,16,*arg,79-r);print('FOUND',f,F,q,arg,len(V));json.dump(V,open('ext4d2hit.json','w'));raise SystemExit
  print('4D defect2',f,'hist (candidates,pure extensions,pure surplus)',sorted(cnt.items()),'remaining defect>=3',nleft,'mutable',mut,flush=True)
