from common import *
import random

def stat(T,m):
 brent(T,m);assert rank(sum(bb<<(2*m*j)for j in range(6)if a>>j&1)for a,bb,cc in T)==len(T)
 O,Pi,Y,I,D,L,*_=data(T,m);b=len(L);o=len(O)
 H0=basis(sum(D,[]));K=[red(ten(row[0][0],row[1][1],m),H0)for row in O];c=b-rank(xor(K[j]for j in range(o)if l>>j&1)for l in L)
 ea=o-rank(Pi[j]for j in I)-b
 W=[(l,i)for i in range(3)for l in L];ww=[[sum(1<<j for j,row in enumerate(O)if row[c][0]>>i&1)&l for l,i in W]for c in range(2)]
 raw=rank(xor(Pi[I[j]]for j in range(o)if ww[0][i]>>j&1)|(xor(Pi[I[j]]for j in range(o)if ww[1][i]>>j&1)<<(9*m))for i in range(3*b))
 rk=rank(ww[0][i]|(ww[1][i]<<o)for i in range(3*b))
 assert rk>=3*b-c and raw>=2*b-2*c-2*ea
 return b,c,ea,rk,raw

def make(m,A):
 def prod(a,b):return sum(b<<(2*m*j)for j in range(6)if a>>j&1)
 C=[];Q=[];D=[]
 for a,b in A:
  x=prod(a,b)
  if red(x,D):D=basis(D+[x]);Q.append((a,b));C.append(x)
 W=[coord(C,sum(1<<((2*i+j)*2*m+m*j+k)for j in range(2)))for i in range(3)for k in range(m)]
 assert all(x is not None for x in W)
 return [(a,b,sum(((v>>j)&1)<<i for i,v in enumerate(W)))for j,(a,b)in enumerate(Q)]
# one-normal universal circuit, explicit coefficient relations
fs=[fr for n,fr in FR if n==4];R=null([xor((1,2,3)[c]<<(2*i)for i,f in enumerate(fs)if f[c]==P)for P in range(1,4)for c in range(3)],12);X=[sum(((x>>j)&1)<<i for i,x in enumerate(R))for j in range(12)];m=len(R)
A=[(aform(p,1)^aform(q,2),X[2*i+1]|(X[2*i]<<m))for i,(p,q,z) in enumerate(fs)];A += [(1<<(2*i+c),1<<(c*m+j))for i,j,c in __import__('itertools').product(range(3),range(m),range(2))]
T=make(m,A);print('one-normal actual',m,len(T),stat(T,m));assert load('normal-circuit.json')==(m,[list(x)for x in T])
# random priority of products, full genuine independent procedures
R=random.Random(137);cnt=Counter();bad=None
for m in (1,2,3,4):
 for i in range(100):
  A=[(R.randrange(1,64),R.randrange(1,1<<(2*m)))for j in range(12*m+12)];A += [(1<<(2*i+c),1<<(c*m+j))for i,j,c in __import__('itertools').product(range(3),range(m),range(2))]
  T=make(m,A);b,c,ea,rk,raw=stat(T,m);cnt[(m,b,c,ea,raw<2*b)]+=1
  if raw<2*b and bad is None:bad=(m,T,b,c,ea,rk,raw)
print('random independent procedures',sum(cnt.values()),'positive b',sum(v for k,v in cnt.items()if k[1]),'raw<2b',sum(v for k,v in cnt.items()if k[-1]))
if bad:
 m,T,b,c,ea,rk,raw=bad;print('first raw<2b',m,len(T),b,c,ea,rk,raw);assert load('weight-counter.json')==(m,[list(x)for x in T])
else:print('no counterexample in sample')
