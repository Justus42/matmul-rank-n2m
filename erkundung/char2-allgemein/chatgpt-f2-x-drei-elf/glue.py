import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pureforce import *
from normgap import allmaps
from qglue import geom,mapforms
from functools import lru_cache
def const(v,d=5):return tuple((v>>j)&1 for j in range(d))
def xorv(*vs):return tuple(reduce(xor,L,0)for L in zip(*vs))
def ten(p,v):return tuple(q if p>>a&1 else 0 for a in range(3)for q in v)
def mulbit(a,v):return v if a else (0,)*len(v)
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
  # Span of group vectors whose complete variable part cancels.
  R={}
  for v in W:
   x=self.reduced(v);code=sum((w>>1)<<(self.n*j)for j,w in enumerate(x));k=bits(w&1 for w in x)
   while code:
    i=code.bit_length()-1
    if i not in R:R[i]=(code,k);break
    y,z=R[i];code^=y;k^=z
   if not code:yield k
def actual_occ(L,Y,V,M,ks):
 # Shared 4 visible Y shift choices plus one shared nu per active key.
 yy=[]
 for p,q,x,y in Y:
  c=0 if not p else 1 if not q else 2;P=p or q
  raw=[const(x,15),const(y,15),const(x^y,15)];vis=[j for j in range(3)if j!=c]
  sh=[None]*3
  for j in vis:sh[j]=ten(P,L.var(basis(M[P])))
  sh[c]=xorv(*(sh[j]for j in vis))
  yy.append((p,q,tuple(xorv(a,b)for a,b in zip(raw,sh))))
 vv=[]
 for p,q,l in ks:
  _,_,_,_,_,x,y=next(t for t in V if t[:3]==(p,q,l))
  nu=L.var(basis(set(M[p])&set(M[q])))
  vv.append((p,q,l,(xorv(const(x,15),ten(p,nu)),xorv(const(y,15),ten(q,nu)),xorv(const(x^y,15),ten(p^q,nu)))))
 return yy,vv
def occurrences(Y,V,c,t):
 vis=[j for j,(p,q,x)in enumerate(Y)if (p,q,p^q)[c]]
 occ=[]
 for j in vis:
  p,q,x=Y[j];occ.append((1<<j,(p,q,p^q)[c],x[c]))
 for p,q,l,x in V:
  ll=sum(1<<j for j in vis if l>>j&1);occ.append((ll,(p,q,p^q)[c],x[c]))
 # closure on each point. We retain all actual occurrences; virtual sums
 # yield necessary nontrans representatives with the SAME rights.
 for p in PTS:
  o=[(l,x)for l,P,x in occ if p==P and l]
  for (a,x),(b,y)in combinations(o,2):
   if a!=b:occ.append((a^b,p,xorv(x,y)))
 N=basis(l for l in set(a for a,_,_ in occ if a)if len({p for a,p,_ in occ if a==l})>1)
 # On a branch with t=0 every label has its entire right content in W_c.
 if t==0:N=basis(1<<j for j in vis)
 C=coords_label(N);r=len(N)
 sig=tuple(sum(1<<p for p in {p for a,p,x in occ if a==l})for i in range(1,1<<r)for l in [next(a for a,k in C.items()if k==i)])
 # Same-point differences of equal labels are pure even if transverse.
 extra=[]
 for p in PTS:
  for a in set(l for l,P,x in occ if p==P and l):
   xs=[x for l,P,x in occ if p==P and l==a]
   extra.extend((0,p,xorv(xs[0],x))for x in xs[1:])
 # Full transverse coset with t=1: all same P by the price+closure check.
 # Differences of distinct coset labels were added above as virtual sums.
 occ+=extra
 occ=tuple(dict.fromkeys((C[l],p,x)for l,p,x in occ if l in C))
 return r,sig,occ
@lru_cache(None)
def relation_maps(r,sig,g):
 if g==0:return (None,)
 if r==0:return (None,) # relaxation: gap 1 but no constrained label
 forced=set(range(1,1<<r))
 for R in PTS:
  d,space,lf=mapforms(r,sig,(R,));forced={l for l in forced if not any(ev(z,l,d)for z in space)}
 opts=[]
 for S in REL:
  wd,d,lf=geom(S);_,allm,_=allmaps(r,sig,S)
  for z in allm:
   if not any(not ev(z,l,d)for l in forced):opts.append((S,z))
 return tuple(opts)
def emit_colour(L,M,c,occ,rel):
 r,sig,occ=occ
 triv=[]
 for R in PTS:
  d,space,lf=mapforms(r,sig,(R,))
  for z in space:
   # One coefficient vector for each linear map basis direction.
   # It is an actual vector in the point group, no independent choice per label.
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
def checkforced(L,k,g):
 F=[[basis(L.forced(a))for a in W]for W in L.F]
 for c in range(3):
  n=sum(map(len,F[c]))
  if n-rank(tensor(P,v,5)for P,B in zip(PTS,F[c])for v in B)>g[c]+k:return False,'right rank'
 O=[]
 for P in PTS:
  X=[F[c][P-1]for c in range(3)];o=sum(map(len,X))-rank(v for B in X for v in B)
  if o>k:return False,'point overlap'
  O.extend([P]*o)
 if len(O)>3*k or k==1 and rank(O)!=len(O):return False,'joint overlap'
 return True,None
def solve(i,z,ks,b,g,limit=None):
 _,U,M,S,I,SI,Y,V,bad,K=make(z[1]+1,*z[2:7]);ok,info=checkclosed(Y,ks,b,g);assert ok
 H=Counter();wit=None
 for ts in product(*(range(tm,tt+1)for tm,tt,r,sig in info)):
  L0=Linear();YY,VV=actual_occ(L0,Y,V,M,ks);OO=[occurrences(YY,VV,c,ts[c])for c in range(3)]
  opts=[relation_maps(r,sig,g[c])for c,(r,sig,occ)in enumerate(OO)]
  for rels in product(*opts):
   H['map']+=1
   L=Linear();YY,VV=actual_occ(L,Y,V,M,ks);OO=[occurrences(YY,VV,c,ts[c])for c in range(3)]
   mus=[emit_colour(L,M,c,OO[c],rel)for c,rel in enumerate(rels)]
   if not L.solve():H['inconsistent']+=1;continue
   if sum(not any(L.reduced(v))for mu in mus for v in mu)>z[1]:H['zero']+=1;continue
   ok,reason=checkforced(L,z[1],g)
   if not ok:H[reason]+=1;continue
   H['pass']+=1;wit=(rels,ts,L.n,len(L.B),tuple(tuple(tuple(L.forced(a))for a in W)for W in L.F))
   # Only decision for row: at least one passing map.
   return H,wit
 return H,wit
if __name__=='__main__':
 H=Counter()
 for i,z,rows in byform():
  if z[1]!=1:continue
  n=0
  for ks,ch in rows:
   good=[]
   _,U,M,S,I,SI,Y,V,bad,K=make(z[1]+1,*z[2:7])
   for b,g in ch:
    if not checkclosed(Y,ks,b,g)[0]:continue
    h,w=solve(i,z,ks,b,g);H.update(h)
    print('ROW',i,ks,b,g,sorted(h.items()),w,flush=True)
    if w:good.append((b,g))
   n+=bool(good)
  print('FORM',i,n,flush=True)
 print('TOTAL',sorted(H.items()))
