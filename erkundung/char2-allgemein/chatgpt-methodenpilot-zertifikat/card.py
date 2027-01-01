"""Small common colour-block map test, adapted from x.3 XI.
All arithmetic F2. Input: image-space leaves with common references.
"""
from collections import Counter,defaultdict
from itertools import product,combinations
from functools import reduce,lru_cache
from operator import xor
from pathlib import Path
import sys
def basis(vs):
 B={}
 for v in vs:
  while v:
   p=v.bit_length()-1
   if p not in B:B[p]=v;break
   v^=B[p]
 return tuple(B[i] for i in sorted(B,reverse=True))
def rank(vs):return len(basis(vs))
def rem(x,B):
 for v in B:
  if x>>(v.bit_length()-1)&1:x^=v
 return x
def span(B):
 R={0}
 for v in B:R|={x^v for x in R}
 return R
def tensor(p,x,d):return sum(x<<(d*i) for i in range(3) if p>>i&1)
def coords(B):return {reduce(xor,(v for j,v in enumerate(B)if a>>j&1),0):a for a in range(1<<len(B))}
PTS=range(1,8)
REL=[s for n in range(3,8) for s in combinations(PTS,n)]
def fs(j):return 0 if j==0 else {12:22,13:24,14:27}.get(j,2*j-1)
def coset(K,a):return min(a^x for x in range(4) if K>>x&1)
def const(v,d=5):return tuple((v>>j)&1 for j in range(d))
def xorv(*vs):return tuple(reduce(xor,L,0)for L in zip(*vs))
def ten(p,v):return tuple(q if p>>a&1 else 0 for a in range(3)for q in v)
def ev(z,l,d):return reduce(xor,((z>>(a*d))&((1<<d)-1)for a in range(l.bit_length())if l>>a&1),0)
@lru_cache(None)
def geom(S):
 w=1 if len(S)==1 else len(S)-1
 rights=[1] if len(S)==1 else [1<<i for i in range(w)]+[(1<<w)-1]
 B=basis(tensor(p,x,w)for p,x in zip(S,rights));Q=basis(rem(1<<a,B)for a in range(3*w));C=coords(Q)
 return w,len(Q),{p:{C[rem(tensor(p,x,w),B)]:x for x in range(1<<w)}for p in PTS}
@lru_cache(None)
def mapforms(r,sig,S):
 w,d,lf=geom(S)
 if r==0:return d,(0,),lf
 allowed=[set.intersection(set(range(1<<d)),*(set(lf[P]) for P in PTS if b>>P&1)) for b in sig]
 if r==1:return d,tuple(sorted(allowed[0])),lf
 a,b=sorted(range(1,4),key=lambda l:len(allowed[l-1]))[:2];c=a^b
 vals=[]
 for x,y in product(sorted(allowed[a-1]),sorted(allowed[b-1])):
  if x^y in allowed[c-1]:
   v={a:x,b:y,c:x^y};vals.append(v[1]|(v[2]<<d))
 return d,tuple(sorted(vals)),lf
@lru_cache(None)
def relation_maps(r,sig,g):
 if g==0:return (None,) if not impossible_triv(r,sig) else ()
 if r==0:return (None,)
 forced=impossible_triv(r,sig)
 opts=[]
 for S in REL:
  d,allm,_=mapforms(r,sig,S)
  for z in allm:
   if not any(not ev(z,l,d)for l in forced):opts.append((S,z))
 return tuple(opts)
@lru_cache(None)
def impossible_triv(r,sig):
 forced=set(range(1,1<<r))
 for R in PTS:
  d,space,lf=mapforms(r,sig,(R,));forced={l for l in forced if not any(ev(z,l,d)for z in space)}
 return forced
class Linear:
 def __init__(self):self.n=0;self.B=();self.eq=[];self.F=[[[]for _ in PTS]for c in range(3)]
 def var(self,vs,d=5):
  x=[0]*d
  for v in vs:
   self.n+=1
   for j in range(d):
    if v>>j&1:x[j]^=1<<self.n
  return tuple(x)
 def group(self,c,P,M):
  x=self.var(basis(M[P]));self.F[c][P-1].append(x);return x
 def equate(self,*vs):self.eq.extend(xorv(*vs))
 def solve(self):
  self.B=basis(self.eq)
  return not any(x==1 for x in self.B)
 def reduced(self,v):return tuple(rem(x,self.B)for x in v)
 def forced(self,W):
  R={}
  for v in W:
   x=self.reduced(v);code=sum((w>>1)<<(self.n*j)for j,w in enumerate(x));k=sum((w&1)<<j for j,w in enumerate(x))
   while code:
    i=code.bit_length()-1
    if i not in R:R[i]=(code,k);break
    y,z=R[i];code^=y;k^=z
   if not code:yield k
