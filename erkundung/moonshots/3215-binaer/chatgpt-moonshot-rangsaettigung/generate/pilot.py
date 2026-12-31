#!/usr/bin/env python3
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from multi import *
from two_cut import nextbest
from itertools import product,combinations
from collections import Counter,defaultdict
import random

NAMES=('s0','s2','s3','s4','s5')
def signature(V):return frozenset((a,b) for a,B in V.items() for b in B if b)
def maskcard(S):return sum(1<<(8*a+b) for a,b in S)
ALL=(1<<512)-1

def local(T):
 G,L,D=cards(T);d3=[d for d,B in D.items() if sum(len(x).bit_length()-1 for x in B.values())==3]
 assert all(len(x)==2 and all(len(B)==2 for B in x.values()) for x in L.values())
 assert all(len(x) in (1,3) and all(len(B)==2 for B in x.values()) for x in D.values())
 tab=Counter()
 for l,d in product(L,d3):
  v,r=loss(L[l],D[d]);par=(l&d).bit_count()%2
  k=len(L[l].keys()&D[d].keys());assert v==5 and r==par and (not par or k==1)
  tab[par,k]+=1
 # complete via exact span enumeration: outside these cards all losses zero.
 return G,L,D,d3,tab

def test_local(T,f):
 verify(T,16);assert len(T)==79 and len(merge_axis(T))==79
 G,L,D,ds,tab=local(T)
 X,Y=[multi(T,a) for a in (1,2)];assert X[0] is None and Y[0] is None and not X[1] and not Y[1]
 print(f,'exact cards (Ldim2, Ddim1, Ddim3)',len(L),len(D)-len(ds),len(ds),'potential5 (parity, shared color)',sorted(tab.items()),'all cross-color input/output intersections zero at width16')
 return L,D,ds

def check_reduction(T,m,stage):
 assert len(merge_axis(T))==len(T)
 H=tri_reduce(T);M=[]
 for ax in (1,2):
  R,C,n=multi(T,ax);M.append((ax,R,C,n))
 if H or any(x[1] is not None for x in M):
  U=apply_tri(T,H) if H else apply_multi(T,next(x[1] for x in M if x[1] is not None));verify(U,m)
  print('HIT',m,len(T),len(U),stage,H,M,flush=True);json.dump({'stage':stage,'m':m,'terms':U},open('hit.json','w'));raise SystemExit
 return tuple(sum(x[2].values()) for x in M)

def check_cut(T,m,l,d,expected):
 U=merge_axis(project(T,m,l,d));assert len(U)==expected;verify(U,m-1);return U

def direct_tests():
 for f in NAMES:
  T=load(f);L,D,ds=test_local(T,f);hist=Counter();rhist=Counter();best=None;big=0
  for l,d in product(sorted(L),sorted(ds)):
   if (l&d).bit_count()%2:
    U=check_cut(T,16,l,d,75);h=check_reduction(U,15,(f,l,d));hist[h]+=1
    r,arg,s=nextbest(U,15);rhist[r]+=1
    if r>big:big=r;best=(l,d,arg)
    if arg:V=check_cut(U,15,*arg,75-r)
    if r>=6:raise AssertionError(('new upper bound',f,l,d,arg))
  print(f,'all best local cuts',sum(hist.values()),'multi shared directions',sorted(hist.items()),'no decreasing triangle/multi; best second cut losses',sorted(rhist.items()),'example',best)


def mixed_equal():
 for f in NAMES:
  T=load(f);L,D,ds=local(T)[1:4];S={l:signature(B) for l,B in L.items()};W=direct(T,T,16,16);hist=Counter();rhist=Counter();n=0;best=None
  for d,l1,l2 in product(sorted(ds),sorted(L),sorted(L)):
   if S[l1]!=S[l2] or ((l1^l2)&d).bit_count()%2!=1:continue
   l=l1|(l2<<16);dv=d|(d<<16);U=check_cut(W,32,l,dv,154)
   h=check_reduction(U,31,(f,l1,l2,d));hist[h]+=1
   r,arg,s=nextbest(U,31);rhist[r]+=1;n+=1
   if arg:V=check_cut(U,31,*arg,154-r)
   if r==5 and best is None:best=(l1,l2,d,arg)
   if r>=6:raise AssertionError(('new upper bound',f,l1,l2,d,arg))
  print('same-type fully mixed saturation',f,n,'cross directions',sorted(hist.items()),'second losses',sorted(rhist.items()),'149 witness',best,flush=True)

