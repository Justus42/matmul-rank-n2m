import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from quot import *
from normgap import allmaps,details
from functools import lru_cache
def cutmaps(d,ker):
    Ls=[basis(L)for L in subs(tuple(1<<j for j in range(d)))]
    f=lambda j: 2*j-1 if j<=11 else {12:22,13:24,14:27}[j]
    out=[]
    for L in Ls:
      target=27-f(ker+len(L))
      if target<=0:continue
      # expanded across 9 scalar right components
      def project(v,L=L):return sum(rem((v>>(a*d))&((1<<d)-1),L)<<(a*d)for a in range(9))
      out.append((L,target,project))
    return out
def local_occ(Y,ks,V,c):
 yc=[0 if not p else 1 if not q else 2 for p,q,*_ in Y]
 vis=[j for j in range(2)if yc[j]!=c]
 P=defaultdict(set);allocc=[]
 for j in vis:
  p,q,x,y=Y[j];z=(p,q,p^q)[c];w=(x,y,x^y)[c]
  t=1<<j;P[t].add(z);allocc.append((t,z,w))
 for p,q,l in ks:
  x,y,_=V[p,q,l];z=(p,q,p^q)[c];w=(x,y,x^y)[c]
  t=sum(1<<j for j in vis if l>>j&1)
  if t:P[t].add(z);allocc.append((t,z,w))
 N=basis(t for t,L in P.items()if len(L)>1);C=coords(N);r=len(N)
 sig=tuple(sum(1<<p for p in P.get(t,set()))for l in range(1,1<<r)for t in [next(t for t,k in C.items()if k==l)])
 return r,sig,tuple((C[t],P,w)for t,P,w in allocc if t in C)
@lru_cache(None)
def geom(S):
 w=1 if len(S)==1 else len(S)-1
 rights=[1] if len(S)==1 else [1<<i for i in range(w)]+[(1<<w)-1]
 B=basis(tensor(p,x,w)for p,x in zip(S,rights));Q=basis(rem(1<<a,B)for a in range(3*w));C=coords(Q)
 return w,len(Q),{p:{C[rem(tensor(p,x,w),B)]:x for x in range(1<<w)}for p in PTS}
@lru_cache(None)
def mapforms(r,sig,S):
 d,al,ns=details(S);_,_,lift=geom(S)
 _,space=mapspace(r,sig,(d,{p:null(al[p],d)for p in PTS}))
 return d,space,lift
@lru_cache(None)
def glcheck(d,occ,W,g):
 r,sig,occ=occ
 if not r:return True
 h=len(occ);target=sum(rem(x,W[p-1])<<(d*i)for i,(l,p,x)in enumerate(occ));columns=[]
 forced=set(range(1,1<<r))
 for R in PTS:
  dd,space,lf=mapforms(r,sig,(R,))
  forced={l for l in forced if not any(ev(z,l,dd)for z in space)}
  for z in space:
   b=[(p!=R and bool(lf[p][ev(z,l,dd)]))for l,p,x in occ]
   for w in W[R-1]:
    columns.append(sum((rem(w,W[p-1]) if v else 0)<<(d*i)for i,(v,(l,p,x))in enumerate(zip(b,occ))))
 B=basis(columns)
 if g==0:return not forced and not rem(target,B)
 # Relation block: same actual map for all occurrences, one common right relation.
 for S in REL:
  wd,dd,lf=geom(S)
  _,maps,_=allmaps(r,sig,S)
  for z in maps:
   if any(not ev(z,l,dd)for l in forced):continue
   lift=[lf[p][ev(z,l,dd)] for l,p,x in occ]
   C=list(B)
   for j,R in enumerate(S):
    for w in W[R-1]:
     v=w<<(d*h) # sum w_R=0; carry all right coordinates
     if j<wd:v^=sum((rem(w,W[p-1])if a>>j&1 else 0)<<(d*i)for i,(a,(l,p,x))in enumerate(zip(lift,occ)))
     C.append(v)
   if not rem(target,basis(C)):return True
 return False
