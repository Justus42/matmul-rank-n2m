from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pruefer as p
from normal import exact_masks,canon
from functools import lru_cache
import json
from itertools import product
from collections import Counter
def rels(P,Q,d,mask):
 h=1+(d==2); rr=set()
 for l in range(1,1<<h):
  pts=[0]*8
  if l&1:pts[P]^=1
  if l&2:pts[Q]^=2
  for R in range(1,8):
   if mask[l]>>R&1:
    z=pts[:];z[R]^=l
    if any(z):rr.add(tuple(z[1:]))
 return tuple(sorted(rr))
def subrank(B,k,j):
 # In S=K⊕Aα, take the subspace with no alpha part.
 mask=sum(7<<(i*(k+3)+k) for i in range(3))
 # B spans tensors augmented by label, injection on tensors.
 # compute label span on intersection by Gaussian elimination on α coordinates.
 piv={}; zero=[]
 for x in B:
  while x&mask:
   i=(x&mask).bit_length()-1
   if i in piv:x^=piv[i]
   else:piv[i]=x;break
  else:zero.append(x)
 labels=[x>>j for x in zero]
 return len(zero)-p.rank(labels), labmask(labels)
def labmask(v):
 s={0}
 for x in v:s|={x^y for y in s}
 return sum(1<<x for x in s)
def dot(a,b):return (a&b).bit_count()%2
@lru_cache(None)
def options(k,r,exp):
 # For each relation, seven K components form a 4-dimensional affine function, independently per K coordinate.
 n=k+3;j=n*3;out=set()
 for ff in (0,1) if exp else (0,):
  if ff==0 and not any(r):continue
  for maps in product(range(16),repeat=k):
   vals=[sum((dot(M&7,P)^(M>>3))<<i for i,M in enumerate(maps)) for P in range(1,8)]
   if not ff and any(l and not x for l,x in zip(r,vals)):continue
   vs=[]
   for P,(l,x) in enumerate(zip(r,vals),1):
    y=x^((P<<k) if ff else 0)
    if y:vs.append(sum(y<<(n*i) for i in range(3) if P>>i&1)+(l<<j))
   B=canon(tuple(vs))
   if p.rank([v&((1<<j)-1) for v in B])!=len(B):continue
   out.add(B)
 return tuple(sorted(out))
@lru_cache(None)
def local(k,rr,exp):
 n=k+3;j=n*3
 fK=(1,3)[k-1]; fS=(7,9)[k-1]
 # Keep ALL canonical spaces up to pure dimension cap. Exact necessary relation constraints.
 ds={()}
 for r in rr:
  oo=options(k,r,exp)
  if not oo:return ()
  nxt=set()
  if len(ds)*len(oo)>200000: return None
  for B in ds:
   for C in oo:
    D=canon(B+C)
    if p.rank([x&((1<<j)-1) for x in D])!=len(D):continue
    la=[x>>j for x in D]; pure=len(D)-p.rank(la)
    if pure>fS:continue
    sub,mask=subrank(D,k,j)
    if sub>fK:continue
    nxt.add(D)
  ds=nxt
  if len(ds)>6000:return None
  if not ds:return ()
 # only need pure and label dimensions in K and S (not actual cross-color subspace orientation)
 out={}
 for B in ds:
  la=[x>>j for x in B]
  sub,mask=subrank(B,k,j)
  v=(sub,mask,len(B)-p.rank(la),labmask(la))
  out.setdefault(v,B)
 return tuple(sorted(out.items()))
def dimension(ds,masks):
 n=0
 for a0,a1,b in product(range(2),repeat=3):
  if all(masks[c]>>p.lab(a,b,ds[c])&1 for c,a in enumerate((a0,a1,a0^a1))):n+=1
 d=n.bit_length()-1;assert n==1<<d
 return d
def test(u,B,W,m,masks):
 P,Qs,ds,ns,_,_=m
 M=exact_masks(u,B,W,m,masks)
 R=[rels(P,Qs[c],ds[c],M[c]) for c in range(3)]
 exp=[B[c]+1+(ds[c]==2)>=11 for c in range(3)]
 assert sum(exp)<=1
 result=[]
 for k in (1,):
  MM=[local(k,R[c],exp[c]) for c in range(3)]
  fK=(1,3)[k-1];fS=(7,9)[k-1]
  if any(v==() for v in MM):continue
  if any(v is None for v in MM):
   result.append([k,"relaxed-state-cap"]);continue
  wit=None
  for a in product(*MM):
   z=[v for v,B in a]
   costK=sum(v[0] for v in z)+dimension(ds,[v[1] for v in z])
   costS=sum(v[2] for v in z)+dimension(ds,[v[3] for v in z])
   if costK<=fK and costS<=fS:
    wit=[costK,costS,[B for v,B in a]];break
  if wit is not None:result.append([k,wit])
 return result
def run(u,src,out):
 C=Counter();N=[]
 for l in open(src):
  v=json.loads(l)
  B,W,m,masks,cap,rs,witness,vals,K,binok,nonbinok,bin2,nonbin2,ncap=v
  T=test(u,B,W,m,masks) if bin2 else []
  C[(bin2,bool(T),nonbin2)]+=1
  if T or nonbin2:
   v[11]=bool(T)
   N.append(v+[T])
 print('u',u,'relation',sorted(C.items()),'remain',len(N),flush=True)
 with open(out,'w') as f:
  for v in N:f.write(json.dumps(v,separators=(',',':'))+'\n')
if __name__=='__main__':
 for u in (0,1):run(u,Path(sys.argv[1])/f'contract-{u}.jsonl',Path(sys.argv[2])/f'contract-{u}.jsonl')
