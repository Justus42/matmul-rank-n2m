from cut_opt import *
from collections import defaultdict
def opt(T,m,v):
 n,U,K,C,G=get(T,m,v);h=len(K);assert h==2
 D=[defaultdict(int)for s in range(4)];base=0
 for a,X in G.items():
  F=basis(xor(c for j,(k,c,b)in enumerate(X)if w>>j&1)for w in fk([k for k,c,b in X]))
  Kb=basis(k for k,c,b in X)
  base+=len(F)+len(Kb)
  for s in (1,2,3):
   u=coord([k for k,c,b in X],s)
   if u is None:continue
   c=xor(c0 for j,(k,c0,b)in enumerate(X)if u>>j&1)
   for t in range(1<<len(F)):D[s][c^xor(z for j,z in enumerate(F)if t>>j&1)]|=1<<(a-1)
 def score(x,y):
  a,b,c=D[1].get(x,0),D[2].get(y,0),D[3].get(x^y,0)
  return a.bit_count()+b.bit_count()+c.bit_count()-(a&b&c).bit_count()
 W=(0,0);best=score(*W)
 for s,t in ((1,2),(1,3),(2,3)):
  for x in set(D[s])|{0}:
   for y in set(D[t])|{0}:
    a,b=(x,y)if s==1 and t==2 else (x,x^y)if s==1 else (x^y,x)
    q=score(a,b)
    if q>best:best=q;W=(a,b)
 U2=[(a,b,c^xor(W[j]for j,w in enumerate(K)if w>>i&1))for i,((a,b),c)in enumerate(zip(U,C))]
 brent(U2,n)
 cost=sum(rank(c for aa,b,c in U2 if aa==a)for a in range(1,64));assert cost==base-best
 return cost,W,base,best,U2
if __name__=='__main__':
 m,T=load('s0.json');best=json.load(open('line-cuts.json'));H=Counter()
 for i,(d,v) in enumerate(best):
  cost,W,base,b,U2=opt(T,m,v);H[cost,base,b]+=1
  if cost<75:print('FOUND',v,cost,W,flush=True);json.dump({'m':m-1,'terms':U2,'v':v,'W':W},open('74er-found.json','w'));break
 print(H)
