import json,itertools,sys
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]
# independent low pivot rank and direct closure
def rk(rows):
 B={}
 for x in rows:
  while x:
   m=x&-x
   if m in B:x^=B[m]
   else:B[m]=x;break
 return len(B)
def span(rows):
 S={0}
 for x in rows:S|={v^x for v in S}
 return S
def T(p,x,d):return sum(x<<(d*i)for i in range(3)if p>>i&1)
for kap in (9,10):
 ct={0:0,1:0}
 for m,P,d,nu,k,X,b,w,r,dc in map(json.loads,open(BASE/'ref'/f'relation{kap}.jsonl')):
  assert len(P)==kap and len(X)==2*kap;ct[k]+=1;n=3*d+k;G=[[]for _ in range(21)];g=[];cross=[];pair=[];D=[]
  for i,(p,q,s) in enumerate(P):
   x,y=X[2*i:2*i+2];assert p^q==s and x and y and x^y
   assert (x&((1<<(3*d))-1))==T(p,nu[i],d) and (y&((1<<(3*d))-1))==T(q,nu[i],d)
   z=0
   for c,(v,u)in enumerate(zip((p,q,s),(x,y,x^y))):
    j=c*7+v-1;G[j].append(u);z^=u<<(n*j)
   g.append(z);cross.append(T(q,x,n));pair.append(x|(y<<n))
  rr=[0]
  for v in g:rr += [x^v for x in rr]
  assert [j for j,x in enumerate(rr)if not x]==[0,(1<<m)-1]
  bd=tuple(sum(rk(v)for v in G[7*c:7*c+7])for c in range(3));wd=tuple(rk(x for v in G[7*c:7*c+7]for x in v)for c in range(3));assert tuple(b)==bd and tuple(w)==wd
  assert tuple(dc)==tuple(x-y for x,y in zip(bd,wd))==(0,0,0)
  assert rk(X)==r and sum(b)-r==kap-1 and rk(pair)==kap-1
  pure=[T(j%7+1,x,n)for j,Gj in enumerate(G)for x in Gj]
  assert rk(pure)==sum(b) and rk(pure+cross)==sum(b)+kap
  occupied=set()
  for j,V in enumerate(G):
   W=span(V)-{0};assert not (occupied&W);occupied|=W
   for x in V:
    p=j%7+1;c=j//7;v=x>>(d*((p&-p).bit_length()-1))&((1<<d)-1);z=(v if c!=1 else 0)|((v if c!=0 else 0)<<d);D.append(x|(z<<n))
  assert rk(D)==rk(X)
 print('independent relation',kap,'models',ct,'unique group relation, zero observed D defect, direct colors')
