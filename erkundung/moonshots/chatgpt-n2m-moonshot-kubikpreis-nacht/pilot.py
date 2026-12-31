#!/usr/bin/env python3
"""Binary zero-product saturation. Exact row spaces as Python bitsets."""
import os,sys,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from basics import *
from collections import Counter

def brent(T,m):
 target=0
 for i,j,k in itertools.product(range(3),range(2),range(m)):target^=1<<((2*i+j)*2*m*3*m+(j*m+k)*3*m+i*m+k)
 assert all(a and b and w for a,b,w in T) and literal_tensor(T,2*m,3*m)==target
def av(a,c):
 return sum(((a>>(2*i)&1)*(c&1) ^ (a>>(2*i+1)&1)*(c>>1&1))<<i for i in range(3))
def bp(b,m,c):
 return ((b>>m)&((1<<m)-1)) if c==1 else (b&((1<<m)-1)) if c==2 else ((b>>m)^(b&((1<<m)-1)))
def parts(W,labels,d):
 masks=[sum((x==a)<<j for j,x in enumerate(labels))for a in range(1,1<<d)]
 bits=[sum(((x>>i)&1)<<j for j,x in enumerate(labels))for i in range(d)]
 M=basis([f&x for f in W for x in bits])
 H=basis([f&x for f in W for x in masks])
 return M,H,masks
def data(T,m,c):
 labels=[av(a,c)for a,b,w in T]
 E=[j for j,x in enumerate(labels) if x];E0=[j for j,x in enumerate(labels) if not x]
 B=[T[j][1]for j in E];C=[T[j][2]for j in E]
 B1=[bp(b,m,c)for b in B]
 D=basis(trans(B1,m));u=len(D);x=[labels[j]for j in E]
 L,H,masks=parts(D,x,3)
 K=kernel(C);k=len(K);assert rank(C)==3*m and all(not lin(C,f)for f in L)
 CD=basis(trans(C,3*m));MC,HC,_=parts(CD,x,3)
 assert all(not ((f&g).bit_count()%2) for f in MC for g in D)
 t=len(HC)-len(CD)
 # independent rank-sum form of overlap of output groups
 assert t==sum(rank([C[j]for j in range(len(E))if mask>>j&1])for mask in masks)-3*m
 leak=basis([lin(C,h)for h in H])
 # output-group overlap after quotient by leakage, calculate directly.
 q=pivot(leak);ps=[basis([reduce(C[j],q)for j in range(len(E))if mask>>j&1])for mask in masks]
 tt=sum(map(len,ps))-rank([v for S in ps for v in S]);e=len(L)-u;s=k-u;ep=len(MC)-len(CD)
 assert 0<=e<=s and 0<=ep<=s and len(H)-u<=3*e and len(leak)<=2*e and tt<=s-e and t<=3*ep
 assert len(E0)>=3*(m-u)
 return dict(E=len(E),Yc=len(E0),d=u,K=k,eps=e,delta=s,overlap=t,leak=len(leak),rest=tt),E,D,K

def outer(T,m,u):
 labels=[sum(((a&sum(1<<(2*i+j)for i in range(3)if u>>i&1)).bit_count()%2)<<j for j in range(2))for a,b,w in T]
 E=[j for j,x in enumerate(labels)if x]
 B=[T[j][1] for j in E];C=[T[j][2]for j in E]
 U=kernel([(u>>i)&1 for i in range(3)])
 D=basis([sum(((lin([w>>(i*m)&((1<<m)-1)for i in range(3)],v)>>k)&1)<<j for j,w in enumerate(C))for v in U for k in range(m)])
 L,H,masks=parts(D,[labels[j]for j in E],2);K=kernel(B);assert rank(B)==2*m and all(not lin(B,f)for f in L)
 u0=len(D);e=len(L)-u0;s=len(K)-u0;t=sum(rank([B[j]for j in range(len(B))if x>>j&1])for x in masks)-rank(B)
 assert len(H)-u0<=2*e and t<=2*s
 return (len(E),u0,len(K),e,s,t)
def komega(T):
 return [j for j,(a,b,w) in enumerate(T)if len(set(av(a,c)for c in (1,2,3)))==3 and all(av(a,c)for c in (1,2,3))]
