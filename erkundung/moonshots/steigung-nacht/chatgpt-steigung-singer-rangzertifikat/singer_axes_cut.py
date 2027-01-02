"""Graded lattice with F4 slopes AND the two coordinate axes; orbit projection inequalities."""
import itertools, numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from collections import Counter
import json
from fractions import Fraction
N=7**7;pw=[7**i for i in range(7)]
def dec(a):return tuple((a//p)%7 for p in pw)
def enc(A):return sum(x*p for x,p in zip(A,pw))
# 0 empty,1..3 nonzero slopes,4 plus axis,5 minus axis,6 full.
def transform(A,d,c,f,s):
 T=[0]*7
 for i,x in enumerate(A):
  if 1<=x<=3:x=1+(((1 if not s else -1)*f*(x-1)+c)%3)
  elif s and x in (4,5):x=9-x
  T[(f*i+d)%7]=x
 return enc(T)
can=np.full(N,-1,dtype=np.int32);reps=[]
for a in range(N):
 if can[a]>=0:continue
 A=dec(a);o={transform(A,d,c,f,s)for d in range(7)for c in range(3)for f in (1,2,4,8,16,32)for s in (0,1)}
 assert min(o)==a; j=len(reps);reps.append(a)
 for x in o:can[x]=j
print('lattice classes',len(reps),flush=True)
P=enc((6,1,2,1,3,3,2));M=enc((0,6,6,1,6,1,1));Q=enc((0,1,2,2,3,1,3))
ixP=can[P];ixM=can[M];ixQ=can[Q]
diam={};cov={};proj={}
for ss in reps:
 A=dec(ss);ext=[]
 for i,x in enumerate(A):
  for y in ((1,2,3,4,5)if x==0 else (6,)if x!=6 else ()):
   u=ss+(y-x)*pw[i];ext.append((i,y,u));cov.setdefault((can[ss],can[u]),(ss,u))
 for (i,y,u),(j,z,v) in itertools.combinations(ext,2):
  w=ss+(6-A[i])*pw[i]if i==j else u+v-ss
  a,b=sorted((can[u],can[v]));c,d=can[ss],can[w]
  diam.setdefault((a,b,c,d),(u,v,ss,w))
 # coordinate projection plus, kernel minus; and vice versa.
 for ax,oth in ((4,5),(5,4)):
  B=enc(ax if x not in (0,oth)else 0 for x in A)
  K=enc(oth if x in (oth,6)else 0 for x in A)
  b1,c=sorted((can[B],can[K])); a=can[ss]
  # if this is a tautology no need
  if a in (b1,c):continue
  proj.setdefault((a,b1,c),(ss,B,K))
print('diamonds',len(diam),'covers',len(cov),'proj',len(proj),flush=True)
rows=[];cols=[];vals=[];b=[];meta=[]
def add(terms,y,m):
 i=len(b);b.append(y);meta.append(m)
 for j,v in terms:rows.append(i);cols.append(j);vals.append(v)
Dkeys=list(diam);DA=np.array(Dkeys,np.int32);seen=np.zeros(len(Dkeys),dtype=bool)
for (a,b1),rep in cov.items():
 add([(b1,1),(a,-1)],1,('cover+',rep));add([(a,1),(b1,-1)],0,('cover-',rep))
for (a,b1,c),rep in proj.items():add([(a,1),(b1,-1),(c,-1)],0,('proj',rep))

obj=np.zeros(len(reps));obj[ixP]=-1;obj[ixM]=1
for step in range(50):
 A=coo_matrix((vals,(rows,cols)),shape=(len(b),len(reps))).tocsr()
 res=linprog(obj,A_ub=A,b_ub=np.array(b),bounds=[(0,None)]*len(reps),method='highs')
 print('round',step,'opt',res.fun,'cuts',int(seen.sum()),flush=True)
 V=res.x[DA[:,0]]+res.x[DA[:,1]]-res.x[DA[:,2]]-res.x[DA[:,3]]
 inds=np.flatnonzero((V>1e-8)&~seen)
 if not len(inds):break
 # add most violated; all if manageable
 inds=inds[np.argsort(-V[inds])[:10000]]
 for i in inds:
  a,b1,c,d=Dkeys[i];add([(a,1),(b1,1),(c,-1),(d,-1)],0,('diamond',diam[Dkeys[i]]));seen[i]=True

print('optimum',res.fun,res.message,flush=True)
cert=[]
for j,x in enumerate(res.ineqlin.marginals):
 if x<-1e-8:cert.append((str(Fraction(float(-x)).limit_denominator(100000)),meta[j],b[j]))
lower=[(str(Fraction(float(x)).limit_denominator(100000)),reps[i])for i,x in enumerate(res.lower.marginals)if x>1e-8]
print('certificate constraints',len(cert),'lower',len(lower),'delta coefficients',[(x,m)for x,m,b1 in cert if m[0] in ('M','Q')],flush=True)
json.dump({'P':P,'M':M,'Q':Q,'cert':cert,'lower':lower,'opt':str(Fraction(float(-res.fun)).limit_denominator(100000))},open('singer_axes_cut_cert.json','w'))
