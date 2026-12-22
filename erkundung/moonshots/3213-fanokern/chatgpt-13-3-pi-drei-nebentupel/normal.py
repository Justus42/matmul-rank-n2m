from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pruefer as p
from itertools import product
from functools import lru_cache
import json
from collections import Counter
def dot(a,b):return (a&b).bit_count()%2
def components(u,x):
 s=x&7; a=(x>>3)&7; b=(x>>6)&7
 return s,(a,a,a) if u==0 else (a,b,a^b)
def exact_masks(u,B,W,m,masks):
 P,Qs,ds,ns,_,_=m
 mm=[]
 for c in range(3):
  h=1+(ds[c]==2)
  if B[c]-W[c]<=1 or ns[c][2]==h:
   mm.append(tuple(masks[c]))
  else:
   # Unknown actual support; retain only the label representatives forced by original generators.
   g=[254]+[0]*((1<<h)-1)
   g[1]|=1<<P
   if ds[c]:g[ds[c]]|=1<<Qs[c]
   if ds[c]==2 and P==Qs[c]:g[3]|=1<<P
   mm.append(tuple(g))
 return tuple(mm)
@lru_cache(None)
def normspace(u,ds,M):
 out=[]
 for x in range(1<<(6+3*u)):
  s,T=components(u,x)
  good=True
  for c,d in enumerate(ds):
   tc=T[c]
   if d==0 and not(u==0 and c==2) and tc!=0:good=False;break
   if d==1 and tc!=s:good=False;break
   for l,mask in enumerate(M[c]):
    if l==0:continue
    k=(s if l&1 else 0)^(tc if l&2 else 0)
    if any(dot(R,k) for R in range(1,8) if mask>>R&1):good=False;break
   if not good:break
  if good:out.append(x)
 return tuple(out)
def common(u,N):
 return p.rank([v for x in N for s,T in [components(u,x)] for v in (s,*T)])<=1
def forced(P,Q,d,masks):
 # all nonzero labels have natural reps; use all cheap collision relations.
 out=set(); h=1+(d==2)
 for l in range(1,1<<h):
  pts={}
  if l&1:pts[P]=pts.get(P,0)^1
  if l&2:pts[Q]=pts.get(Q,0)^2
  for R in range(1,8):
   if masks[l]>>R&1:
    pp=dict(pts);pp[R]=pp.get(R,0)^l
    for S,k in pp.items():
     if k:out.add((S,k))
 return tuple(sorted(out))
def canon(xs):
 b={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:
    for j in list(b):
     if b[j]>>k&1:b[j]^=x
    b[k]=x;break
 return tuple(b[k] for k in sorted(b))
@lru_cache(None)
def minpure(k,forceds):
 # formal tensor space over K. Fixed labels; enumerate possible low K carriers.
 if not forceds:return (0,1)
 lrank=p.rank([l for R,l in forceds])
 labels={0}
 for R,l in forceds:labels|={x^l for x in labels}
 mask=sum(1<<l for l in labels)
 best=99;maxf=1 if k==1 else 3
 dp={()}
 for R,l in forceds:
  nex=set()
  for B in dp:
   for r in range(1,1<<k):
    mat=sum(r<<(k*i) for i in range(3) if R>>i&1)
    C=canon(B+(mat+(l<<(3*k)),))
    # label map must be well-defined on tensors
    if p.rank([x&((1<<(3*k))-1) for x in C])!=len(C):continue
    if len(C)-lrank>maxf:continue
    nex.add(C)
  dp=nex
  if not dp:return 99,mask
 best=min(len(B)-lrank for B in dp)
 return best,mask
def bin_test(u,B,W,m,M):
 P,Qs,ds,ns,_,_=m
 forceds=[forced(P,Qs[c],ds[c],M[c]) if B[c]+1+(ds[c]==2)<=10 else () for c in range(3)]
 # u0: K dimension one. u1: may be either one or two. Embed K in two-space, f_2=3 if larger; actual f_1=1.
 vals=[]
 for k in range(1,2+u):
  res=[minpure(k,F) for F in forceds]
  lrank=0
  for a0,a1,b in product(range(2),repeat=3):
   if all(res[c][1]>>p.lab(a,b,ds[c])&1 for c,a in enumerate((a0,a1,a0^a1))):lrank+=1
  dim=lrank.bit_length()-1
  assert lrank==1<<dim
  val=sum(r[0] for r in res)+dim
  vals.append(val)
 return tuple(vals),forceds
def do(u,src,out):
 C=Counter(); counts=Counter(); residual=[]
 for line in open(src):
  B,W,m,masks,cap,rs,witness=json.loads(line)
  P,Qs,ds,ns,_,_=m
  M=exact_masks(u,B,W,m,masks)
  N=normspace(u,tuple(ds),M)
  cm=common(u,N)
  vals,F=bin_test(u,B,W,m,M)
  binok=any(v<=f for v,f in zip(vals,(1,3)))
  nonbinok=not cm
  C[(len(N).bit_length()-1,cm,binok)]+=1
  if binok or nonbinok:
   counts[tuple(sorted(B))]+=1
   residual.append([B,W,m,masks,cap,rs,witness,vals,list(N),binok,nonbinok])
 print('u',u,'normal counts',sorted(C.items()),'remaining',len(residual),'by beta',sorted(counts.items()),flush=True)
 with open(out,'w') as f:
  for v in residual:f.write(json.dumps(v,separators=(',',':'))+'\n')
if __name__=='__main__':
 for u in (0,1):do(u,Path(sys.argv[1])/f'local-{u}.jsonl',Path(sys.argv[2])/f'normal-{u}.jsonl')
