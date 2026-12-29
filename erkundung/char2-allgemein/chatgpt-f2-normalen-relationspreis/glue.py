"""Finite exact normal-quotient relaxation; no ambient width enumeration."""
from functools import lru_cache
from itertools import product, permutations, combinations_with_replacement
from collections import Counter
import normal
P=range(1,8)
FRAMES=[(p,q) for p in P for q in P if p!=q]
KEYS=[(p,q,t) for p,q in FRAMES for t in (1,2,3)]
ALL=(1<<len(KEYS))-1
def dot(p,q):return normal.dot(p,q)
def rank(a):return normal.rank(a)
def inds(mask):
 while mask:
  b=mask&-mask;yield b.bit_length()-1;mask^=b
def xors(a,b):return tuple(x^y for x,y in zip(a,b))
def path(c,x,y):
 # c missing: c=0 (p=0,q=1), c=1 (1,0), c=2 (1,1)
 return (0,y,x^y) if c==0 else (x,0,x^y) if c==1 else (x,y,0)
def psi(c,x,y):return x^y if c!=1 else 0
def lift(a,b,V):
 if not(a or b):return (0,0,0) if not any(V) else None
 if a and b: c=2;x,y=V[:2]
 elif a: c=1;x,y=V[0],V[0]^V[2]
 else:c=0;x,y=V[1]^V[2],V[1]
 if path(c,x,y)!=V:return None
 return x,y,psi(c,x,y)
@lru_cache(None)
def option(n,d,slot,P1,P2,c1,c2):
 vis1=dot(n,P1);vis2=dot(n,P2)
 if d>vis1+vis2:return ()
 if not d:return ((ALL,tuple([0]*126),(None,)*4,None,None),) if not slot else ()
 vals=range(1<<d)
 # normalize the projected right values under GL(d) (preserve slot-bit when present)
 maps=[]
 for bs in product(range(1,1<<d),repeat=d):
  if rank(bs)!=d:continue
  if slot and any(bool(b>>(d-1))!=(i==d-1) for i,b in enumerate(bs)):continue
  maps.append(tuple(__import__('functools').reduce(int.__xor__,(b for i,b in enumerate(bs) if x>>i&1),0) for x in vals))
 out=[]
 for u in product(*([vals,vals] if vis1 else [(0,),(0,)])+([vals,vals] if vis2 else [(0,),(0,)])):
  if any(tuple(m[x] for x in u)<u for m in maps):continue
  x,y,a,b=u
  Vs=[(0,0,0),path(c1,x,y),path(c2,a,b)]
  Vs.append(xors(Vs[1],Vs[2]))
  Es=[0,psi(c1,x,y),psi(c2,a,b),psi(c1,x,y)^psi(c2,a,b)]
  mask=0;ev=[0]*126;req=[-1]*126
  for i,(p,q,t) in enumerate(KEYS):
   ap,bq=dot(n,p),dot(n,q)
   z=lift(ap,bq,Vs[t])
   if z is None:continue
   mask|=1<<i
   xx,yy,zp=z;ev[i]=zp^Es[t]
   if slot and (ap or bq):req[i]=(xx>>(d-1))|((yy>>(d-1))<<1)
  if rank(ev)<d:continue
  ubit=tuple((u[i]>>(d-1)) if (vis1 if i<2 else vis2) and slot else None for i in range(4))
  req0=tuple(sum(1<<i for i in inds(mask) if req[i]==k) for k in range(4)) if slot else None
  free= sum(1<<i for i in inds(mask) if req[i]==-1) if slot else None
  tup=(mask,tuple(ev),ubit,req0,free)
  if tup not in out:out.append(tup)
 return tuple(out)
def solve(d,Z,P1,P2,c1,c2, stop=True, share=True, needed=None, stats=None, active=0, keil=False):
 # d list of dimensions AFTER slot (slot has 1 independent coordinate in planes with n(Z)=0)
 # when Z=0, no slot
 dimensions=tuple(d)
 if needed is None:needed=sum(d)-bool(Z)
 choices=[]
 for n in P:
  if d[n-1] ==0:
   if Z and not dot(n,Z):return False,None
   continue
  oo=option(n,d[n-1],bool(Z and not dot(n,Z)),P1,P2,c1,c2)
  if not oo:return False,None
  choices.append((n,oo))
 choices.sort(key=lambda t:len(t[1]))
 nvisit=0;leaves=0
 def rec(i,mask,ev,ubits,poss,used,slotsum,model):
  nonlocal nvisit,leaves
  nvisit+=1
  if mask.bit_count()<needed:return None
  # all past local projected target ranks must remain full after shrinking keys
  if rank(ev[k] for k in inds(mask)) < used-(1 if Z and i==len(choices) else 0):
   # intermediate can lose one rank only once all three coupled slot directions present!
   # More generally if all slot planes already present, lose exactly one.
   if rank(ev[k] for k in inds(mask))<used-int(Z!=0 and sum(1 for n,_ in choices[:i] if not dot(n,Z))==3):return None
  if i==len(choices):
   leaves+=1
   if share:mask &= sum(1<<k for k in inds(mask) if not(slotsum>>k&1))
   if keil:
    from keil import masks
    candidates=[mask&x for x in masks(P1,P2,c1,c2)]
   else:candidates=[mask]
   for mm in candidates:
    if rank(ev[k] for k in inds(mm))>=needed and sum(min(2,((mm>>(3*j))&7).bit_count()) for j in range(42))>=active:return (model,mm,ev)
   return None
  n,oo=choices[i];dd=d[n-1];slot=bool(Z and not dot(n,Z))
  for ma,xv,u,req,free in oo:
   mm=mask&ma
   if not mm:continue
   if share and any(a is not None and b is not None and a!=b for a,b in zip(u,ubits)):continue
   uu=tuple(a if a is not None else b for a,b in zip(u,ubits))
   newposs=poss
   if share and slot:
    newposs=tuple(poss[k]&(req[k]|free) for k in range(4))
    mm &= newposs[0]|newposs[1]|newposs[2]|newposs[3]
   es=tuple(ev[k]|(xv[k]<<used) for k in range(126))
   ss=slotsum^(sum(1<<k for k in inds(ma) if xv[k]>>(dd-1)) if slot else 0)
   res=rec(i+1,mm,es,uu,newposs,used+dd,ss,model+[(n,oo.index((ma,xv,u,req,free)))])
   if res is not None:return res
  return None
 found=rec(0,ALL,(0,)*126,(None,)*4,(ALL,)*4,0,0,[])
 if stats is not None:stats['nodes']+=nvisit;stats['leaves']+=leaves
 return found is not None,found

def main():
 for fname in sorted(__import__('pathlib').Path("input").glob("models*.txt")):
  if fname.stem not in ("models_9_0_3","models_10_0_2"):continue
  n=0;hist=Counter();sigs={};surv=Counter()
  for t,C,S,K in normal.read(fname):
   dd=normal.local(t,K);n+=1
   good=False
   for z in P:
    d=tuple(x+int(not dot(nn,z)) for nn,x in enumerate(dd,1))
    for p,q in combinations_with_replacement(P,2):
     if not normal.good(d,p,q):continue
     for c1,c2 in product(range(3),repeat=2):
      sig=(d,z,p,q,c1,c2)
      if sig not in sigs:sigs[sig]=solve(*sig,stats=hist)[0]
      if sigs[sig]:good=True;surv[sig]+=1
   hist['models_pass']+=good
  print(fname.name,n,'signatures',len(sigs),'passing',sum(sigs.values()),dict(hist),'survivors',list(surv.items())[:5])
if __name__=="__main__":main()
