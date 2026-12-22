#!/usr/bin/env python3
from collections import Counter
from itertools import product
from functools import lru_cache
import json,sys
masks=(0,3,5,6,7)
rk={0:0,3:1,5:1,6:1,7:2}
opt={t:tuple(a for a in masks if a&t==t) for t in masks}
pts=(1,2,4)
def triples(n):
 for a in range(n+1):
  for b in range(n-a+1):yield a,b,n-a-b
def modes(B,W,n,ymx):
 mu=tuple(max(0,16+b-3*w) for b,w in zip(B,W))
 for t in product(masks,repeat=3):
  mini=tuple(max(0,m-3*rk[v]) for m,v in zip(mu,t))
  if sum(mini)>ymx:continue
  for s in product(*(opt[v] for v in t)):
   if s[0]|s[1]|s[2]!=7 or sum(map(rk.get,s))<3:continue
   ca=[];null=[];cy=[]; caps=[]
   for d in pts:
    cs=[i for i in range(3) if s[i]&d]
    cap={i:1 if t[i]&d else min(7,2+int(B[i]-W[i]==1)+2*int(B[i]-W[i]==2)+5*int(B[i]-W[i]>=3)) for i in cs}; caps.append(cap);v=sorted(cap.values())
    ca.append(v[0]*v[1] if len(v)>=2 else 0)
    null.append(3-sum(cs) if len(cs)==2 else -1)
    cy.append(min(ymx,v[0],1 if all(B[i]==W[i] for i in cs) else 7) if len(cs)==2 else 0)
   if sum(ca)<n:continue
   for a in triples(n):
    if any(v>x for v,x in zip(a,ca)) or sum(x>0 for x in a)<2:continue
    occ=sum(d for d,i in zip(pts,a) if i)
    fits=True
    for c in range(3):
     if B[c]-W[c]!=2:continue
     mins=[]
     for d,cap,N in zip(pts,caps,a):
      if N and c in cap and not(t[c]&d):
       p=min(v for i,v in cap.items() if i!=c)
       mins.append((N+p-1)//p)
     if sum(mins)>10:fits=False;break
    if not fits:continue
    req=[]
    for c in range(3):
     ads=sum(min(3,max(0,a[i]-1)) for i in range(3) if t[c]&pts[i])
     tg=int(occ==7 and t[c]!=0)
     rr=rk[t[c]] if occ==7 else (t[c]&occ).bit_count()
     req.append(max(0,mu[c]-min(3*rr,ads+tg)))
    if sum(req)>ymx:continue
    if all(req[c]<=sum(min(y,x) for u,y,x in zip(null,cy,a) if u==c) for c in range(3)):
      yield t,s,a,tuple(req)

@lru_cache(None)
def run(B,W,n,ymx):
 sig=tuple(sorted(zip(B,W)))
 # Each extra deletion below is proved in the report and audited by edge.py.
 if n>=11:return None
 if n>=8 and sig==((6,6),(7,7),(10,9)):return None
 if n>=10 and sig in (
     ((5,5),(7,7),(11,9)),((7,7),(7,7),(9,8)),
     ((7,7),(8,7),(8,8)),((7,7),(8,8),(8,8))):return None
 return next(modes(B,W,n,ymx),None)

def main():
 H=Counter();K=Counter(); out=open(sys.argv[2],'w')
 for l in open(sys.argv[1]):
  k,j,r,e,b,vs=json.loads(l)
  n=18-k;ymx=0 if any(e) else 3
  ex=[]
  for w,F in vs:
   data=[(B,W) for B,W in F if run(tuple(B),tuple(W),n,ymx) is not None]
   if data:ex.append((w,data))
  if ex:
   H[k,j]+=1;K[k]+=1
   print(json.dumps([k,j,r,e,b,ex],separators=(',',':')),file=out)
 print('Zeilen',sorted(H.items()))
 print('Summen',sorted(K.items()),sum(K.values()))
 out.close()
 print('Kleinste Belegung',next((json.loads(x)[:5] for x in open(sys.argv[2]) if x.strip()),None))
 print('Zehnerreste',[(a[2], [w for w,_ in a[5]]) for a in map(json.loads,open(sys.argv[2])) if a[0]==10])
if __name__=='__main__':main()