def localtypes(T):
 _,L,D,ds,_=local(T);V={l:signature(B) for l,B in L.items()};W={d:signature(B) for d,B in D.items() if d in ds};types=defaultdict(list)
 for l,d in product([0]+sorted(L),[0]+sorted(ds)):
  if not(l or d):continue
  par=(l&d).bit_count()%2
  types[(V[l] if l else None,W[d] if d else None,par)].append((l,d))
 return types

def smalltrans(x,k,A):return sum(((x&r).bit_count()%2)<<j for j,r in enumerate(A))
def rotate(S,au,A,k):return None if S is None else frozenset((au[a],smalltrans(x,k,A)) for a,x in S)

def typed_scan():
 # Four type-pairs, all 1008 relative isotopies per pair. All local
 # card types including one-sided cut supports. Counts only cover first
 # cuts with potential loss >=4, which by local proof must use D3 and L2
 # at every nonzero coordinate block. Actual rank/transport tests sample
 # deterministic card matches with literal coefficient verification.
 IGL=[(P,Q) for P in gl(3) for Q in gl(2)];assert len(IGL)==1008
 for f,g in [('s0','s0'),('s0','s2'),('s2','s2'),('s3','s5')]:
  T,S=load(f),load(g);X=localtypes(T);Y=localtypes(S);ct=Counter();samples=defaultdict(list);rng=random.Random(4081);seen=Counter()
  XA=[(a,b,p,ALL if a is None else maskcard(a),ALL if b is None else maskcard(b),v)for (a,b,p),v in X.items()]
  for P,Q in IGL:
   au=[act_u(a,P,Q) for a in range(64)];QI=invmat(Q,2);PI=trans(invmat(P,3),3)
   for (aa,bb,p2),v2 in Y.items():
    a2=rotate(aa,au,QI,2);b2=rotate(bb,au,PI,3);am=ALL if a2 is None else maskcard(a2);bm=ALL if b2 is None else maskcard(b2)
    for a1,b1,p1,a1m,b1m,v1 in XA:
     if p1==p2:continue
     # at least one pair has both supports nonzero (parity1), so no ALL result
     U=am&a1m;V=bm&b1m;n=U.bit_count()+V.bit_count()
     if n<4:continue
     gooda,goodb=(a1,b1) if p1 else (a2,b2)
     a=next(iter({x for x,_ in gooda}&{x for x,_ in goodb}));r=bool((U>>(8*a))&255 and (V>>(8*a))&255)
     n-=r
     assert n<=4
     if n!=4:continue
     mode=(a1 is not None,b1 is not None,a2 is not None,b2 is not None)
     ct[mode]+=len(v1)*len(v2);seen[mode]+=1
     rec=(P,Q,rng.choice(v1),rng.choice(v2))
     # Uniform reservoir over feasible signature matches, not all masks;
     # 30 per support mode (actual l,d chosen uniformly in each type).
     lst=samples[mode]
     if len(lst)<30:lst.append(rec)
     else:
      j=rng.randrange(seen[mode]);
      if j<len(lst):lst[j]=rec
  ans=Counter();tests=0;two=Counter();example=None
  for mode,lst in sorted(samples.items()):
   for P,Q,(l1,d1),(l2,d2) in lst:
    U=check_cut(direct(T,isotopy(S,16,P,Q),16,16),32,l1|(l2<<16),d1|(d2<<16),154)
    h=check_reduction(U,31,(f,g,P,Q,l1,d1,l2,d2));ans[mode,h]+=1;tests+=1
    r,arg,st=nextbest(U,31);two[r]+=1
    if arg:V=check_cut(U,31,*arg,154-r)
    if r==5 and example is None:example=(P,Q,l1,d1,l2,d2,arg)
    if r>=6:raise AssertionError(('new upper bound',f,g,example,r))
  print('relative isotopy',f,g,'signature matches',sum(seen.values()),'physical masks with multiplicity',sum(ct.values()),'support mode counts',sorted(ct.items()),'sampled literal cuts',tests,'shared directions',sorted(ans.items()),'second losses',sorted(two.items()),'149 example',example,flush=True)

if __name__=='__main__':
 test_controls();controls();direct_tests();mixed_equal();typed_scan()