def pairterms(P,v,c,d):
 b=tensor(P,v,d)
 for p,q,x,y in product((0,P),(0,P),(0,v),(0,v)):
  if not(p or q)or not(x or y):continue
  if (tensor(p,x,d),tensor(q,y,d),tensor(p^q,x^y,d))==tuple(b if c==a else 0 for a in range(3)):yield prodv(p,q,x,y,d)
def scan(i,z,rows):
 J,Uq,d,Q,E,Y,V=data(z);ker=14-d;H=Counter();witness=[];cuts=cutmaps(d,ker)
 RHS=[tau(a,1<<j,d)for a in (1,2,4)for j in range(d)]
 for ks,ch in rows:
  F=forced(ks,V);A=options(E,F);H['subsets']+=1
  for shape in product(*A):
   H['mask']+=1
   W=[[()for _ in PTS]for c in range(3)]
   for c,P,B in shape:W[c][P-1]=basis(Q[tensor(P,v,5)]for v in B)
   bs=[basis(tensor(P,v,d)for P,B in zip(PTS,W[c])for v in B)for c in range(3)]
   bsum=basis(x for a in bs for x in a)
   vb=basis((*[tensor(1<<c,b,3*d)for c in range(3)for b in bs[c]],*(path(*y,d)for y in Y)))
   if any(rank(pr(v)for v in vb)<t for L,t,pr in cuts):H['slice']+=1;continue
   ok=True
   for c in range(3):
    yc=[0 if not p else 1 if not q else 2 for p,q,*_ in Y]
    yr=[(x,y,x^y)[c]for p,q,x,y in Y];YP=[p or q for p,q,*_ in Y]
    WW=basis((*[v for a in W[c]for v in a],*(yr[j]for j in range(2)if yc[j]!=c)))
    inv=[tensor(YP[j],yr[j],d)for j in range(2)if yc[j]==c]
    if rank((*bsum,*inv,*(tensor(a,v,d)for a in (1,2,4)for v in WW)))!=3*d:ok=False;break
   if not ok:H['colour']+=1;continue
   # Use the same projected choices for all active keys, Y and potentially all inactive slots.
   inact=[];ec=[]
   for p,q in FR2:
    for v in set(E[p])&set(E[q])&set(E[p^q]):
     if not v:continue
     x,y,w=[Q[tensor(P,v,5)]for P in (p,q,p^q)]
     if all(not rem(a,W[c][P-1])for c,(a,P)in enumerate(((x,p),(y,q),(w,p^q)))):
      inact.append(prodv(p,q,x,y,d));ec.append(tensor(q,x,d))
   Yprod=[prodv(*y,d)for y in Y];psi=[tensor(q,x^y,d)for p,q,x,y in Y]
   act=[];ac=[]
   for p,q,l in ks:
    x,y,_=V[p,q,l];act.append(prodv(p,q,x,y,d));ac.append(tensor(q,x^y,d)^reduce(xor,(psi[j]for j in range(2)if l>>j&1),0))
   if rank((*bsum,*ec,*ac))!=3*d:H['cross']+=1;continue
   rr=basis((*Yprod,*act,*inact,*(t for c in range(3)for P,B in zip(PTS,W[c])for v in B for t in pairterms(P,v,c,d))))
   if any(rem(a,rr)for a in RHS):H['brent']+=1;continue
   H['preGL']+=1
   oo=[local_occ(Y,ks,V,c)for c in range(3)]
   good=[(b,g)for b,g in ch if all(glcheck(d,oo[c],tuple(W[c]),g[c])for c in range(3))]
   if not good:H['GL coupled']+=1;continue
   H['pass']+=1;witness.append((ks,tuple(good),shape))
 return H,witness
if __name__=='__main__':
 for i,z,rows in byform():
  if z[1]!=1:continue
  h,w=scan(i,z,rows);print(i,sorted(h.items()),'first',w[:1],flush=True)
 print('CACHE',glcheck.cache_info())
