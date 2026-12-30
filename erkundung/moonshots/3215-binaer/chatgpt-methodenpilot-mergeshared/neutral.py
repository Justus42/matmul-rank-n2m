#!/usr/bin/env python3
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from aftertwo import *

def groupkey(T):
 G={}
 for a,b,c in T:
  V=G.setdefault(a,{})
  while b:
   x=b&-b;j=x.bit_length()-1;b^=x;V[j]=V.get(j,0)^c
 return tuple((a,tuple(sorted((b,c) for b,c in V.items() if c))) for a,V in sorted(G.items()) if any(V.values()))

def neighbors(T):
 A=tri_data(T);maps={a:[spanmap(V) for V in G] for a,G in A.items()}
 # Complete for this initial state: all output spans pairwise disjoint;
 # no input belongs to all three colors of a line (multi would reduce).
 assert not multi(T,2)[1] and not multi(T,1)[0]
 D=collections.defaultdict(list)
 for a,M in maps.items():
  for v in M[0]:
   if v:D[v].append(a)
 seen=set();outs=[];cost=Counter()
 for v,labels in sorted(D.items()):
  if len(labels)<2:continue
  for a,b in combinations(sorted(labels),2):
   c=a^b
   if c in labels:raise AssertionError('multi-dependent colors at shared input')
   cand=set().union(*(maps[j][1].keys()-{0} for j in (a,b,c) if j in maps))
   for w in sorted(cand):
    m=(tuple(sorted((a,b,c))),v,w)
    if m in seen:continue
    seen.add(m)
    U=merge_axis(T+[(a,v,w),(b,v,w),(c,v,w)])
    delta=len(U)-len(T);cost[delta]+=1
    assert delta>=0
    if delta==0:outs.append((m,U))
 # distinct grouped tensors only; do not confuse alternative factorizations
 # of the same slices with new neighbors.
 K={groupkey(U):(m,U) for m,U in outs};K.pop(groupkey(T),None)
 return list(K.values()),cost

def try_neighbors(T,m,stage):
 X,cost=neighbors(T);g=Counter();rhist=Counter()
 for H,U in X:
  verify(U,m);n=check_reduction(U,m,(stage,H));g[n]+=1
  if m==31:
   r,arg,s=nextbest(U,m);rhist[r]+=1
   if r>=6:
    V=check_cut(U,m,*arg,len(U)-r);json.dump(V,open('neutralhit.json','w'));print('NEW',m,stage,H,arg,len(V));raise SystemExit
 print('neutral from',stage,'rank deltas',sorted(cost.items()),'new slice tensors',len(X),'shared directions',sorted(g.items()),'next cut',sorted(rhist.items()),flush=True)

def pilot_neutral():
 for f in ('s0','s2','s3','s4','s5'):
  T=load(f);_,_,A,_=space_cards(T,16,0);_,_,B,_=space_cards(T,16,1);n=0
  for S,(l,A0) in sorted(A.items()):
   if l+max(v[0]for v in B.values())<9:continue
   for U,(d,B0) in sorted(B.items()):
    if l+d<9 or not compatible(S,U) or l+d-pairing(A0,B0)!=9:continue
    V,cs=seq_project(T,16,S,U)
    if multi(V,1)[1]:
     try_neighbors(V,14,(f,S,U));n+=1
     if n>=2:break
   if n>=2:break
 for f,l1,l2,d in [('s0',4,4096,6272),('s2',4,12,29006),('s3',4,4096,6272),('s4',4,4096,6272),('s5',4,4096,6272)]:
  T=load(f);U=check_cut(direct(T,T,16,16),32,l1|(l2<<16),d|(d<<16),154);try_neighbors(U,31,(f,l1,l2,d))
if __name__=='__main__':pilot_neutral()
