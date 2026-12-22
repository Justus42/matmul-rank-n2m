# Singleton normal test for arbitrary coefficient combinations from polynomial H.
# Pure slot normalized to (1,2,3) on both sides. Enumerate *all* two raw normal maps.
from itertools import product
from collections import Counter

def basis(cols):
 p={}
 for x in cols:
  while x:
   k=x.bit_length()-1
   if k in p:x^=p[k]
   else:p[k]=x;break
 return sorted(p.values(),reverse=True)
def rk(xs):return len(basis(xs))
def t(p,x):return sum(x<<(3*i) for i in range(3) if p>>i&1)
def wedge(p,x):return sum((((p>>i & 1)*(x>>j & 1))^((p>>j & 1)*(x>>i & 1)))<<k for k,(i,j) in enumerate(((0,1),(0,2),(1,2))))
L=tuple((p,q,p^q) for p,q in product(range(1,8),repeat=2) if p!=q)
# In a normal pair for independent p,q, x is unique if it exists.
V={(p,q):{(wedge(p,v),wedge(q,v)):v for v in range(8)} for p,q,r in L}
assert all(len(a)==8 for a in V.values())

def red(c,x):return min(x,x^t((1,2,3)[c],(1,2,3)[c]))
# A label's packet vectors may be zero or lose rank locally; allow all possible cosets independently.
opts={(c,p,n):frozenset(red(c,t(p,x)) for x in range(4) if wedge(p,x)==n) for c in range(3) for p in range(1,8) for n in range(8)}
# Index values of each normal map as (0,n_i,n_j,n_i+n_j).
def cand(N0,N1,P,Q):
 oo=[]
 for c in range(3):
  n=N0 if c==0 else N1 if c==1 else tuple(a^b for a,b in zip(N0,N1))
  a,b=opts[c,P,n[1]],opts[c,Q,n[2]]
  if not a or not b:return None
  oo.append(({0},a,b,{x^y for x in a for y in b}))
 return oo

def go(N0,N1,P,Q,oo):
 ns={wedge(1,2)};ex=[]
 for p,q,r in L:
  nv=V[p,q]
  for l0,l1 in product(range(4),repeat=2):
   u=nv.get((N0[l0],N0[l1]));v=nv.get((N1[l0],N1[l1]))
   if u is None or v is None:continue
   x,y=p^u,q^v
   if x>=4 or y>=4:continue
   if red(0,t(p,x)) not in oo[0][l0] or red(1,t(q,y)) not in oo[1][l1] or red(2,t(r,x^y)) not in oo[2][l0^l1]:continue
   ns.add(wedge(p,q));ex.append((p,q,l0,l1,u,v,x,y))
 return rk(ns),ex

def main():
 cnt=Counter();examples={};surv=Counter();dep=Counter()
 for P,Q in product(range(1,8),repeat=2):
  ni=sorted(set(wedge(P,v) for v in range(8)));nj=sorted(set(wedge(Q,v) for v in range(8)))
  assert len(ni)==len(nj)==4
  maps=[(0,a,b,a^b) for a,b in product(ni,nj)]
  for N0,N1 in product(maps,repeat=2):
   oo=cand(N0,N1,P,Q)
   dd=rk([N0[1]|(N0[2]<<3),N1[1]|(N1[2]<<3)])<=1
   if oo is None:
    cnt['no packet']+=1
    if dd:dep['no packet']+=1
    continue
   r,ex=go(N0,N1,P,Q,oo);cnt[r]+=1
   if dd:dep[r]+=1;assert r<=2
   if r==3:
    k=(P==Q,rk([N0[1]|(N0[2]<<3),N1[1]|(N1[2]<<3)]),rk([N0[1],N1[1]]),rk([N0[2],N1[2]]),rk([N0[1],N0[2]]),rk([N1[1],N1[2]]),rk([N0[1]^N1[1],N0[2]^N1[2]]))
    surv[k]+=1
    if 'first' not in examples:examples['first']=(P,Q,N0,N1,ex)
 print('number of arbitrary local two-normal configurations:',sum(cnt.values()))
 print('counts:',sorted(cnt.items(),key=lambda x:str(x[0])))
 print('rank-three example:',examples.get('first'))
 print('surviving types:',sorted(surv.items()))
 print('dependent pair (including zero) counts:',sorted(dep.items(),key=lambda x:str(x[0])))
 assert sum(cnt.values())==49*256
if __name__=='__main__':main()
