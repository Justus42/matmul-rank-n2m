#!/usr/bin/env python3
from itertools import product, permutations
from collections import Counter
# F_128, irreducible z^7+z+1; degree > every possible minor degree (<=6).
def mul(a,b):
 r=0
 while b:
  if b&1:r^=a
  a<<=1
  if a&128:a^=131
  b>>=1
 return r
M=[[mul(a,b) for b in range(128)] for a in range(128)]
Inv=[0]+[M[a].index(1) for a in range(1,128)]
def rank(Q):
 P={}
 for a in Q:
  a=list(a)
  for i,t in enumerate(a):
   if t:
    if i in P:a=[b^M[t][c] for b,c in zip(a,P[i])]
    else:
     P[i]=(tuple(M[Inv[t]][b] for b in a));break
 return len(P)
def cosets(T):return [(p,p^T) for p in range(1,8) if p<(p^T)]
def models(s):
 if not s:
  yield (0, ((),)*3, ((),)*3, ())
  return
 for c in range(1,8):
  C=cosets(c)
  if s!=7:
   for a in C:
    S=[a if s&(1<<i) else () for i in range(3)]
    yield c,tuple(S),tuple((0,) if s&(1<<i) else () for i in range(3)),(c,)
  else:
   for a in C:yield c,(a,)*3,((0,), (1,), (0,1)),(c,c)
   for a in permutations(C):yield c,a,((0,),)*3,(c,)
def mixed():
 # d=0 and d=1 the two large classes; d=2 is allowed only one point.
 for A in range(1,8):
  for B in range(1,8):
   if A==B:continue
   for a,b in product(cosets(A),cosets(B)):
    c=tuple(sorted(set(a)&set(b)))
    if c:yield A,(a,b,c),((0,),(1,),(0,1)),(A,B)
def gain(vals):
 U={0}
 for x in vals:U|={y^x for y in U}
 return len(U).bit_length()-1
def dot(a,b):return (a&b).bit_count()%2
def check(Qs,S):
 T,lists,vars,ct=zip(*Qs)
 sz=tuple(map(len,ct))
 ns=[0,sz[0],sz[0]+sz[1]]
 m=sum(sz)
 if m==0:return
 idx=[tuple(tuple(i+off for i in I) for I in z) for z,off in zip(vars,ns)]
 Y=[]
 pts=[]
 for d in range(3):
  I=[c for c in range(3) if lists[c][d]]
  i,j=I[:2];k=3-i-j
  Z=[None]*3
  for a,b in product(lists[i][d],lists[j][d]):
   c=a^b
   if len(I)==3 and c not in lists[k][d]:return
   if not c:Y.append((d,k,a))
   Z[i],Z[j],Z[k]=a,b,c
   pts.append((d,tuple(Z)))
 return Y,pts,T,idx,ns,sz,m,sum(ct,())

def decide(Y,pts,T,idx,ns,sz,m,centres):
 if not(2<=len(Y)<=3) or sum(k==0 for d,k,a in Y)<2:return
 if len({(k,a) for d,k,a in Y})==1 and len(Y)==3:return # K6
 if len({d for d,k,a in Y})!=len(Y):return (4,) # shared right factor
 u=2-gain(d+1 for d,k,a in Y)
 R=set()
 W={(0,1):(1,2),(0,2):(3,2),(1,2):(3,1)}
 for d,p in pts:
  F=[f for f in range(1,8) if all(not dot(f,a) for a in p)]
  if not p[0]:pairs=[(1,2)]
  elif not p[1]:pairs=[(0,2)]
  elif not p[2]:pairs=[(0,1)]
  else:pairs=list(W)
  for f in F:
   for i,j in pairs:
    v=[0]*m
    for c,w in zip((i,j),W[i,j]):
     for b in idx[c][d]:
      if dot(f,centres[b]):v[b]^=w
    if any(v):R.add(tuple(v))
 r=rank(R)
 minwidth=(m+4)//2
 if m<minwidth or m-r+1+u<minwidth:return (3,)
 for t in range(1,8):
  I={i for i,x in enumerate(centres) if x==t}
  if r-rank([tuple(x for i,x in enumerate(v) if i not in I) for v in R])>1+u:return (1,)
 zeros=sum(r-rank([v[:i]+v[i+1:] for v in R]) for i in range(m))
 if u==0 and zeros>=2:return (2,)
 if u==1 and zeros>=4:return (2,)
 return (0,T,pts,Y,r,m,u)
def main():
 from itertools import combinations
 for omit in (0,1,2):
  S=(0,7,7)
  C=Counter(); ex=None
  G=list(models(7)); mixeds=list(mixed())
  Qs=list(product(list(models(0)),G,G))
  if omit==2:
   Qs.extend(product(list(models(0)),mixeds,G))
   Qs.extend(product(list(models(0)),G,mixeds))
  for Q in Qs:
   T=next(v[0] for v in Q if v[0])
   if T!=1:continue # transitive on the first nonzero centre
   data=check(Q,S)
   if data is None:continue
   Y,pts,*args=data
   for inds in combinations(range(len(pts)),12-omit):
    Z=[pts[i] for i in inds]
    y=[(d,p.index(0),next(x for x in p if x)) for d,p in Z if 0 in p]
    r=decide(y,Z,*args)
    if r is not None:
     C[r[0]]+=1
     if r[0]==0 and ex is None:ex=r
  print('Aktive',12-omit,'Histogramm',dict(sorted(C.items())),'Zeuge',ex)
if __name__=='__main__':main()


