#!/usr/bin/env python3
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from merge import *
from itertools import combinations
from collections import Counter
from tri import piv,ker,combvec

def plane(a,b):return tuple(sorted((a,b,a^b)))
def space_cards(T,m,z):
 G=collections.defaultdict(list)
 for a,b,c in T:G[a].append((b,c)[z])
 # exact supported coefficient vectors, by their unique nonzero row space
 L={};P={}
 for a,V in G.items():
  assert rk(V)==len(V)
  for i,v in enumerate(bitspan(V)):
   if i==0:continue
   R=list(piv([(v>>(m*j))&((1<<m)-1) for j in range(2+z)]).values())
   if len(R)==1:L.setdefault(R[0],{}).setdefault(a,[]).append(i)
   if len(R)==2:P.setdefault(plane(*R),{}).setdefault(a,[]).append(i)
 Q=set(P)|{plane(a,b) for a,b in combinations(L,2)}
 out={}
 for t in sorted(Q):
  C=collections.defaultdict(list)
  for x in t:
   for a,B in L.get(x,{}).items():C[a]+=B
  for a,B in P.get(t,{}).items():C[a]+=B
  B={a:tuple(piv(V).values()) for a,V in C.items()}
  out[t]=(sum(map(len,B.values())),B)
 generic=max((sum(rk(V) for V in B.values()) for B in L.values()),default=0)
 return L,P,out,generic

def compatible(S,T):
 a,b=S[:2];c,d=T[:2]
 return ((a&c).bit_count()*(b&d).bit_count()+(a&d).bit_count()*(b&c).bit_count())%2

def pairing(A,B):return sum(rk([sum(((x&y).bit_count()%2)<<j for j,y in enumerate(B[a])) for x in A[a]])for a in A.keys()&B.keys())

def seq_project(T,m,S,D):
 # Convert one nondegenerate 2D pairing into two nested projections.
 l1=S[0];d1=next(d for d in D if (l1&d).bit_count()%2);l2=next(l for l in S if not (l&d1).bit_count()%2);d2=next(d for d in D if not (l1&d).bit_count()%2)
 assert (l2&d2).bit_count()%2
 # l2 restricts to the first hyperplane, d2 descends to first quotient.
 l2p=project_row(l2,m,l1,d1,1,True);d2p=project_row(d2,m,l1,d1,1,False)
 U=merge_axis(project(T,m,l1,d1));V=merge_axis(project(U,m-1,l2p,d2p));verify(V,m-2)
 return V,(l1,d1,l2p,d2p)

def scan(T,m=16,goal=10):
 L,LP,A,a0=space_cards(T,m,0);D,DP,B,b0=space_cards(T,m,1)
 am=max(x[0]for x in A.values());bm=max(x[0]for x in B.values())
 # Generic plane has no rank-2 generator or two special rank-1 lines,
 # hence sum<=a0/b0. Safe elimination if a0+bm, b0+am < goal.
 print('plane-card sizes',len(A),len(B),'rank2 supports',len(LP),len(DP),'loss hist L',sorted(Counter(x[0] for x in A.values()).items()),'D',sorted(Counter(x[0] for x in B.values()).items()),'generic bounds',a0,b0,flush=True)
 assert max(a0+bm,a0+b0)<goal-1,('generic input rest',a0,b0,am,bm)
 # Generic output planes may contain one special direction; if its
 # contribution is large enough, the coefficient subspace is exactly
 # that line's. Find one compatible generic completion per pair.
 H=Counter();best=0;arg=None;tests=0;cases=0
 # Only potentials >=goal are needed for exclusion; also exact best
 # for potentials >=goal-1 when the generic bound allows it.
 bound=max(a0+bm,a0+b0);thresh=goal-1;gc=Counter()
 for S,(l,A0) in sorted(A.items()):
  for d,Ds in sorted(D.items()):
   B0={a:tuple(piv(X).values()) for a,X in Ds.items()};d0=sum(map(len,B0.values()))
   if l+d0<thresh:continue
   if not any((x&d).bit_count()%2 for x in S):continue
   U=next((plane(d,d2) for d2 in range(1,1<<m) if d2!=d and compatible(S,plane(d,d2)) and plane(d,d2) not in B),None)
   if U is None:continue
   k=pairing(A0,B0);v=l+d0-k;gc[l+d0,k]+=1
   if v>best:best=v;arg=(S,U)
   if v>=goal:
    V,cs=seq_project(T,m,S,U);assert len(V)==len(T)-v
    print('HIT GENERIC plane',m,S,U,v,cs,flush=True);json.dump(V,open('planehit.json','w'));raise SystemExit
 assert all(v-k<goal-1 for v,k in gc)
 print('generic output high-line types',sorted(gc.items()),flush=True)
 for S,(l,A0) in sorted(A.items()):
  if l+bm<thresh:continue
  for U,(d,B0) in sorted(B.items()):
   if l+d<thresh:continue
   cases+=1
   if not compatible(S,U):continue
   tests+=1;k=pairing(A0,B0);v=l+d-k;H[l+d,k]+=1
   if v>best:best=v;arg=(S,U)
   if v>=goal:
    V,cs=seq_project(T,m,S,U);assert len(V)==len(T)-v
    print('HIT plane',m,S,U,v,cs,flush=True);json.dump(V,open('planehit.json','w'));raise SystemExit
 if arg:
  V,cs=seq_project(T,m,*arg);assert len(V)==len(T)-best
 else:cs=None
 print('potential >=',thresh,'pairs',cases,'nondegenerate',tests,'hist (potential,pairing)',sorted(H.items()),'best among these',best,'generic cap',bound,'witness cuts',cs,flush=True)
 return best,arg,bound
if __name__=='__main__':
 for f in ('s0','s2','s3','s4','s5'):
  print('input',f);scan(load(f))
