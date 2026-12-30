#!/usr/bin/env python3
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from purewindows import *
from collections import Counter

def basis(A):return list(piv(A).values())
def components(W,F,w):return {a:[combvec(W,q) for q in ker([quotient(v,a,w) for v in W])] for a in sorted(F-{0})}
def outspan(T,m,F,z):
 J=[i for i,t in enumerate(T) if t[0] in F];terms=[T[i] for i in J];w=(2 if z==1 else 3)*m;other=(3 if z==1 else 2)*m
 V=[lift(t[0],t[z],w) for t in terms];assert rk(V)==len(V)
 W=basis([combvec(V,sum(((t[3-z]>>k)&1)<<i for i,t in enumerate(terms)))for k in range(other)])
 return J,terms,w,other,V,W

def rebuild(T,J,terms,w,other,V,P,F,z):
 n=len(terms);K=components(P,F,w);B=[];b=[];M=[]
 for a,X in K.items():
  for x in X:
   if rk(B+[x])>len(B):B.append(x);b.append((a,rows(x,w)[(a&-a).bit_length()-1]));M.append(0)
 assert len(B)==n
 # Exact target output slice representation in new product basis.
 for k in range(other):
  x=combvec(V,sum(((t[3-z]>>k)&1)<<i for i,t in enumerate(terms)));q=solve_sum(B,x);assert q is not None
  for i in range(n):
   if q>>i&1:M[i]|=1<<k
 U=[t for i,t in enumerate(T) if i not in J]
 for (a,x),v in zip(b,M):
  if z==1:U.append((a,x,v))
  else:U.append((a,v,x))
 U=merge_axis(U);return U

def ext1(T,m,F,z=1):
 J,terms,w,other,V,W=outspan(T,m,F,z);n=len(V);assert len(W)==n-1
 K=components(W,F,w);r0=rk([x for X in K.values() for x in X]);need=n-r0
 P=piv(W);Q={a:basis([red(lift(a,1<<j,w),P) for j in range(w)])for a in sorted(F-{0})}
 C=Counter();cand=set()
 # Every pure extension adds at most one dimension per alpha class.
 for cols in itertools.combinations(sorted(Q),need):
  U=Q[cols[0]]
  for a in cols[1:]:
   U=intersect_basis(U,Q[a])
   if not U:break
  C[len(U)]+=1
  if len(U)>20:raise RuntimeError('large quotient intersection')
  cand.update(bitspan(U)[1:])
 orig=next(red(v,P) for v in V if red(v,P));good=[]
 for q in sorted(cand):
  X=W+[q];U=components(X,F,w)
  if rk([v for Z in U.values() for v in Z])==n:good.append(q)
 assert orig in good
 assert sum(map(len,components(V,F,w).values()))==n
 print('defect-one window',tuple(sorted(F)),'target rank',n-1,'pure core',r0,'required colors',need,'intersection dims',sorted(C.items()),'candidate extensions',len(cand),'pure extensions',len(good),'new',len(good)-1,flush=True)
 new=[]
 for q in good:
  if q==orig:continue
  U=rebuild(T,J,terms,w,other,V,W+[q],F,z);assert len(U)==len(T);verify(U,m);new.append((q,U))
 return new

if __name__=='__main__':
 S=subspaces()
 for f in NAMES:
  T=load(f);cnt=Counter();ln=0
  for F in sorted(S[3],key=lambda x:tuple(sorted(x))):
   if fullwindow(T,F,16) is not None:continue
   terms=[t for t in T if t[0] in F];n=len(terms)
   z=1 if rk([c for a,b,c in terms])==n-1 else (2 if rk([b for a,b,c in terms])==n-1 else 0)
   if not z:print('defect-two deferred',f,tuple(sorted(F)));continue
   for q,U in ext1(T,16,F,z):
    ln+=1;h=check_reduction(U,16,(f,F,q));r,arg,s=nextbest(U,16);cnt[r]+=1
    if r>=5:
     V=check_cut(U,16,*arg,79-r);print('NEW',f,tuple(sorted(F)),q,arg,len(V));json.dump(V,open('exthit.json','w'));raise SystemExit
  print('input',f,'new extensions',ln,'cut loss',sorted(cnt.items()),flush=True)
