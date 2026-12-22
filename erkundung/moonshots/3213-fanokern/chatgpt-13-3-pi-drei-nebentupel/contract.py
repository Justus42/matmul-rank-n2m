from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pruefer as p
from normal import components,dot
from collections import Counter
import json
def wedge(a,b):
 return ( ((a>>1&1)*(b>>2&1) ^ (a>>2&1)*(b>>1&1)) |
 ( ((a>>2&1)*(b&1) ^ (a&1)*(b>>2&1))<<1) |
 ( ((a&1)*(b>>1&1) ^ (a>>1&1)*(b&1))<<2))
def valnorm(u,N,P,Qs,ds,opts,masks):
 # rank-one binary keil coefficient model; choose every common plane f to all generators.
 assert len(N)==2
 s,T=components(u,N[1])
 ffs=[f for f in range(1,8) if not dot(f,P) and all(not dot(f,Q) for Q in Qs)]
 for f in ffs:
  if not any(wedge(f,v) for v in [s,*T]):continue
  # normalization of lambda inverses: 1,z,1+z. f-contractions in A⊗F2^2.
  def G(a,b,c):
   return p.ten(wedge(f,(s if a else 0)^(T[c] if b and not(u==0 and c==2) else 0)),(1,2,3)[c])
  def vec(p0,q,a0,a1,b,isY=False):
   l=(p0,q,p0^q);a=(a0,a1,a0^a1)
   gs=[G(a[c],b,c) for c in range(3)]
   # for Y, missing inner color is handled by additivity; label0 there.
   if isY:
    v=[None if not R else p.n_at(R,g) for R,g in zip(l,gs)]
    if any(w==-1 for w in v):return None
    j=v.index(None);v[j]=v[(j+1)%3]^v[(j+2)%3]
    return p.ten(q,v[0])
   if any(dot(R,(s if a[c] else 0)^(T[c] if b and not(u==0 and c==2) else 0)) for c,R in enumerate(l)):return None
   inner=[c for c,R in enumerate(l) if not dot(f,R)]
   vv={c:p.n_at(l[c],gs[c]) for c in inner}
   if any(x<0 for x in vv.values()):return None
   if len(inner)==3:
    if vv[0]^vv[1]^vv[2]:return None
    return p.ten(q,vv[0])
   i=inner[0];aa=vv[i]
   if i==0:return p.ten(q,aa)
   if i==1:return gs[0]^gs[1]^gs[2]^p.ten(p0,aa)
   return gs[1]^p.ten(q,aa)
  Ks=p.keys(P,Qs,ds,opts)
  K=[(k,vec(*k)) for k in Ks]
  K=[(k,v) for k,v in K if v is not None]
  Ys=[(P,P,1,1,0),(P,0,1,0,0),(0,P,0,1,0)]
  if u==0: Ys.append((Qs[0],Qs[1],0,0,1))
  items=K+[(k,vec(*k,isY=True)) for k in Ys]
  if any(v is None for k,v in items):return None
  rk=p.rank([p.code(*k[2:])+(v<<3) for k,v in items])-p.rank([p.code(*k[2:]) for k,v in items])
  if rk<2:return None
  # keep compatible keys: rank across same ℓ and adjusted cross in every color
  Ks=[k for k,v in K]
  yield f,rk,Ks
def do(u,src,out):
 C=Counter();res=[]
 for line in open(src):
  v=json.loads(line);B,W,m,masks,cap,rs,witness,vals,N,binok,nonbinok=v
  P,Qs,ds,ns,_,_=m
  opts=tuple((*ns[c],masks[c]) for c in range(3))
  newcap=cap
  if nonbinok and len(N)==2:
   # only f with actual nonzero contraction; generator all inner except extra absent.
   ff=[f for f in range(1,8) if not dot(f,P) and all(not dot(f,Q) for Q in Qs) and any(wedge(f,t) for t in (components(u,N[1])[0],*components(u,N[1])[1]))]
   if ff:
    tests=list(valnorm(u,N,P,Qs,ds,opts,masks))
    if len(tests)!=len(ff):nonbinok=False
    else:
     Ks=set(p.keys(P,Qs,ds,opts))
     for f,rk,kk in tests:Ks.intersection_update(kk)
     newcap=p.rcap(Ks)
     # apply rank budgets to common compatible keys, not separate admissible sets
     if newcap<7+u:nonbinok=False
     for c in range(3):
      vs=[p.cross(P,Qs,(Qs[0],Qs[1]),ds,opts,k,c,c==2 and u==0) for k in Ks]
      r=p.rank([a+((b<<6) if u or c==2 else 0) for a,b in vs])
      if r<max(0,16+u+B[c]-3*W[c]):nonbinok=False
  C[(v[-1],nonbinok,binok)]+=1
  if binok or nonbinok:res.append(v+[binok,nonbinok,newcap])
 print('u',u,'contract',sorted(C.items()),'remain',len(res),flush=True)
 with open(out,'w') as f:
  for v in res:f.write(json.dumps(v,separators=(',',':'))+'\n')
if __name__=='__main__':
 for u in (0,1):do(u,Path(sys.argv[1])/f'normal-{u}.jsonl',Path(sys.argv[2])/f'contract-{u}.jsonl')
