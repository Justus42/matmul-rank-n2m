#!/usr/bin/env python3
from six import *
from itertools import combinations
def mixed_complete():
 for A in range(1,8):
  for B in range(1,8):
   if A==B:continue
   for a,b in product(cosets(A),cosets(B)):
    c=tuple(sorted(set(a)&set(b)))
    if c:yield A,(a,b,c),((0,),(1,),(0,1)),(A,B)
    else:yield A,(a,b,()),((0,),(1,),()),(A,B)

def run(n,patterns):
 C=Counter(); ex=None
 G=list(models(7))+(list(models(3)) if n==8 else []); mix=list(mixed_complete())
 for U,V in product(G+mix,G+mix):
  if U[0]!=1:continue # GL(A) transitive on first centre
  # First two classes are always the large classes. Third can be empty.
  L=[]
  for d in range(3):
   for p,q in product(U[1][d],V[1][d]):L.append((d,(0,p,q)))
  m=len(U[3])+len(V[3]);ctr=U[3]+V[3]
  I=( ((),)*3,U[2],tuple(tuple(i+len(U[3]) for i in o) for o in V[2]) )
  args=((0,U[0],V[0]),I,[0,0,len(U[3])],(0,len(U[3]),len(V[3])),m,ctr)
  for inds in combinations(range(len(L)),n):
   P=[L[i] for i in inds]
   size=Counter(d for d,p in P)
   a=(size[0],size[1],size[2])
   if min(a[:2])<3 or tuple(sorted(a)) not in patterns:continue
   y=[(d,0,p[1]) for d,p in P if p[1]==p[2]]
   D=decide(y,P,*args)
   if D is not None:
    C[D[0]]+=1
    if D[0]==0 and ex is None:ex=D
 print('Direkt',n,sorted(patterns),sorted(C.items()),ex)
 assert not C[0] and not C[1] and not C[2]
run(9,{(1,4,4),(2,3,4),(3,3,3)})
run(8,{(0,4,4),(1,3,4),(2,3,3)})
