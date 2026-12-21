from cut import *
import random
def flips(P):
 for j,t in enumerate(P):
  for i,s in enumerate(P[:j]):
   for k in range(3):
    if s[k]!=t[k]:continue
    a,b=[x for x in range(3) if x!=k]
    for a,b in [(a,b),(b,a)]:
     v,w=list(s),list(t)
     v[a]^=t[a];w[b]^=s[b]
     Q=list(P);Q[i]=tuple(v);Q[j]=tuple(w)
     yield Q,(i,j,k,a,b)
def settle(P):
 P=[t for t in P if all(t)]
 while True:
  sols=[comp(P,i) for i in range(3)]
  Q=min(sols,key=len)
  if len(Q)>=len(P):return P
  P=Q
def read_cuts(s):
 return json.load(open(s+".cuts"))
def main():
 seen=set();n=0;distance0=collections.Counter();best=79
 for p in (f"s{i}.json" for i in range(6)):
  S=read(p)
  for l,d in read_cuts(p)["best"]:
   Q=induced(S,l,d)
   for R in [settle(Q),settle(comp(Q,0)),settle(comp(Q,1)),settle(comp(Q,2))]:
    if len(R)<best:best=len(R)
    if len(R)<=74:return hit(R,(p,l,d,"distance 0"))
    K=tuple(sorted(R))
    if K in seen:continue
    seen.add(K);distance0[len(R)]+=1
    for A,move in flips(R):
     n+=1
     T=settle(A)
     if len(T)<best:best=len(T)
     if len(T)<=74:return hit(T,(p,l,d,move))
 print("distance-0 starts",dict(distance0),"flips",n,"best",best,flush=True)
def hit(P,details):
 verify(P,15)
 print("HIT",len(P),details,flush=True)
 json.dump(P,open("hit.json","w"))
if __name__=="__main__":main()

