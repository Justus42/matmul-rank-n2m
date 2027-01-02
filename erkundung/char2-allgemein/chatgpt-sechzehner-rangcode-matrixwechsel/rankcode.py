from test import *
from itertools import product,combinations
def code(T,m,transpose=False):
 # Use labels and swap B/C for C-side. Whole target slices indexed by opposite vector.
 if transpose:T=[(a,c,b)for a,b,c in T];n=3*m;out=2*m
 else:n=2*m;out=3*m
 def pr(a,b):return sum(b<<(n*j)for j in range(6)if a>>j&1)
 R=LB()
 for a,b,c in T:R.add(pr(a,b))
 if R.n!=len(T):return None
 U=[]
 for a in range(1,64):
  # coordinate function on quotient using Gaussian reduction in R
  N=basis(pr(a,b)for a,b,c in T) if not U else N
  W=fk([red(pr(a,1<<i),N)for i in range(n)])
  U.append(W)
 cols=[pr(a,b)for a,W in enumerate(U,1)for b in W]
 P=LB();selected=[]
 for i,x in enumerate(cols):
  if P.add(x):selected.append(i)
 assert P.n==len(T)
 K=fk(cols);d=len(K)
 assert d==len(cols)-len(T)
 tau=[0]*len(cols)
 for a,b,c in T:
  v=P.coord(pr(a,b));assert v is not None
  while v:
   j=(v&-v).bit_length()-1;v^=1<<j;tau[selected[j]]^=c
 rows=[sum(((v>>i)&1)<<j for j,v in enumerate(K))|(tau[i]<<d)for i in range(len(cols))]
 off=0;loc=[]
 for W in U:loc.append(rows[off:off+len(W)]);off+=len(W)
 return d,loc,U,cols,K,tau
def cosets(loc,d):
 mask=(1<<d)-1;out=[];free=0
 for a,rows in enumerate(loc,1):
  q=[x&mask for x in rows];K=fk(q)
  Z=basis(xor(rows[j]>>d for j in range(len(rows))if z>>j&1)for z in K)
  free+=len(rows)-rank(rows)
  B=LB();idx=[]
  for j,x in enumerate(q):
   if B.add(x):idx.append(j)
  for k in range(1,1<<d):
   c=B.coord(k)
   if c is None:continue
   v=xor(rows[idx[j]]>>d for j in range(len(idx))if c>>j&1)
   out.append((a,k,v,Z))
 return free,out
def valid(sel,d):
 # all local selected directions independent on K*; graph condition.
 by={}
 for a,k,v,Z in sel:by.setdefault(a,[]).append(k)
 if any(rank(K)!=len(K)for K in by.values()):return False
 # consistency of affine choices t_i under relations among their k_i.
 rel=fk([x[1]for x in sel]);n=max((x[2].bit_length()for x in sel),default=0)
 n=max(n,max((z.bit_length()for x in sel for z in x[3]),default=0))
 def pack(i,v):return sum(v<<(j*n)for j,h in enumerate(rel)if h>>i&1)
 return not red(xor(pack(i,x[2])for i,x in enumerate(sel)),basis(pack(i,z)for i,x in enumerate(sel)for z in x[3]))
def check(tag,transpose=False):
 m,T=load(tag);brent(T,m);res=code(T,m,transpose)
 if res is None:print(tag,"side",("C"if transpose else"B"),"old span already dependent");return
 d,loc,U,cols,K,tau=res;free=sum(len(R)-rank(R)for R in loc)
 print(tag,'side',('C'if transpose else'B'),'kernel',d,'intrinsic droppable',free,flush=True)
 if d>2:return
 e0,L=cosets(loc,d);assert e0==free
 t=d+1-e0
 if t<=0:print('compression from free directions',flush=True);return
 n=0
 for S in combinations(L,t):
  n+=1
  if valid(S,d):
   print('compression certificate',[(a,k)for a,k,v,Z in S],'examined',n,flush=True);return
 print('fixed-span irreducible; candidate tuples',n,flush=True)
if __name__=='__main__':
 for tag in ('s0.json','k4-actual.json','left1-positive.json','left2-positive.json','aug1.json','aug3.json','mixed-mult.json'):
  for tr in (False,True):check(tag,tr)
