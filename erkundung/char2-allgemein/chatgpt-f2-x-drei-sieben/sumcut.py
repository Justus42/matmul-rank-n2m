"""Normal restriction price and a small pure-group countermodel (not a tensor algorithm)."""
from core import *
from collections import defaultdict,Counter
import random
def rref(B):
 B=list(basis(B))
 for i,x in enumerate(B):
  p=x.bit_length()-1
  for j in range(i):
   if B[j]>>p&1:B[j]^=x
 return tuple(B)
def check(Bs,X,K,tab=False):
 E=3*X;BE=basis(x for b in Bs for x in b)
 AK=tuple(tensor(p,x,X)for p in (1,2,4)for x in K)
 a=len(inter(BE,AK,E));f=sum(len(inter(b,AK,E))for b in Bs)
 W=[]
 for n in range(1,8):
  W.append(basis(reduce(xor,((x>>(X*i))&((1<<X)-1)for i in range(3)if n>>i&1),0)for x in BE))
 Z=[null(w,X)for w in W]
 rr=rank(tensor(n,sum(dot(z,k)<<j for j,k in enumerate(K)),len(K))for n,zn in enumerate(Z,1)for z in zn)
 assert a<=3*len(K)-rr
 return a,f,Z,rr
def smallcuts(Bs,X):
 # For f_B(T), generate every support span of <=3 of the actual nonzero
 # tensors. This suffices: for every T shrink it to span of supports contained.
 sup=[]
 for B in Bs:
  sup.append([rref(((x>>(i*X))&((1<<X)-1)for i in range(3)))for x in span(B)if x])
 uniq=set(x for b in sup for x in b if len(x)<=3)
 todo=[()];Q={()}
 for S in todo:
  # Calculate exact per-color dimension, and check S1--S3.
  j=len(S)
  if j:
   vals=[sum(all(not rem(v,S)for v in T)for T in arr)+1 for arr in sup]
   f=sum(v.bit_length()-1 for v in vals)
   assert all(v&(v-1)==0 for v in vals)
   if f>2*j-1:return False,(S,f,len(Q))
  if j==3:continue
  for T in uniq:
   U=rref((*S,*T))
   if len(U)<=3 and U not in Q:Q.add(U);todo.append(U)
 return True,(len(Q),Counter(map(len,Q)))
def search():
 rng=random.Random(1371);X=7;K=(1<<6,);h=2
 C=[(p,mu,e,tensor(p,tensor(p,mu,h)|(K[0]if e else 0),X))for p in range(1,8)for mu in range(1,1<<h)for e in (0,1)]
 cnt=Counter()
 for attempt in range(20000):
  # choose 13 pure directions with no physical dependencies
  sample=rng.sample(C,13);cl=[rng.randrange(3)for _ in sample]
  Bs=tuple(basis(t[3]for t,c in zip(sample,cl)if c==j)for j in range(3))
  if rank(x for b in Bs for x in b)!=13:continue
  a,f,Z,rr=check(Bs,X,K)
  if a<2 or f or sum(map(len,Z))>6:continue
  # all W_n span X, for a strongest T_hat toy.
  if any(Z):continue
  cnt['normal']+=1
  ok,test=smallcuts(Bs,X)
  if not ok:continue
  print('TOY',attempt,'groups',[(p,mu,e,c)for (p,mu,e,_),c in zip(sample,cl)],'sizes',list(map(len,Bs)),'a,f,DN,normal rank',a,f,sum(map(len,Z)),rr,'cuts<=3',test,'attempts',cnt);return
 print('NO toy',cnt)
def real79():
 m,terms=load('pappus79.json');V=basis(path(*t,m)for t in terms);E=3*m
 Bs=[tuple(x>>(E*c)for x in inter(V,tuple(1<<(E*c+i)for i in range(E)),3*E))for c in range(3)]
 H=aligned(m,terms);K=null([sum(dot(e>>(a*m),1<<j)<<j for j in range(m))for a in range(3)for e in H],m)
 a,f,Z,rr=check(Bs,m,K)
 print('79er exact summenschnitt',m,'B',list(map(len,Bs)),'K',K,'a,f_B',a,f,'normal ranks',list(map(len,Z)),'r_normal',rr)
 assert a==1 and f==0
if __name__=='__main__':real79();search()