def emit_colour(L,M,c,occ,rel):
 r,sig,occ=occ
 triv=[]
 for R in PTS:
  d,space,lf=mapforms(r,sig,(R,))
  for z in basis(space):
   triv.append((R,d,z,lf,L.group(c,R,M)))
 RR=None
 if rel is not None:
  S,z=rel;wd,d,lf=geom(S);mu=[L.group(c,R,M)for R in S]
  L.equate(*(ten(R,v)for R,v in zip(S,mu)))
  RR=(S,z,wd,d,lf,mu)
 for l,P,right in occ:
  pieces=[right,ten(P,L.group(c,P,M))]
  if l:
   for R,d,z,lf,v in triv:
    if P!=R and lf[P][ev(z,l,d)]:pieces.append(ten(R,v))
   if RR is not None:
    S,z,wd,d,lf,mu=RR;a=lf[P][ev(z,l,d)]
    pieces.extend(ten(S[j],v)for j,v in enumerate(mu[:wd])if a>>j&1)
  L.equate(*pieces)
 return RR[-1] if RR is not None else []
def actual_occ(L,z,ks):
 k,U,K,yc,yp,yr,keys,M=z
 YY=[]
 for c in range(3):
  YY.append(None if c==yc else xorv(const(yr[c],15),ten(yp,L.var(basis(M[yp])))))
 VV=[]
 for p,q,l,ref,x,y in ks:
  nu=L.var(basis(set(M[p])&set(M[q])))
  VV.append((p,q,l,tuple(xorv(const(w,15),ten(P,nu))for P,w in zip((p,q,p^q),(x,y,x^y)))))
 return YY,VV
def occurrences(z,YY,VV,c,N):
 k,U,K,yc,yp,yr,keys,M=z
 occ=[]
 if c!=yc:occ.append((coset(K[c],1),yp,YY[c]))
 for p,q,l,x in VV:occ.append((coset(K[c],l),(p,q,p^q)[c],x[c]))
 for p in PTS:
  o=[(l,x)for l,P,x in occ if p==P and l]
  for (a,x),(b,y)in combinations(o,2):
   if a!=b:occ.append((coset(K[c],a^b),p,xorv(x,y)))
 extra=[]
 for p in PTS:
  for a in set(l for l,P,x in occ if p==P and l):
   xs=[x for l,P,x in occ if p==P and l==a]
   extra.extend((0,p,xorv(xs[0],x))for x in xs[1:])
 occ+=extra
 C=coords(N);r=len(N)
 sig=tuple(sum(1<<p for p in {p for a,p,x in occ if a==l})for i in range(1,1<<r)for l in [next(a for a,k in C.items()if k==i)])
 occ=tuple(dict.fromkeys((C[l],p,x)for l,p,x in occ if l in C))
 return r,sig,occ
def opts(z,ks,c):
 k,U,K,yc,yp,yr,keys,M=z
 labels=sorted(set(coset(K[c],l) for l in range(4)))
 ls=basis(labels)
 P=defaultdict(set)
 if c!=yc:P[coset(K[c],1)].add(yp)
 for p,q,l,*_ in ks:P[coset(K[c],l)].add((p,q,p^q)[c])
 for p in PTS:
  for l in span(basis(a for a in labels if p in P[a])):P[l].add(p)
 d=len(ls)
 # enumerate all possible transversals, using actual tensor images of label basis.
 out=set()
 for t in range(d+1):
  vals=[tuple(tensor(p,v,t)for v in range(1<<t))for p in PTS]
  for tup in product(range(1<<(3*t)),repeat=d):
   E={l:reduce(xor,(v for j,v in enumerate(tup)if i>>j&1),0)for l,i in coords(ls).items()}
   if any(any(E[l] not in vals[p-1] for p in P[l]) for l in labels):continue
   if rank((v>>(i*t))&((1<<t)-1) for v in tup for i in range(3))!=t:continue
   N=basis(l for l in labels if E[l]==0)
   sig=tuple(sum(1<<p for p in P[l])for l,i in sorted(coords(N).items(),key=lambda x:x[1])if i)
   out.add((t,N,sig))
 ans=[]
 for t,N,sig in sorted(out):
  for g in (0,1):
   if any(len(P[l])>(1 if l not in span(N) else 2+g) for l in labels if l):continue
   R=relation_maps(len(N),sig,g)
   if not R:continue
   for b in range(1,26):
    w=b-g
    if 1<=w<=14 and w+t<=14 and b<=fs(w) and 3*(w+t)-b>=17-(c==yc):
     ans.append((b,g,t,N,R))
 return ans
