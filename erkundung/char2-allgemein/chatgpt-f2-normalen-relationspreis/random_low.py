import random
from itertools import combinations
from collections import Counter
import normal
from normal import rank,normal as norm,dot,cval
def red_basis(vs):
 B={}
 for v in vs:
  v=red(v,B)
  if v:B[v.bit_length()-1]=v
 return B
def red(v,B):
 for k,b in sorted(B.items(),reverse=True):
  if v>>k&1:v^=b
 return v
def ten(p,v,m):return sum(v<<(m*i) for i in range(3) if p>>i&1)
def check(t,K,C,S):
 k=len(t);m=2*k;B=red_basis(K)
 if len(B)!=5:return False
 vals=[[red(cval(i,c),B) for i in range(k)] for c in range(3)]
 if any(not x for vs in vals for x in vs):return False
 G=[];bs=[]
 for c in range(3):
  groups=[]
  for p in range(1,8):
   l=[v for i,v in enumerate(vals[c]) if (t[i]+(t[i][0]^t[i][1],))[c]==p]
   groups.append((p,list(red_basis(l).values())))
  bs.append([ten(p,v,m) for p,L in groups for v in L])
  G += [L for p,L in groups if L]
  if len(bs[-1])!=k-len(C[c]):return False
  if len(bs[-1])-rank(bs[-1])!=(1 if c==0 else 0):return False
 allb=sum(bs,[])
 if rank(allb)!=3*k-3:return False
 if rank(allb+[ten(q,vals[0][i],m) for i,(p,q) in enumerate(t)])!=4*k-3:return False
 for a,b in combinations(G,2):
  if rank(a+b)!=len(a)+len(b):return False
 for p,s in S:
  if not any(red(cval(i,0),B) for i in range(k) if s>>i&1):pass
 if sum(bool(red(sum(cval(i,0) for i in range(k) if s>>i&1),B)) for p,s in S)<6:return False
 return True
def run(N=100000):
 R=random.Random(4373);st=Counter();model=[]
 for it in range(N):
  t=[R.sample(range(1,8),2) for _ in range(9)]
  t=list(map(tuple,t));ns=[norm(*x) for x in t]
  if len({p for p,q in t})<6:continue
  if rank([ten(p,n,3) for (p,q),n in zip(t,ns)])!=8:continue
  st['flags']+=1
  if sum(rank(p for (p,q),nn in zip(t,ns) if nn==n) for n in range(1,8))!=9:continue
  st['rk9']+=1
  # all S, two local relations each covers all 3 normals. Choose words within one colour and point.
  words=[]
  for c in (1,2):
   for p in range(1,8):
    ms=[i for i in range(9) if (t[i]+(t[i][0]^t[i][1],))[c]==p]
    if len(set(ns[i] for i in ms))<3:continue
    for b in range(1<<len(ms)):
     ix=[i for j,i in enumerate(ms) if b>>j&1]
     if len({ns[i] for i in ix})==3:words.append((c,sum(1<<i for i in ix)))
  if len(words)<2:continue
  S=[(p,sum(1<<i for i,(pp,q) in enumerate(t) if pp==p)) for p in sorted({p for p,q in t})]
  ra=[sum(cval(i,0) for i,(p,q) in enumerate(t) if p>>j&1) for j in range(3)]
  for (c1,l1),(c2,l2) in combinations(words,2):
   C=[[],[],[]];C[c1].append(l1);C[c2].append(l2)
   # local capacity across same point
   if c1==c2:
    p1=(t[(l1&-l1).bit_length()-1]+(t[(l1&-l1).bit_length()-1][0]^t[(l1&-l1).bit_length()-1][1],))[c1]
    p2=(t[(l2&-l2).bit_length()-1]+(t[(l2&-l2).bit_length()-1][0]^t[(l2&-l2).bit_length()-1][1],))[c2]
    if p1==p2 and sum((p,q,p^q)[c1]==p1 for p,q in t)<4:continue
    if (l1^l2).bit_count()==1:continue
   K=ra+[sum(cval(i,c) for i in range(9) if l>>i&1) for c,l in [(c1,l1),(c2,l2)]]
   ds=normal.local(t,K)
   if sum(ds)!=3:continue
   st['r3']+=1
   if not check(t,K,C,S):continue
   st['ok']+=1;model.append((t,C,[s for p,s in S],ds))
   if len(model)>=10:break
  if len(model)>=10:break
 print(it,st)
 for t,C,S,ds in model:print('MODEL',t,C,S,ds)
if __name__=="__main__":run()
