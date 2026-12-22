from itertools import product, permutations
from collections import defaultdict, Counter
from functools import lru_cache
import json,sys
from pathlib import Path
BASE=Path(__file__).resolve().parent
def rank(xs):
 b={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:b[k]=x;break
 return len(b)
def ten(p,q):return sum(q<<(2*i) for i in range(3) if p>>i&1)
def lx(p,q,c):return (p,q,p^q)[c]
KEYS=[(p,q,a0,a1,b) for p in range(1,8) for q in range(1,8) if q!=p for a0,a1,b in product(range(2),repeat=3) if a0 or a1 or b]
def lab(a,b,d):return a^(d if b else 0)
def code(a0,a1,b):return a0+2*a1+4*b
def n_at(p, x):
 for n in range(4):
  if ten(p,n)==x:return n
 return -1
@lru_cache(None)
def locopts(P,Q,be,w,d,missing):
 # d encodes e2=0, e1 or independent e2. quotient n1,n2 basis normalized.
 h=1+(d==2)
 opts=[]
 for n1,n2 in product(range(4),repeat=2):
  if d==0 and n2:continue
  if d==1 and (ten(P,n1)!=ten(Q,n2)):continue
  t=rank([n1,n2])
  # canonical ordered basis of image of quotient
  if t==1 and max(n1,n2)!=1:continue
  if t==2 and (n1,n2)!=(1,2):continue
  if 3*(w+t)-be < 16-int(missing):continue
  masks=[]
  for l in range(1<<h):
   target=(ten(P,n1) if l&1 else 0)^(ten(Q,n2) if l&2 else 0)
   mask=0
   for R in range(1,8):
    if n_at(R,target)>=0:mask|=1<<R
   masks.append(mask)
  opts.append((n1,n2,t,tuple(masks)))
 return opts
def keys(P,Qs,ds,opts):
 Ks=[]
 for p,q,a0,a1,b in KEYS:
  aa=(a0,a1,a0^a1)
  if all(opts[c][3][lab(aa[c],b,ds[c])]>>lx(p,q,c)&1 for c in range(3)):
   Ks.append((p,q,a0,a1,b))
 return Ks
def check_single(ds,opts):
 # D injected and no simple nonpure one-channel direction
 labs=[]
 for a0,a1,b in product(range(2),repeat=3):
  if not(a0 or a1 or b):continue
  ll=[lab(a,b,d) for a,d in zip((a0,a1,a0^a1),ds)]
  if not any(ll):return False
  ccc=[c for c,l in enumerate(ll) if l]
  if len(ccc)==1 and opts[ccc[0]][3][ll[ccc[0]]]:return False
 return True
def rcap(K):
 groups=defaultdict(list)
 for p,q,a0,a1,b in K:groups[p,q].append(code(a0,a1,b))
 return sum(rank(v) for v in groups.values())
def cross(P,Qs,star,ds,opts,k,c,missing):
 p,q,a0,a1,b=k; a=(a0,a1,a0^a1)[c]
 R=lx(p,q,c)
 l=lab(a,b,ds[c]); n1,n2=opts[c][:2]
 target=(ten(P,n1) if l&1 else 0)^(ten(Qs[c],n2) if l&2 else 0)
 x=n_at(R,target);assert x>=0
 v=ten((q,p,q)[c],x)^ten(P,(a1,a0,a1)[c]*n1)
 if not missing:
  v^=ten((star[1],star[0],star[1])[c],b*n2)
 return v,b
@lru_cache(None)
def models(u,B,W):
 out=[]
 # u0: missing color 2 normalized; u1: extra generator Ω (1,2,3)
 geom=[(1,(Q,Q,0),(Q,Q),2) for Q in (1,2)] if u==0 else [(P,(1,2,3),(1,2),-1) for P in (1,4)]
 for P,Qs,star,miss in geom:
  for ds in product(*([(1,2),(1,2),(0,)] if u==0 else [(0,1,2)]*3)):
   if 2 not in ds:continue
   if any(3*(W[c]+1+(ds[c]==2))-B[c]<16-int(c==miss) for c in range(3)):continue
   for opts in product(*(locopts(P,Qs[c],B[c],W[c],ds[c],c==miss) for c in range(3))):
    if not check_single(ds,opts):continue
    Ks=keys(P,Qs,ds,opts)
    cap=rcap(Ks)
    if cap < 7+u:continue
    need=tuple(max(0,16+u+B[c]-3*W[c]) for c in range(3))
    rr=[]
    for c in range(3):
     vs=[cross(P,Qs,star,ds,opts,k,c,c==miss) for k in Ks]
     # u0 missing: retain b as a further coordinate; u1 all: b independent extra Ω coordinate.
     rr.append(rank([a+((b<<6) if u or c==miss else 0) for a,b in vs]))
    if any(a<b for a,b in zip(rr,need)):continue
    out.append((P,Qs,ds,tuple((o[0],o[1],o[2]) for o in opts),cap,tuple(rr)))
 return tuple(out)
def main():
 rows=[json.loads(l) for l in open(BASE/'input.jsonl')]
 outdir=Path(sys.argv[1]);outdir.mkdir(exist_ok=True)
 # share β,w model sets across numerical rows. normalize colors by permutation.
 entries={u:Counter() for u in (0,1)}
 rems={u:[] for u in (0,1)}
 for u in (0,1):
  for row in rows:
   n=16+u-row['kappa0']
   sigs=[]
   for wi,B,W in row['width_signatures']:
    found=set()
    for perm in permutations(range(3)):
     bb=tuple(B[c] for c in perm); ww=tuple(W[c] for c in perm)
     for model in models(u,bb,ww):
      if model[-2]>=n:
       found.add((perm,model))
    if found:
     sigs.append([wi,B,W])
     for p,m in found: entries[u][(tuple(B[c] for c in p),tuple(W[c] for c in p),m)]+=1
   if sigs:
    r={k:v for k,v in row.items() if k not in ('width_signatures','sides')};r['side']=[u,1,1];r['width_signatures']=sigs;rems[u].append(r)
  print('u',u,'rows',len(rems[u]),'signatures',sum(len(r['width_signatures']) for r in rems[u]),'models',len(entries[u]),'by kappa',sorted(Counter(r['kappa0'] for r in rems[u]).items()),flush=True)
  with open(outdir/f'rest-{u}.jsonl','w') as f:
   for r in rems[u]:f.write(json.dumps(r,separators=(',',':'))+'\n')
  with open(outdir/f'models-{u}.jsonl','w') as f:
   for (B,W,m),cnt in sorted(entries[u].items()):f.write(json.dumps([B,W,m,cnt],separators=(',',':'))+'\n')
if __name__=='__main__':main()
