#!/usr/bin/env python3
"""Frobenius closure of universal right-channel relations."""
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from night import *
def masks(A,c):
 return [sum((av(a,c)==x)<<j for j,a in enumerate(A)) for x in range(1,8)]
def embed(f,n,c):return f if c==1 else f<<n if c==2 else f^(f<<n)
def equations(A,Lambda):
 n=len(A)
 return basis([embed(f & z,n,c) for f in Lambda for c in (1,2,3)for z in masks(A,c)])
def close(A,Lambda):
 n=len(A);F=equations(A,Lambda);dims=[len(F)]
 while True:
  Q=pivot(F);new=[]
  for c in (1,2,3):
   K=kernel([reduce(embed(1<<j,n,c),Q)for j in range(n)])
   new += [embed(f & a,n,c) for f in K for a in masks(A,c)]
  F=basis(F+new);dims.append(len(F))
  if dims[-1]==dims[-2]:break
 return F,dims
def actual(T,m):
 O=komega(T);A=[T[j][0]for j in O];B=[T[j][1]for j in O];n=len(O)
 assert all(len(set(av(a,c)for c in (1,2,3)))==3 for a in A)
 Lambda=kernel(B);R1=[bp(b,m,1)for b in B];R2=[bp(b,m,2)for b in B]
 U,dims=close(A,Lambda)
 assert all(not lin(R1+R2,row)for row in U)
 # Right quotient remaining dims, and actual rank in all three colors.
 return n,len(Lambda),dims,2*n-len(U),rank(R1+R2)
def typfromseq(L,types):
 n=len(L)
 assert len(types)==n
 return [sum(((x>>i&1)<<2*i)|((y>>i&1)<<(2*i+1))for i in range(3))for x,y in L]
def randtest():
 Aall=komega([(a,1,1)for a in range(1,64)])
 # komega returns indices 0-based, actual labels +1
 Aall=[a+1 for a in Aall];assert len(Aall)==42
 rng=random.Random(3012)
 h=Counter();witness={}
 for _ in range(2000):
  n=rng.randrange(7,25);A=[rng.choice(Aall)for _ in range(n)]
  L=basis([rng.randrange(1,1<<n)for _ in range(2)])
  F,d=close(A,L)
  h[d[-1]-d[0]]+=1
  if d[-1]-d[0] not in witness:witness[d[-1]-d[0]]=(A,L,d)
 print('random 2-relation closure added ranks',sorted(h.items()))
 for k in sorted(witness):
  if k in (min(witness),max(witness)):print('witness',k,witness[k])
def main():
 for name in NAMES:
  T=load(name);brent(T,16);print(name,actual(T,16))
 randtest()
if __name__=='__main__':main()
