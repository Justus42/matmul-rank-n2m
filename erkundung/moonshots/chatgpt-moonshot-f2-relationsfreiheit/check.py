#!/usr/bin/env python3
"""Exact certificate checker: standard library only. GF(2) vectors as ints."""
import itertools,json
from collections import Counter
from math import comb
from functools import lru_cache

NAMES=('s0','s2','s3','s4','s5')
def pivot(X):
 P={}
 for x in X:
  while x:
   i=x.bit_length()-1
   if i in P:x^=P[i]
   else:P[i]=x;break
 return P
def basis(X):return list(pivot(X).values())
def rank(X):return len(pivot(X))
def reduce(x,P):
 for j in sorted(P,reverse=True):
  if x>>j&1:x^=P[j]
 return x
def kernel(X):
 P={};K=[]
 for j,x in enumerate(X):
  y=1<<j
  while x:
   i=x.bit_length()-1
   if i in P:a,b=P[i];x^=a;y^=b
   else:P[i]=x,y;break
  if not x:K.append(y)
 return K
def lin(X,k):
 v=0
 while k:i=(k&-k).bit_length()-1;v^=X[i];k&=k-1
 return v
def coords(X,y):
 K=kernel(list(X)+[y])
 return next((k^1<<len(X)for k in K if k>>len(X)&1),None)
def ten(x,y,w):
 v=0
 while x:i=(x&-x).bit_length()-1;v^=y<<(i*w);x&=x-1
 return v
def span(B):
 X=[0]
 for b in B:X += [x^b for x in X]
 return X
def trans(X,h):
 R=[0]*h
 for j,x in enumerate(X):
  while x:i=(x&-x).bit_length()-1;R[i]|=1<<j;x&=x-1
 return R
def validspace(F):
 F=set(F);assert 0 in F and len(F)==1<<rank(F) and all(x in set(span(basis(F)))for x in F)
def spaces(dmax=5,n=6):
 S={0:{frozenset([0])}}
 for d in range(1,dmax+1):
  S[d]={frozenset(W|{x^v for x in W})for W in S[d-1]for v in range(1,1<<n)if v not in W}
 return S
def load(f):
 J=json.load(open(f+'.json'))
 def mask(x):return sum(int(v)<<i for i,v in enumerate(sum(x,[])))
 return [tuple(mask(t[k])for k in ('u','v','w'))for t in J]
def literal_tensor(T,b,c):
 v=0
 for a,x,y in T:v^=ten(a,ten(x,y,c),b*c)
 return v