def actual(T,m,name,require_min=False):
 brent(T,m)
 a=[x for x,b,w in T];C=[w for x,b,w in T];O=komega(T)
 u=len(O)-rank([C[j]for j in O])
 independent=rank([ten(x,w,3*m)for x,b,w in T])==len(T)
 if require_min:assert independent
 Q=[data(T,m,c)for c in (1,2,3)]
 deltas=[z[0]['delta']for z in Q];overlaps=[z[0]['overlap']for z in Q]
 if independent:
  for c,d in itertools.permutations(range(3),2):assert u<=overlaps[c]+6*overlaps[d]
  assert u<=7*sum(deltas) and 3*u<=7*sum(overlaps)
  for c,d in itertools.combinations(range(3),2):
   E=set(Q[c][1])&set(Q[d][1]);h=len(E)-rank([C[j]for j in E])
   assert h<=min(overlaps[c]+7*overlaps[d],overlaps[d]+7*overlaps[c])
   if not(deltas[c] or deltas[d]):assert h==0
 print(name,'m,r,Omega,u,AC-independent',m,len(T),len(O),u,independent)
 print('inner (E,Yc,d,K,eps,delta,overlap,leak,rest)',[tuple(z[0].values())for z in Q])
 print('outer (E,d,K,eps,delta,overlap)',[outer(T,m,c)for c in range(1,8)])
 return u,Q,independent

def split_79():
 T=load('s0');m=16;O=komega(T);i=O[0];a,b,w=T[i]
 # The row spans of the zero-product B block, prior to splitting.
 Bsp=[]
 for c in (1,2,3):
  Bsp.append(pivot([bp(v,m,c)for x,v,z in T if av(x,c)]))
 rng=random.Random(3012)
 for _ in range(1000):
  b1=rng.randrange(1,1<<(2*m)); b2=b^b1
  if b2 and all(reduce(bp(b1,m,c),P) for c,P in zip((1,2,3),Bsp)):break
 else:raise AssertionError
 TT=T[:i]+[(a,b1,w),(a,b2,w)]+T[i+1:]
 u,Q,ind=actual(TT,m,'nonminimal split-80er')
 assert not ind and u==1 and all(z[0]['delta']==0 for z in Q)
 print('split counterprobe: index',i,'b',b,'b1',b1,'b2',b2)

def testspaces():
 # Exhaust all subspaces of dimension 7 in echelon parametrization:
 # choose pivots (lowest nonzero), other free coordinates to the right.
 n=7; labels=list(range(1,8));count=0;worst=Counter();tight=0
 for d in range(n+1):
  for P in itertools.combinations(range(n),d):
   free=[(i,j)for i,k in enumerate(P)for j in range(k+1,n)if j not in P]
   for bits in range(1<<len(free)):
    W=[1<<i for i in P]
    for k,(i,j)in enumerate(free):
     if bits>>k&1:W[i]|=1<<j
    M,H,_=parts(W,labels,3);e=len(M)-d
    assert len(H)-d<=3*e
    if len(H)-d==3*e:tight+=1
    count+=1;worst[(d,e)]=max(worst[(d,e)],len(H)-d)
 print('all subspaces F2^7',count,'tight',tight)
 W=[127];M,H,_=parts(W,labels,3);assert(len(M),len(H))==(3,7)
 print('sharp coupling example d,L,h',len(W),len(M),len(H))
 rng=random.Random(83);count=0
 for i in range(2000):
  n=rng.randrange(1,33);labels=[rng.randrange(1,8)for _ in range(n)]
  W=basis([rng.randrange(1<<n)for _ in range(rng.randrange(n+1))]);d=len(W)
  M,H,_=parts(W,labels,3);assert len(H)-d<=3*(len(M)-d)
  count+=1
 print('repeated-label random exact tests',count)

def rankp(rows,p):
 R={}
 for v in rows:
  v=list(v)
  for i in range(len(v)):
   if v[i]:
    if i in R:
     z=v[i];v=[(a-z*b)%p for a,b in zip(v,R[i])]
    else:
     z=pow(v[i],-1,p);R[i]=[a*z%p for a in v];break
 return len(R)
def q3test():
 p=3;s=3
 labels=[x for x in itertools.product(range(p),repeat=s) if next((a for a in x if a),0)==1]
 assert len(labels)==13
 def check(W,labels):
  n=len(labels)
  d=rankp(W,p)
  L=rankp([[(v[j]*labels[j][i])%p for j in range(n)]for v in W for i in range(s)],p)
  h=sum(rankp([[v[j] for j in range(n)if labels[j]==x]for v in W],p)for x in set(labels))
  assert h-d<=6*(L-d)
  return d,L,h
 assert check([[1]*13],labels)==(1,3,13)
 rng=random.Random(3012)
 for k in range(500):
  n=rng.randrange(1,23);X=[rng.choice(labels)for _ in range(n)]
  W=[[rng.randrange(p) for _ in range(n)]for _ in range(rng.randrange(n+1))]
  check(W,X)
 print('F3 sharp d,L,h = 1,3,13; exact random tests',500)
def main():
 testspaces()
 q3test()
 for fname in NAMES:
  T=load(fname);check_brent(T,16)
  u,Q,ind=actual(T,16,fname,True)
  assert u==0 and all(z[0]['delta']==0 for z in Q)
 actual([tuple(x)for x in json.load(open("coupled246.json"))[3]],32,"coupled 246er")
 split_79()
 print('all checks OK')
if __name__=='__main__':main()
