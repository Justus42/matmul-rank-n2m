#!/usr/bin/env python3
from six import rank, dot
from purecut import checkcut
from itertools import product,combinations
from collections import Counter
import functools
AA=tuple(combinations(range(1,8),2));P=1
# A colour available in a transverse (2-product) class uses two points,
# because colour 0 is fixed at P.  In the nontransverse 4-product class
# any available direct colour uses both points as well.
def choices(s,d):
 return AA if s>>d&1 else ((),)

@functools.lru_cache(None)
def geom(A,B,L):
 if not L:
  if A!=B:return ()
  if not A:return (((),(0,0,0)),)
  return (((A[0]^A[1],),(1,1,0)),)
 T=L[0]^L[1];r=min(L[0],L[0]^T)
 W=sorted(set(A+B))
 # Extra common components can occur only if both small classes are nonzero.
 H=[S for S in range(1,8) if q(W[0],S) and all(q(P,S)==q(W[0],S) for P in W)] if A and B else []
 Z=[]
 for z in range(8):
  if q(z,T)!=z:continue
  w=z^r
  if (not B and w) or (w and any(q(p,T)!=w for p in B)):continue
  if (not A and z) or (z and any(q(p,T)!=z for p in A)):continue
  for J in range(1<<len(H)):
   centres=(T,)+tuple(H[i] for i in range(len(H)) if J>>i&1)
   mask=(1<<len(centres))-2
   reps=(int(bool(z))|mask,int(bool(w))|mask,1)
   if bool(reps[0])==bool(A) and bool(reps[1])==bool(B):Z.append((centres,reps))
 return tuple(Z)
def q(p,T):return min(p,p^T)
def trans(A,B):
 if not A and not B:return []
 if A and B and set(p^P for p in A)!=set(B):return []
 if A:return [(P,p,P^p) for p in A]
 return [(P,P^p,p) for p in B]
def ntrans(A,B,C):
 sets=(A,B,C);idx=[i for i in range(3) if sets[i]]
 if len(idx)<2:return []
 i,j,*k=idx;k=3-i-j
 out=[]
 for p,q in product(sets[i],sets[j]):
  r=p^q
  if sets[k] and r not in sets[k]:return []
  z=[0]*3;z[i],z[j],z[k]=p,q,r;out.append(tuple(z))
 return out

def compute():
 from count import modes
 from gap1 import b
 cases=set((s,a) for t,s,a,y in modes((7,8,8),(7,8,8),8,3) if t==(3,0,0))
 C=Counter();examples={}
 GL=[]
 for u in range(2,8):
  for v in range(2,8):
   if v not in (u,u^1):GL.append((0,1,u,u^1,v,v^1,u^v,u^v^1))
 assert len(GL)==24
 def canon(Z,G):
  K=tuple(sorted(Z))
  return [g for g in G if tuple(sorted((g[p],g[q],g[r]) for p,q,r in Z))==K] if all(K<=tuple(sorted((g[p],g[q],g[r]) for p,q,r in Z)) for g in G) else []
 for s,a in sorted(cases):
  assert a==(2,2,4)
  Tlists=[]
  for d in (0,1):
   Z=[]
   for U,V in product(choices(s[1],d),choices(s[2],d)):
    F=trans(U,V)
    if F:Z.append((U,V,F))
   Tlists.append(Z)
  for A,a,F in Tlists[0]:
   Stabil1=canon(F,GL)
   if not Stabil1:continue
   for B,b0,G in Tlists[1]:
    Stabil=canon(G,Stabil1)
    if not Stabil:continue
    for L,l,v0 in product(choices(s[1],2),choices(s[2],2),AA if s[0]&4 else ((),)):
     if v0 and P not in v0:continue
     Y=ntrans(v0,L,l)
     if len(Y)!=4 or not canon(Y,Stabil):continue
     cases3=(F,G,Y)
     rows=[(d,z) for d,Z in enumerate(cases3) for z in Z if 0 in z]
     if len(rows)>3:continue
     # K6: no left form in all three classes.
     if set(F)&set(G)&set(Y):continue
     u=2-len(b(d+1 for d,z in rows))
     # μ0=2.  Transverse cross image is in one right direction.
     # Add every even sum within a class and the collective odd sum.
     LV=[F[0][1]^F[1][1],G[0][1]^G[1][1],F[0][1]^G[0][1]]
     if len(b(LV))+sum(z[0]==0 for _,z in rows)<2:continue
     G1,G2=geom(A,B,L),geom(a,b0,l)
     if not G1 or not G2:continue
     for (K,r),(M,s2) in product(G1,G2):
      C0=((v0[0]^v0[1],) if v0 else ())
      ctr=C0+K+M; m=len(ctr);ex=bool(C0)
      X0=(1<<m,(1<<m)|ex,int(ex))
      X1=tuple(x<<int(ex) for x in r);X2=tuple(x<<(int(ex)+len(K)) for x in s2)
      X=(X0,X1,X2);E=[]
      W={(0,1):(1,2),(0,2):(3,2),(1,2):(3,1)}
      kill=False
      for d,Z in enumerate(cases3):
       # Y with a shared fixed right factor in an identical class.
       if sum(0 in z for z in Z)>1:kill=True;break
       J=[c for c in range(3) if X[c][d]]
       for z in Z:
        for f in range(1,8):
         if any(dot(f,p) for p in z):continue
         Ls={}
         for c in J:
          v=X[c][d]
          Ls[c]=[int(bool(v>>k&1) and dot(f,t)) for k,t in enumerate(ctr)]+[int(bool(v>>m&1) and bool(f>>i&1)) for i in range(3)]
         if len(J)==2 and 0 not in z:E+=Ls.values()
         else:
          assert len(J)==2+int(0 not in z)
          for c,e in combinations(J,2):
           i,j=W[c,e]
           E.append([i*x^j*y for x,y in zip(Ls[c],Ls[e])])
          if len(J)==3:E.append([x^y^z for x,y,z in zip(*Ls.values())])
      if kill:C[1]+=1;continue
      # Necessary width from m independent pure paths and both defects.
      # Images live in the space spanned by the m+3 scalar coefficients.
      k=rank(E)
      if m+3-k+1+u<(m+4)//2:C[2]+=1;continue
      # pure core alone has at least ceil((m+1)/2) right dimensions.
      kk=k-rank([rs[m:] for rs in E])
      if m-kk+1+u<(m+2)//2:C[3]+=1;continue
      z=checkcut(ctr,E,X,cases3,(int(ex)+len(K),m),ex,1+u)
      if z:C[3+z]+=1;continue
      C[0]+=1
      examples.setdefault(s,(F,G,Y,ctr,X,u,k,kk))
  print("Maske",s,"kumuliert",dict(sorted(C.items())),flush=True)
 print('788 direkt, transvers:',dict(sorted(C.items())))
 assert C and not C[0] and C[5]==54
 for s,x in sorted(examples.items()):print(s,x)
if __name__=='__main__':compute()

