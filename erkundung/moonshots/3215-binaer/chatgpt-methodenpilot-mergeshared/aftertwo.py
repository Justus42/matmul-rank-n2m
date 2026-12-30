#!/usr/bin/env python3
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pilot import *
from planes import space_cards,compatible,pairing,seq_project

def scan14():
 for f in NAMES:
  T=load(f);_,_,A,a0=space_cards(T,16,0);_,_,B,b0=space_cards(T,16,1);mx=max(v[0] for v in A.values());my=max(v[0] for v in B.values());assert a0+my<9
  hist=Counter();count=0
  for S,(l,A0) in sorted(A.items()):
   if l+my<9:continue
   for U,(d,B0) in sorted(B.items()):
    if l+d<9 or not compatible(S,U):continue
    r=l+d-pairing(A0,B0)
    if r!=9:continue
    V,cs=seq_project(T,16,S,U);assert len(V)==70
    h=check_reduction(V,14,(f,S,U,cs));hist[h]+=1;count+=1
  print('full optimal explicit plane pair 70ers',f,count,'shared directions',sorted(hist.items()),flush=True)

def nextbestpairs(T,m,goal):
 G,L,D=cards(T,m);lm={l:sum(len(B).bit_length()-1 for B in V.values()) for l,V in L.items()};dm={d:sum(len(B).bit_length()-1 for B in V.values()) for d,V in D.items()}
 # For the selected schemes the one-sided loss <goal; require this,
 # otherwise this enumeration would not include all maximizers.
 assert max(lm.values(),default=0)<goal and max(dm.values(),default=0)<goal
 out=[]
 for l,ld in sorted(lm.items()):
  for d,dd in sorted(dm.items()):
   if ld+dd>=goal and (l&d).bit_count()%2:
    v,r=loss(L[l],D[d]);
    if v-r>=goal:out.append((l,d,v-r))
 return out

def scan30():
 for f in NAMES:
  T=load(f);G,L,D,ds,_=local(T);W=direct(T,T,16,16);S={l:signature(B) for l,B in L.items()};pool=[]
  for d,l1,l2 in product(sorted(ds),sorted(L),sorted(L)):
   if S[l1]!=S[l2] or ((l1^l2)&d).bit_count()%2!=1:continue
   U=check_cut(W,32,l1|(l2<<16),d|(d<<16),154)
   r,arg,s=nextbest(U,31)
   if r==5:pool.append((l1,l2,d))
  # Sample up to 8 actual width-31 schemes per input, then *all* optimal
  # second cuts in that sample. Deterministic masks and no random rank filter.
  rng=random.Random(30131);rng.shuffle(pool);hist=Counter();n=0;bad=0;tested=0
  for l1,l2,d in pool[:8]:
   U=check_cut(W,32,l1|(l2<<16),d|(d<<16),154)
   try:pairs=nextbestpairs(U,31,5)
   except AssertionError:
    bad+=1;continue
   tested+=1;assert pairs
   for l,d2,v in pairs:
    V=check_cut(U,31,l,d2,154-v);assert v==5
    h=check_reduction(V,30,(f,l1,l2,d,l,d2));hist[h]+=1;n+=1
  print('second best mixed cuts',f,'pool',len(pool),'first schemes checked',tested,'one-sided skipped',bad,'149ers',n,'shared directions',sorted(hist.items()),flush=True)
if __name__=='__main__':scan14();scan30()