def check_brent(T,m):
 assert len(T)==79*(m//16) and m%16==0 and all(a and x and y for a,x,y in T)
 for a in set(t[0]for t in T):
  R=[t for t in T if t[0]==a]
  assert all(rank([t[z]for t in R])==len(R)for z in [1,2])
 b,c=2*m,3*m;target=0
 for i,j,k in itertools.product(range(3),range(2),range(m)):target^=1<<((2*i+j)*b*c+(j*m+k)*c+i*m+k)
 assert literal_tensor(T,b,c)==target
@lru_cache(None)
def ext(k,s,a):
 D=list(itertools.combinations(range(k),s));E=list(itertools.combinations(range(k),s+1));I={t:i for i,t in enumerate(E)}
 return tuple(sum(1<<I[tuple(sorted(t+(j,)))]for j in range(k)if a>>j&1 and j not in t)for t in D)
def gauge(F,U):
 P=pivot(U);B=basis([reduce(a,P)for a in F])
 return len(B),{a:coords(B,reduce(a,P))for a in F}
def saturated(T,F,U,s,z,b,c,literal=False):
 # Construct row and column spaces of every term separately, not using optimizer.
 k,D=gauge(F,U);w,other=(b,c)if z==1 else(c,b)
 t0=[t for t in T if t[0]not in U];cap=comb(k-1,s)
 E={a:ext(k,s,D[a])for a in F};R={a:trans(E[a],comb(k,s+1))for a in F}
 X=[ten(x,t[z],w)for t in t0 for x in basis(E[t[0]])]
 Y=[ten(x,t[3-z],other)for t in t0 for x in basis(R[t[0]])]
 assert len(X)==len(Y)==cap*len(t0)
 P,Q=pivot(X),pivot(Y)
 assert len(P)==len(Q)==cap*len(t0)
 if literal:
  M=[0]*(comb(k,s)*other)
  for t in t0:
   for i,x in enumerate(E[t[0]]):
    y=ten(x,t[z],w)
    for j in range(other):
     if t[3-z]>>j&1:M[i*other+j]^=y
  assert rank(M)==cap*len(t0)
  assert all(reduce(x,P)==0 for x in M)
  assert all(reduce(x,Q)==0 for x in trans(M,comb(k,s+1)*w))
 return E,R,P,Q
def cert(T,F,certdata,b,c,literal=False,allowk=0,returnpins=False):
 # Balance certificate: all listed quotient costs <= D, weighted saturated ranks = D*n.
 F=set(F);A=sorted(F-{0});rows,D=certdata;assert D>0
 total=0;charge={a:0 for a in A}
 for L,w,tests in rows:
  U=set(L);validspace(U)
  assert U<=F and U!=F and isinstance(w,int)and w>0 and tests
  total+=w*sum(t[0]not in U for t in T)
  for a in A:charge[a]+=w*(a not in U)
 assert total==D*len(T) and max(charge.values())<=D
 B={a:{1:[1<<i for i in range(b)],2:[1<<i for i in range(c)]}for a in A}
 for a in A:
  if charge[a]<D:B[a]={1:[],2:[]}
 for k,(L,w,tests) in enumerate(rows):
  U=set(L)
  for s,z in tests:
   E,R,P,Q=saturated(T,F,U,s,z,b,c,literal and k==0)
   for a in A:
    if a in U:continue
    for ax,G,H in ((z,E[a],P),(3-z,R[a],Q)):
     width=b if ax==1 else c
     for x in basis(G):
      old=B[a][ax];B[a][ax]=[lin(old,k)for k in kernel([reduce(ten(x,y,width),H)for y in old])]
 # Check old factors survived; necessary for correct orientation and pins.
 assert all(reduce(t[z],pivot(B[t[0]][z]))==0 for t in T for z in [1,2])
 if returnpins:return B
 # If one side is unrestrained or dimensions small, avoid huge expansion where possible.
 live=[a for a in A if B[a][1]and B[a][2]]
 num=sum(len(B[a][1])*len(B[a][2])for a in live)
 if rank([ten(a,x,b)for a in live for x in B[a][1]])==sum(len(B[a][1])for a in live):return (num,num,0,1)
 if rank([ten(a,x,c)for a in live for x in B[a][2]])==sum(len(B[a][2])for a in live):return (num,num,0,1)
 keys=[(a,i,j)for a in live for i in range(len(B[a][1]))for j in range(len(B[a][2]))]
 V=[ten(a,ten(B[a][1][i],B[a][2][j],c),b*c)for a,i,j in keys];assert len(V)==num
 K=kernel(V)
 if not K:return(num,num,0,1)
 if len(K)>allowk:return(num,num-len(K),len(K),None)
 # exact finite remainder: every allowed tuple of slice matrices is base + kernel.
 lookup={key:i for i,key in enumerate(keys)};q=0
 for a,x,y in T:
  X,Y=coords(B[a][1],x),coords(B[a][2],y);assert X is not None and Y is not None
  for i in range(len(B[a][1])):
   if X>>i&1:
    for j in range(len(B[a][2])):
     if Y>>j&1:q^=1<<lookup[a,i,j]
 assert lin(V,q)==literal_tensor(T,b,c)
 hist=Counter()
 for h in span(K):
  x=q^h;M={a:[0]*len(B[a][1])for a in live}
  while x:j=(x&-x).bit_length()-1;x&=x-1;a,i,k=keys[j];M[a][i]^=1<<k
  hist[sum(rank(R)for R in M.values())]+=1
 return num,num-len(K),len(K),tuple(sorted(hist.items()))
def easy(T,F,b,c,axes=(1,2)):
 n=len(T)
 for z in axes:
  width=b if z==1 else c
  if rank([t[3-z]for t in T])!=n:continue
  V=[ten(t[0],t[z],width)for t in T]
  if rank(V)!=n:continue
  # all candidate pure vectors lie in P; check exact total pure dimensions.
  dims=[]
  for a in F-{0}:
   j=(a&-a).bit_length()-1
   def quot(x):
    y=(x>>(j*width))&((1<<width)-1)
    return x^ten(a,y,width)
   dims.append(n-rank(quot(x)for x in V))
  if sum(dims)==n:return z
 return None
def rigid(result,n):
 return result[2]==0 or (result[3] is not None and sum(c for r,c in result[3]if r<=n)==1)
def inter(X,Y):
 P=pivot(Y);return [lin(X,k)for k in kernel([reduce(x,P)for x in X])]
def old_fallback(T,F,b,c):
 n=len(T);z=1 if rank([t[2]for t in T])>=rank([t[1]for t in T]) else 2
 w,h=(b,c)if z==1 else(c,b)
 V=[ten(t[0],t[z],w)for t in T];assert rank(V)==n
 W=basis([lin(V,sum(1<<j for j,t in enumerate(T)if t[3-z]>>i&1))for i in range(h)])
 e=n-len(W);assert e in (1,2)
 def comp(P,a):
  j=(a&-a).bit_length()-1
  return [lin(P,k)for k in kernel([v^ten(a,(v>>(j*w))&((1<<w)-1),w)for v in P])]
 r0=rank([v for a in F-{0}for v in comp(W,a)])
 need=n-r0;D=pivot(W);Q={a:basis([reduce(ten(a,1<<i,w),D)for i in range(w)])for a in sorted(F-{0})}
 orig=basis([reduce(v,D)for v in V]);assert len(orig)==e
 def key(P):return tuple(sorted(span(P)[1:]))
 O=key(orig);cand=set()
 if e==1:
  for A in itertools.combinations(sorted(Q),need):
   X=Q[A[0]]
   for a in A[1:]:
    X=inter(X,Q[a])
    if not X:break
   assert len(X)<=16
   for v in span(X)[1:]:cand.add((v,))
 else:
  M={};P={a:pivot(R)for a,R in Q.items()}
  for a,b0 in itertools.combinations(sorted(Q),2):
   X=inter(Q[a],Q[b0]);assert len(X)<=16
   for x in span(X)[1:]:M[x]=M.get(x,0)|(1<<a)|(1<<b0)
  mx=max(v.bit_count()for v in M.values());assert need>=7 and mx+2<need
  # A candidate plane must have one >=3 point and another >=2:
  # if all <=2 capacity<=6; if only one >=2 capacity<=mx+2.
  for x,A in M.items():
   if A.bit_count()<3:continue
   for y,B in M.items():
    if x==y:continue
    D0=x^y;C=M.get(D0,0)
    if A.bit_count()+B.bit_count()+(C.bit_count()if C else 1)<need:continue
    if not C:C=sum(1<<j for j,R in P.items()if reduce(D0,R)==0)
    if A.bit_count()+B.bit_count()+C.bit_count()-(A&B&C).bit_count()>=need:cand.add(tuple(sorted((x,y,D0))))
 assert O in cand
 good=[]
 for L in sorted(cand):
  X=W+list(L[:e])
  if rank([v for a in F-{0}for v in comp(X,a)])==n:good.append(L)
 assert good==[O]
 assert sum(len(comp(V,a))for a in F-{0})==n
 return e,len(cand)

def main():
 S=spaces(4)
 assert [len(S[d])for d in range(1,5)]==[63,651,1395,651]
 F5={frozenset(a for a in range(64)if (a&b).bit_count()%2==0)for b in range(1,64)}
 assert len(F5)==63 and all(len(F)==32 for F in F5)
 S[5]=F5
 C=json.load(open('certsmall.json'));C.update(json.load(open('cert5w.json')))
 CC=json.load(open('certcommon.json'));CC.update(json.load(open('certcommon5.json')))
 for f in NAMES:
  T=load(f);check_brent(T,16);ref=f if f=='s2'else 's0'
  print('input',f,'Brent 9216 exact',flush=True)
  for d in [2,3,4,5]:
   cnt=Counter();rests=[]
   for F in sorted(S[d],key=lambda x:tuple(sorted(x))):
    U=[t for t in T if t[0]in F];n=len(U)
    e=easy(U,F,32,48)
    if e:cnt['one full flatten']+=1;continue
    k=ref+':'+','.join(map(str,sorted(F)))
    ukey=','.join(map(str,sorted(F)))
    if ukey in CC or k in C:
     R=cert(U,F,CC[ukey] if ukey in CC else C[k],32,48,literal=(cnt['balanced']==0),allowk=10)
     if rigid(R,n):
      cnt['balanced' if R[2]==0 else 'balanced+small kernel']+=1
      if R[2]:print(' small kernel',f,d,tuple(sorted(F)),n,R,flush=True)
      continue
     print('failed certificate',f,d,tuple(sorted(F)),R,flush=True)
    if d<=4:
     z,cc=old_fallback(U,F,32,48);cnt['old defect '+str(z)]+=1
    else:
     cnt['not certified']+=1;normal=next(a for a in range(1,64)if all((a&b).bit_count()%2==0 for b in F));rests.append((normal,n))
   assert sum(cnt.values())==len(S[d])
   if d<=4:assert not rests
   print(' dimension',d,sorted(cnt.items()),flush=True)
   if rests:print(' open 5D',rests,flush=True)

def probes():
 # Deliberately mutable minimal tensor: basis changes with common b.
 F={0,1,2,3};T=[(1,1,1),(2,1,2)];D=[[[[0],1,[[0,1]]]],1]
 # The rank 2 flatten here is on C, not B: z=1. Exact rank lower bound but nonzero redistribution kernel.
 R=cert(T,F,D,1,2,literal=True,allowk=4)
 alt=[(3,1,1),(2,1,3)]
 assert literal_tensor(T,1,2)==literal_tensor(alt,1,2)
 assert not rigid(R,len(T))
 print('counterprobe rank-tight but mutable',R)
 # Invalid dual underweight: delete half the certificate cost.
 try:cert(T,F,[D[0],2],1,2)
 except AssertionError:print('counterprobe invalid balance rejected')
 else:raise AssertionError
 try:cert(T,F,[[[[0],1,[[0,2]]]],1],1,2)
 except AssertionError:print('counterprobe unsaturated opposite flatten rejected')
 else:raise AssertionError
 # Corrupted Brent product.
 T=load('s0');a,b,c=T[0];T[0]=(a,b,c^1)
 try:check_brent(T,16)
 except AssertionError:print('counterprobe corrupted Brent rejected')
 else:raise AssertionError
if __name__=='__main__':probes();main()