def checkforced(L,k,g,b):
 F=[[basis(L.forced(a))for a in W]for W in L.F]
 for c in range(3):
  n=sum(map(len,F[c]))
  if n>b[c] or n-rank(tensor(P,v,5)for P,B in zip(PTS,F[c])for v in B)>g[c]+k:return False,'right rank'
 O=[]
 for P in PTS:
  X=[F[c][P-1]for c in range(3)];o=sum(map(len,X))-rank(v for B in X for v in B)
  if o>k:return False,'point overlap'
  O.extend([P]*o)
 if len(O)>3*k or k==1 and rank(O)!=len(O):return False,'joint overlap'
 return True,None

def fixed(L,v):
 a=L.reduced(v)
 return sum((x&1)<<j for j,x in enumerate(a)) if all(x<=1 for x in a) else None
def crossprice(L,z,ks,b,g,t,YY,VV):
 k,U,K,yc,yp,yr,keys,M=z
 F=[[basis(L.forced(a))for a in W]for W in L.F]
 for c in range(3):
  slack=2*b[c]-3*g[c]+3*t[c]+(c==yc)-17
  W=[tensor(P,v,5)for P,B in zip(PTS,F[c])for v in B]
  if YY[c]!=None:
   x=fixed(L,YY[c])
   if x!=None:W.append(x)
  for p,q,l,x in VV:
   if l==2 or l==1 or l==3:
    v=fixed(L,x[c])
    if v!=None:W.append(v)
  W=basis(W)
  O=[tensor(P,tensor(P,v,5),15)for d in range(3)if d!=c for P,B in zip(PTS,F[d])for v in B]
  # physical lifts are independent within each colour and across colours.
  # At most 3k lost when using the image quotient.
  Q=[tensor(P,rem(tensor(P,v,5),W),15)for d in range(3)if d!=c for P,B in zip(PTS,F[d])for v in B]
  if len(O)-rank(Q)>slack+3*k:return False
 return True

def parse(s):
 a=list(map(int,s.split()[1:]));d,id,*K=a[:5];a=a[5:];k,n=a[:2];a=a[2:];U=basis(a[:n]);a=a[n:];yc,yp,*yr=a[:5];a=a[5:];n=a[0];a=a[1:];keys=tuple(tuple(a[6*i:6*i+6])for i in range(n));assert len(a)==6*n
 M={p:{v for v in range(32)if not rem(tensor(p,v,5),U)}for p in PTS}
 return d,id,(k,U,tuple(K),yc,yp,tuple(yr),keys,M)
def run(z):
 k,U,K,yc,yp,yr,keys,M=z
 H=Counter();wits=[]
 for n in range(7,len(keys)+1):
  for ks in combinations(keys,n):
   if sum(v[3] for v in ks)!=1:continue
   if any(sum(v[:2]==a[:2]for v in ks)>2 for a in ks):continue
   H['subset']+=1
   O=[opts(z,ks,c)for c in range(3)]
   # same local choice; w sum must cover X.
   for oo in product(*O):
    b,g,t,N,R=zip(*oo)
    if sum(b)!=25 or sum(b)-sum(g)<14:continue
    H['budget']+=1
    for rels in product(*R):
     H['map']+=1
     L=Linear();YY,VV=actual_occ(L,z,ks);OO=[occurrences(z,YY,VV,c,N[c])for c in range(3)]
     mus=[emit_colour(L,M,c,OO[c],rels[c])for c in range(3)]
     if not L.solve():H['inconsistent']+=1;continue
     # Count zero image relation components conservatively: at most one per colour when k=1.
     if any(sum(not any(L.reduced(v))for v in mu)>k for mu in mus):H['zero']+=1;continue
     ok,reason=checkforced(L,k,g,b)
     if not ok:H[reason]+=1;continue
     if not crossprice(L,z,ks,b,g,t,YY,VV):H['crossprice']+=1;continue
     H['pass']+=1;wits.append((ks,b,g,t,N,rels,L.n,len(L.B)))
 return H,wits
if __name__=='__main__':
 H=Counter()
 for i,s in enumerate(sorted(set(s.strip() for f in sys.argv[1:]for s in Path(f).read_text().splitlines()if s.startswith('W ')))):
  d,id,z=parse(s);h,w=run(z);H.update(h);H['forms']+=1;H['forms pass']+=bool(w)
  print(i,d,id,z[0],sorted(h.items()),'pass',w,flush=True)
 print('TOTAL',sorted(H.items()))
