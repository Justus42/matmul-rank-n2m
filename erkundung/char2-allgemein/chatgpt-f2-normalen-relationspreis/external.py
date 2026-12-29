"""Common external quotient of arbitrary finite dimension (test d_ext <=2)."""
from functools import lru_cache, reduce
from itertools import product,combinations_with_replacement
from collections import Counter
import glue
P=glue.P
dot=glue.dot
rank=glue.rank
inds=glue.inds
ALL=glue.ALL
KEYS=glue.KEYS
def ten(n,v,b):
 return sum(v<<(b*i) for i in range(3) if n>>i&1)
def basis(vs):
 B={}
 for v in vs:
  while v:
   k=v.bit_length()-1
   if k in B:v^=B[k]
   else:B[k]=v;break
 return tuple(B[k] for k in sorted(B))
def annihilator(ext,vs):
 return basis(x for x in range(1,1<<ext) if not any(dot(x,v) for v in vs))
@lru_cache(None)
def extmask(ext,J,word):
 return sum(1<<x for x in range(1<<ext) if sum(dot(x,v)<<i for i,v in enumerate(J))==word)
@lru_cache(None)
def choices(n,dim,J,ext,P1,P2,c1,c2):
 j=len(J);d=dim;ind=d-j
 if d<j or d>dot(n,P1)+dot(n,P2):return ()
 if not d:return ((ALL,(0,)*126,( (1<<(1<<ext))-1,)*4,None,None),)
 # GL(d) preserving the last j coordinates individually
 vals=range(1<<d); vs1=dot(n,P1);vs2=dot(n,P2)
 maps=[]
 for bs in product(range(1,1<<d),repeat=d):
  if rank(bs)!=d or any((b>>ind)!=((1<<i)>>ind) for i,b in enumerate(bs)):continue
  maps.append(tuple(reduce(int.__xor__,(b for i,b in enumerate(bs) if x>>i&1),0) for x in vals))
 out=[]
 whole=(1<<(1<<ext))-1
 for u in product(*([vals,vals] if vs1 else [(0,),(0,)])+([vals,vals] if vs2 else [(0,),(0,)])):
  if any(tuple(m[x] for x in u)<u for m in maps):continue
  x,y,a,b=u
  Vs=[(0,0,0),glue.path(c1,x,y),glue.path(c2,a,b)]
  Vs.append(glue.xors(Vs[1],Vs[2]))
  Es=[0,glue.psi(c1,x,y),glue.psi(c2,a,b),glue.psi(c1,x,y)^glue.psi(c2,a,b)]
  ma=0;ev=[0]*126
  # possible common external x,y for each key, encoded in ext-pair bit mask
  req=[0]*126;wide=(1<<(1<<(2*ext)))-1
  for i,(p,q,t) in enumerate(KEYS):
   ap,bq=dot(n,p),dot(n,q)
   z=glue.lift(ap,bq,Vs[t])
   if z is None:continue
   ma|=1<<i
   xx,yy,zp=z;ev[i]=zp^Es[t]
   if not j or not(ap or bq):req[i]=wide
   else:
    req[i]=sum(1<<(xx0|(yy0<<ext)) for xx0 in inds(extmask(ext,J,xx>>ind)) for yy0 in inds(extmask(ext,J,yy>>ind)))
  if rank(ev)<d:continue
  um=tuple(extmask(ext,J,u[i]>>ind) if (vs1 if i<2 else vs2) else whole for i in range(4))
  # precompute compatible Q-image: bits of e on J coordinates; target output can be any A⊗U; maintain possible values in principle (at most 64)
  em=tuple(ev[i]>>ind for i in range(126))
  tup=(ma,tuple(ev),um,tuple(req),em)
  if tup not in out:out.append(tup)
 return tuple(out)
