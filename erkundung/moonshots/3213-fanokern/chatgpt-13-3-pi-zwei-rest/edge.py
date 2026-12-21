#!/usr/bin/env python3
from count import modes
import json
from collections import defaultdict
def norm(t,s,a,g):
    # Reindex classes so the transverse two-mask is 3, with class 3 fixed.
    # Also quotient the reflection swapping the two transverse classes.
    from itertools import permutations
    def bit(m,p):return sum(((m>>i)&1)<<p[i] for i in range(3))
    L=[]
    for p in permutations(range(3)):
      z=tuple(bit(m,p) for m in t)
      if z[0]!=3:continue
      A=[0]*3
      for i,j in enumerate(p):A[j]=a[i]
      L.append((tuple(bit(m,p) for m in s),tuple(A),g))
    return min(L)
def main():
 P=defaultdict(set)
 for l in open('input.jsonl'):
  k,j,r,e,b,V=json.loads(l)
  if k>8:continue
  for w,F in V:
   for B,W in F:
    P[k].add((tuple(sorted(zip(B,W))),bool(any(e))))
 out={}
 for k in range(9):
  out[k]=set()
  for sig,e in P[k]:
   B,W=zip(*sig)
   if next(modes(B,W,18-k,0 if e else 3),None) is not None:out[k].add(sig)
  print(k,sorted(out[k]))
 assert not any(out[k] for k in range(6))
 assert out[6]=={((7,7),(8,8),(8,8))}
 assert out[7]=={((7,7),(8,8),(8,8)),((6,6),(8,8),(9,8))}
 prob={((5,5),(7,7),(11,9)),((6,6),(8,8),(9,8)),((7,7),(7,7),(9,8)),((7,7),(8,7),(8,8)),((7,7),(8,8),(8,8))}
 assert out[8]==prob
 T=(7,8,8)
 for n in (10,11,12):
  L=list(modes(T,T,n,3))
  assert L and all(t==(0,0,0) and s==(0,7,7) and g==(2,0,0) for t,s,a,g in L)
  print('Direkter Rand',n,len(L))
 for n in (10,11):
  L=sorted(set(norm(t,s,a,g) for t,s,a,g in modes((6,8,9),(6,8,8),n,3)))
  assert L and all(s[0]==3 and g==(1,0,1) and a[2]>=5 for s,a,g in L)
  print('Luecke eins',n,L)
 for B,W,n,expected in [
    ((6,7,10),(6,7,9),8,{((7,0,0),(7,0,7),(0,2,0))}),
    ((5,7,11),(5,7,9),10,{((7,0,0),(7,0,7),(0,2,0))})]:
    L=list(modes(B,W,n,3))
    assert {(t,s,g) for t,s,a,g in L}==expected
    print(B,W,len(L),sorted((t,s,a,g) for t,s,a,g in L))
 L=list(modes((7,7,9),(7,7,8),10,3))
 for t,s,a,g in L:
    i=next(i for i in range(2) if t[i]);j=1-i
    d=next(i for i in range(3) if not(s[j]>>i&1))
    assert s[i]==7 and s[j]==t[i] and a[d]==6 and g[j]==2 and g[2]==1
 print('7,7,9 - Moden',len(L))
 L=list(modes((7,8,8),(7,7,8),10,3))
 for t,s,a,g in L:
    assert t[1] in (3,5,6) and s[1]==7 and s[0] in (0,t[1])
    d=next(i for i in range(3) if not(t[1]>>i&1))
    assert s[2]>>d&1 and a[d]==6 and g[0]==2
 print('7,8,8 Breite 7,7,8 - Moden',len(L))
if __name__=='__main__':main()
