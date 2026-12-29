from collections import defaultdict
from keilfilter import *
from pointdual import ytype,pairs,psi
def checksubset(w1,w2,c2,z,typ,Y,K):
 ys=[(*ytype(1,0),Y[0]&1,Y[0]>>1),(*ytype(2,c2),Y[1]&1,Y[1]>>1)]
 e=ecols(typ);d=4 if typ==0 else 3
 T=[]
 for p,q,t in K:
  opts=[(p,q,x,y,t)for x,y in product(range(2),repeat=2)if all((a^b)in (0,P)for a,b in zip((p if x else 0,q if y else 0,(p^q)if x^y else 0),tuple(reduce(xor,(v for j,Yi in enumerate(ys)if t>>j&1 for v in [tuple((path(*Yi,1)>>(3*c))&7 for c in range(3))[c]]),0)for c in range(3))))]
  assert len(opts)==1;T+=opts
 results=[]
 for s in range(5,len(K)+1):
  for ids in combinations(range(len(K)),s):
   if cap([K[i]for i in ids])<s:continue
   if state(typ,w1,w2,c2,z,[K[i]for i in ids])is None:continue
   for g in range(1,8):
    BB=basis(P<<(3*c)for c in range(3)if g>>c&1)
    pure=[v for c in range(3)if g>>c&1 for v in pairs(P,c,1)]
    if not all(not rem(path(*T[i][:4],1)^reduce(xor,(path(*y,1)for j,y in enumerate(ys)if T[i][-1]>>j&1),0),BB)for i in ids):continue
    V=pure+ys+[T[i][:4]for i in ids]
    R=basis(prodv(*v,1)for v in V)
    if any(rem(tau(a,1,1),R)for a in (1,2,4)):continue
    ff=defaultdict(list)
    for p,q,x,y in V:ff[p|(q<<3)].append(x|(y<<1))
    sQ=sum(rank(v)for v in ff.values());rQ=len(R)
    if sQ<2*rQ-4:continue
    results.append((s,g,tuple(K[i]for i in ids),sQ,rQ))
 return results
if __name__=='__main__':
 H=Counter();wit={}
 for typ in (0,1):
  d=4 if typ==0 else 3
  for a,b,c,f in product(normslots(1),normslots(1),normslots(2),normslots(2)):
   w1=a|(b<<3);w2=c|(f<<3)
   if not w1 or not w2 or rank(support(w1)+support(w2))!=2:continue
   for c2,z in product(range(2),range(1,1<<d)):
    R=masks_for(typ,w1,w2,c2,z)
    if R is None:continue
    Y,K=R;cap0=cap(K)
    if cap0<5 or state(typ,w1,w2,c2,z,K)is None:continue
    results=checksubset(w1,w2,c2,z,typ,Y,K)
    H[typ,c2,'masks']+=1
    if results:H[typ,c2,'pass']+=1
    for s,g,ks,sQ,rQ in results:
     H[typ,c2,s,g]+=1
     wit.setdefault((typ,c2,s,g),(w1,w2,z,Y,ks,sQ,rQ))
 print('subsets and scalar VP',sorted(H.items(),key=str))
 for k,v in sorted(wit.items()):print('STILL',k,v)
