"""Full 5^7 graded F4-line lattice, canonical under Singer shifts, phases and Frobenius."""
import itertools, numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix, coo_matrix
from collections import Counter
N=5**7
pow5=[5**i for i in range(7)]
def dec(a):return tuple((a//p)%5 for p in pow5)
def enc(A):return sum(x*p for x,p in zip(A,pow5))
# digits: 0=empty, 4=full, 1..3 nonzero projective slopes F4^*
def transform(A,d,c,f):
 T=[0]*7
 for i,x in enumerate(A):
  T[(f*i+d)%7]=1+((f*(x-1)+c)%3) if 1<=x<=3 else x
 return enc(T)
can=[-1]*N;reps=[]
for a in range(N):
 if can[a]>=0:continue
 A=dec(a);o={transform(A,d,c,f)for d in range(7)for c in range(3)for f in (1,2,4,8,16,32)}
 b=min(o);assert b==a
 j=len(reps);reps.append(a)
 for x in o:
  assert can[x] in (-1,j)
  can[x]=j
print('lattice classes',len(reps),flush=True)
def dim(A):return sum(0 if x==0 else 2 if x==4 else 1 for x in A)
P=enc((4,1,2,1,3,3,2));M=enc((0,4,4,1,4,1,1));Q=enc((0,1,2,2,3,1,3))
ixP=can[P];ixM=can[M];ixQ=can[Q]
# canonical diamonds and covers, retaining one explicit representative
diam={};cov={}
for s in reps:
 A=dec(s);ext=[]
 for i,x in enumerate(A):
  for y in ((1,2,3)if x==0 else (4,)if x!=4 else ()):
   u=s+(y-x)*pow5[i];ext.append((i,y,u))
   cov.setdefault((can[s],can[u]),(s,u))
 for (i,y,u),(j,z,v) in itertools.combinations(ext,2):
  w=s+(4-A[i])*pow5[i]if i==j else u+v-s
  a,b=sorted((can[u],can[v]));c,d=can[s],can[w]
  diam.setdefault((a,b,c,d),(u,v,s,w))
print('diamonds',len(diam),'covers',len(cov),flush=True)
# solve, upper f<=rankS, lower f>=0. M,Q fixed0 for delta=0.
rows=[];cols=[];vals=[];b=[];meta=[]
def add(terms,y,m):
 i=len(b);b.append(y);meta.append(m)
 for j,v in terms:rows.append(i);cols.append(j);vals.append(v)
for (a,b1,c,d),rep in diam.items():add([(a,1),(b1,1),(c,-1),(d,-1)],0,('diamond',rep))
for (a,b1),rep in cov.items():
 add([(b1,1),(a,-1)],1,('cover+',rep))
 add([(a,1),(b1,-1)],0,('cover-',rep))
add([(ixM,1),(ixQ,-1)],0,('MQ',M)) if False else None
# no fixed M/Q; optimize relative rank
obj=np.zeros(len(reps));obj[ixP]=-1;obj[ixM]=1
A=coo_matrix((vals,(rows,cols)),shape=(len(b),len(reps))).tocsr()
res=linprog(obj,A_ub=A,b_ub=np.array(b),bounds=[(0,None)]*len(reps),method='highs')
print('optimum',res.fun,res.message,flush=True)
np.savez('singer_rel_primal.npz',reps=np.array(reps),x=res.x)
from fractions import Fraction
from json import dump
cert=[]
for j,x in enumerate(res.ineqlin.marginals):
 if x<-1e-8:cert.append((str(Fraction(float(-x)).limit_denominator(100000)),meta[j],b[j]))
lower=[(str(Fraction(float(x)).limit_denominator(100000)),reps[i])for i,x in enumerate(res.lower.marginals)if x>1e-8]
print('certificate constraints',len(cert),'lower',len(lower),'delta coefficients',[(x,m)for x,m,b1 in cert if m[0] in ('M','Q')],flush=True)
dump({'P':P,'M':M,'Q':Q,'cert':cert,'lower':lower},open('singer_rel_cert.json','w'))
