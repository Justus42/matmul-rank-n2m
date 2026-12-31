#!/usr/bin/env python3
"""Alternating block forms from Brent; exact low-rank classification."""
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from night import *
def splitcod(v,s):return [v>>(s*i)&((1<<s)-1)for i in range(3)]
def altcols(ops,x,w):
 a,b,c=(lin(M,x)for M in ops)
 return [ten(2,a,w)^ten(4,b,w),ten(1,a,w)^ten(4,c,w),ten(1,b,w)^ten(2,c,w)]
def altmap(ops,d,w):
 cols=[z for x in [1<<i for i in range(d)]for z in altcols(ops,x,w)]
 return basis(cols)
def altcheck(ops,d,w):
 Q=altmap(ops,d,w);r=len(Q)
 assert r!=1
 if r==2:
  vv=basis(v for z in Q for v in splitcod(z,w));assert len(vv)==1
  vv0=vv[0]; normals=[]
  for i in range(d):
   z=[sum((v!=0)<<j for j,v in enumerate(splitcod(q,w)))for q in altcols(ops,1<<i,w)]
   normals+=basis(z)
  assert rank(normals)==2
 return r
def brent_alt(T,m):
 out=[]
 for c in (1,2,3):
  info,E,D,K=data(T,m,c);B=[bp(T[j][1],m,c)for j in E];X=[av(T[j][0],c)for j in E];C=[T[j][2]for j in E]
  ops=[]
  for a,b in itertools.combinations(range(3),2):
   ops.append([lin(C,sum(((x>>a&1)*(x>>b&1)*(v>>k&1))<<n for n,(x,v)in enumerate(zip(X,B))))for k in range(m)])
  Q=altmap(ops,m,3*m);h=altcheck(ops,m,3*m)
  W=basis(trans(C,3*m));M,H,_=parts(W,X,3)
  a_c=rank(W+M)-len(W)
  L,_,_=parts(D,X,3);weighted=[ten(x,v,3*m)for x,v in zip(X,C)];Q0=basis([lin(weighted,k) for k in L])
  assert rank(Q+Q0)==len(Q)==len(Q0)==h
  sigma=len(K)-len(L);eps=len(L)-len(D);delta=sigma+eps
  assert h<=2*eps and h<=a_c<=h+sigma<=2*eps+sigma
  if delta==1:
   if not eps:assert h==0 and a_c<=1
   else:assert sigma==0 and a_c in (0,2)
  out.append((delta,eps,sigma,h,a_c))
 return tuple(out)
def main():
 h=Counter()
 # all 3×3 alternating block maps X=F2^2,V=F2^2, 12 bits.
 for f in range(1<<12):
  ops=[[f>>(4*j+2*i)&3 for i in range(2)]for j in range(3)]
  h[altcheck(ops,2,2)]+=1
 print('all alternating 2-by-2 block inputs',sorted(h.items()))
 rng=random.Random(3012)
 for i in range(1000):
  ops=[[rng.randrange(16)for i in range(5)]for j in range(3)]
  altcheck(ops,5,4)
 print('random 5-by-4 alternating block inputs',1000)
 for n in NAMES:
  T=load(n);brent(T,16);print(n,brent_alt(T,16))
 # A split into nonzero pair gives valid algorithms including positive small-slack cases.
 T=load('s0');m=16
 h=Counter();examples={}
 for trial in range(100):
  i=rng.randrange(len(T));a,b,w=T[i];a1=rng.randrange(1,64);a2=a^a1
  if not a2:continue
  S=T[:i]+[(a1,b,w),(a2,b,w)]+T[i+1:];brent(S,m)
  res=brent_alt(S,m)
  for z in res:h[z]+=1;examples[z]=(i,a,a1,a2)
 print('actual nonminimal A-split slack examples',sorted(h.items()))
 print('example splits',sorted(examples.items()))
if __name__=='__main__':main()
