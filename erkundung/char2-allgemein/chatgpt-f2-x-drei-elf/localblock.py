import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from glue import *
def emit_full(L,M,c,occ,rel):
 r,sig,occ=occ;triv=[];Rmus={}
 for R in PTS:
  d,space,lf=mapforms(r,sig,(R,))
  for z in space:triv.append((R,d,z,lf,L.group(c,R,M)))
 RR=None
 if rel is not None:
  S,z=rel;wd,d,lf=geom(S);mu=[L.group(c,R,M)for R in S]
  L.equate(*(ten(R,v)for R,v in zip(S,mu)));RR=(S,z,wd,d,lf,mu);Rmus=dict(zip(S,mu))
 D={}
 for l,P,right in occ:
  alpha=L.group(c,P,M);pieces=[right,ten(P,alpha)];F=[const(0)for _ in PTS];F[P-1]=alpha
  if l:
   for R,d,z,lf,v in triv:
    if P!=R and lf[P][ev(z,l,d)]:
     pieces.append(ten(R,v));F[R-1]=xorv(F[R-1],v)
   if RR is not None:
    S,z,wd,d,lf,mu=RR;a=lf[P][ev(z,l,d)];pieces.extend(ten(S[j],v)for j,v in enumerate(mu[:wd])if a>>j&1)
  L.equate(*pieces);D[l,P,right]=tuple(F)
 return D,Rmus
def blockdata(L,M,Y,V,c,t,rel,occ):
 D,Rmus=emit_full(L,M,c,occ,rel)
 vis=[j for j,(p,q,x)in enumerate(Y)if (p,q,p^q)[c]]
 yy=[(1<<j,(p,q,p^q)[c],x[c])for j,(p,q,x)in enumerate(Y)if j in vis]
 vv=[(sum(1<<j for j in vis if l>>j&1),(p,q,p^q)[c],X[c])for p,q,l,X in V]
 # local N from actual occurrences with t=0 / closure (not coordinate labels in occ)
 ps=defaultdict(set)
 for l,P,x in yy+vv:
  if l:ps[l].add(P)
 for P in PTS:
  S=span(basis(l for l,a in ps.items()if P in a))
  for l in S-{0}:ps[l].add(P)
 N=basis(l for l,P in ps.items()if len(P)>1)
 if t==0:N=basis(1<<j for j in vis)
 C=coords_label(N);assert len(N)==occ[0]
 trans=next(((l,P,x)for l,P,x in yy+vv if l not in C),None)
 def dec(o):
  l,P,x=o
  if l in C:return D[C[l],P,x]
  # Here each surviving nonzero coset has t=1 and one common point, or
  # only one visible label. Take the common right representative.
  a,Q,y=trans
  assert P==Q and l^a in C
  if (l,P,x)==trans:return tuple(const(0)for _ in PTS)
  return D[C[l^a],P,xorv(x,y)]
 yc={j:dec((1<<j,(p,q,p^q)[c],x[c]))for j,(p,q,x)in enumerate(Y)if j in vis}
 Vc=[dec(o)for o in vv]
 yy0={j:p if c==1 else q for j,(p,q,x)in enumerate(Y)}
 block=[]
 for (p,q,l,X),G in zip(V,Vc):
  p0=p if c==1 else q
  block.append(tuple(xorv(ten(p0,v),*(ten(yy0[j],yc[j][P-1])for j in vis if l>>j&1))for P,v in zip(PTS,G)))
 return block,Rmus
