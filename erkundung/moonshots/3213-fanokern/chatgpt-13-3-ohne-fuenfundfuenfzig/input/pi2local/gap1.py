#!/usr/bin/env python3
from itertools import combinations
def t(p,x,n):return sum(x<<(i*n) for i in range(3) if p>>i&1)
def b(v):
 e={}
 for x in v:
  x=red(x,e)
  if x:e[x.bit_length()-1]=x
 return e
def red(x,e):
 for i in sorted(e,reverse=True):
  if x>>i&1:x^=e[i]
 return x
def reps(S):
 n=len(S)
 E=b([t(p,1<<i,n) for i,p in enumerate(S)]+[t(p,(1<<n)-1,n) for p in (1,2,4)])
 Q={}
 for p in range(1,8):
  for x in range(1,1<<n):
   q=red(t(p,x,n),E)
   if q:Q[q]=Q.get(q,0)|(1<<(p-1))
 return Q
if __name__=='__main__':
 U=set()
 for n in range(3,8):
  ms=0
  for S in combinations(range(1,8),n):
   Q=reps(S); big=sorted(z for z,s in Q.items() if s.bit_count()==3)
   ms=max(ms,len(big))
   for a,c in combinations(big,2):
    k=(Q[a],Q[c],Q.get(a^c,0))
    U.add(k)
  print('Traeger',n,'Dreipunktklassen max',ms)
 print('Gekoppelt',len(U),'Belegungen (Punktmengen)',sorted(U))
 assert U and all(c.bit_count()==2 for _,_,c in U)
 S=(1,2,3);n=3
 E=b([t(p,1<<i,n) for i,p in enumerate(S)]+[t(p,7,n) for p in (1,2,4)])
 QR=b([7]);Q=reps(S)
 for q,m in Q.items():
  if m.bit_count()!=3:continue
  assert m==7
  T={p:{red(x,QR) for x in range(1,8) if red(t(p,x,n),E)==q} for p in S}
  assert all(T[a]&T[c] for a,c in combinations(S,2))
  print('Kollineare Vertreter',[(p,sorted(T[p])) for p in S])