def solve(d,J,ext,P1,P2,c1,c2,stats=None,prune=True):
 Rext=(1<<(3*ext))
 # rank of joint image; independent components and common n⊗J
 choices0=[]
 for n in P:
  if d[n-1]<len(J[n-1]) or d[n-1]>dot(n,P1)+dot(n,P2):return False,None
  if not d[n-1]:continue
  oo=choices(n,d[n-1],J[n-1],ext,P1,P2,c1,c2)
  if not oo:return False,None
  choices0.append((n,oo))
 choices0.sort(key=lambda x:len(x[1]))
 def need(L):
  return sum(d[n-1]-len(J[n-1]) for n,_ in L)+rank(ten(n,v,ext) for n,_ in L for v in J[n-1])
 needed=need(choices0)
 if needed>6:return False,None  # absolute lemma (checked separately; optional safe to remove)
 whole=(1<<(1<<ext))-1;wide=(1<<(1<<(2*ext)))-1
 def rec(i,mask,ev,used,um,req,model):
  if stats is not None:stats['nodes']+=1
  if mask.bit_count()<needed:return None
  if prune and rank(ev[k] for k in inds(mask))<need(choices0[:i]):return None
  if i==len(choices0):
   if stats is not None:stats['leaves']+=1
   # filter by being in joint image on exterior coordinates;
   # precompute all exterior output vectors from A⊗U
   masks=[(n,d[n-1],J[n-1]) for n,_ in choices0]
   def jpack(ec):
    vals=[];off=0;out=0
    for n,dd,jj in masks:
     jjlen=len(jj);out|=(((ec>>(off+dd-jjlen))&((1<<jjlen)-1))<<(off+dd-jjlen))
     off+=dd
    return out
   ey=set()
   for ex in range(Rext):
    out=0;off=0
    for n,dd,jj in masks:
     val=0
     for a in range(3):
      if n>>a&1:val^=(ex>>(ext*a))&((1<<ext)-1)
     out|=sum(dot(val,v)<<b for b,v in enumerate(jj))<<(off+dd-len(jj))
     off+=dd
    ey.add(out)
   mask &= sum(1<<k for k in inds(mask) if jpack(ev[k]) in ey)
   return (model,mask,ev) if rank(ev[k] for k in inds(mask))>=needed else None
  n,oo=choices0[i];dd=d[n-1]
  for oi,(ma,xe,uu,rq,em) in enumerate(oo):
   mm=mask&ma
   if not mm:continue
   u=tuple(a&b for a,b in zip(um,uu))
   if not all(u):continue
   rr=tuple(a&b for a,b in zip(req,rq))
   mm &= sum(1<<k for k in inds(mm) if rr[k])
   if not mm:continue
   ee=tuple(ev[k]|(xe[k]<<used) for k in range(126))
   res=rec(i+1,mm,ee,used+dd,u,rr,model+[(n,oi)])
   if res:return res
  return None
 r=rec(0,ALL,(0,)*126,0,(whole,)*4,(wide,)*126,[])
 return r is not None,r

def arrangements(ext,slots,P1,P2):
 # collect every tuple of J_n from the external slot labels, disregard other data
 E=[(p,x) for p in P for x in range(1<<ext)]
 seen=set()
 for es in combinations_with_replacement(E,slots):
  if rank(x for p,x in es)!=ext:continue
  J=tuple(annihilator(ext,[x for p,x in es if dot(n,p)]) for n in P)
  if all(len(j)<=dot(n,P1)+dot(n,P2) for n,j in zip(P,J)):seen.add(J)
 return seen
def main():
 H=Counter();S=[];C=Counter()
 for P1,P2 in [(1,1),(1,2)]:
  js=arrangements(2,3,P1,P2)
  print('anchors',P1,P2,'J arrangements',len(js),flush=True)
  hi=[dot(n,P1)+dot(n,P2) for n in P]
  for J in sorted(js):
   for d in product(*(range(len(j),h+1) for j,h in zip(J,hi))):
    if sum(d)<7:continue
    for c1,c2 in product(range(3),repeat=2):
     H[P1==P2,sum(d),'all']+=1
     ok,res=solve(d,J,2,P1,P2,c1,c2,C)
     if ok:H[P1==P2,sum(d),'pass']+=1;S.append((d,J,P1,P2,c1,c2,res[0]))
 print([(b,[(s,H[b,s,'all'],H[b,s,'pass'])for s in (7,8)])for b in (True,False)],C)
 print('pass',len(S))
 for s in S[:10]:print(s)
if __name__=="__main__":main()
