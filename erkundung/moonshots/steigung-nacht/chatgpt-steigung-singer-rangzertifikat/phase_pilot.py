from functools import lru_cache
import itertools, numpy as np
from collections import Counter
from scipy.optimize import linprog
# scalar state -2 empty,-1 full,0..2 slope F4 exponents times21. weight p*7+w.
P=(-1,0,1,0,2,2,1) # canonical actual ratios from previous
# actual P slope exponents maybe normalized relative actual M; see singer_lattice: P canonical subtract first; need real codes from singer_transfer.
from scalar import *
LOG={poww(2,i):i for i in range(63)}
def code(F):
 ret=[]
 for w in range(7):
  b=base(coeff(F,w));r=len(b)
  ret.append(-2 if r==0 else -1 if r==2 else LOG[val(next(iter(b.values())),0)])
 return tuple(ret)
PC=code(P);MC=code(M);QC=code(Q);PB=code([pm(f,f)for f in P])
print('actual exponents',PC,MC,QC,PB)
def at(A,p):return tuple(A[w]if phase==p else -2 for phase in range(3)for w in range(7))
def dim(A):return sum(0 if x==-2 else 2 if x==-1 else 1 for x in A)
def meet(A,B):return tuple(x if x==y or y==-1 else y if x==-1 else -2 for x,y in zip(A,B))
def join(A,B):return tuple(x if x==y or y==-2 else y if x==-2 else -1 for x,y in zip(A,B))
def transform(A,d0,d1,c,f=1,s=0):
 T=[-2]*21
 for p in range(3):
  for w in range(7):
   v=A[p*7+w]
   T[((f*p+d0)%3)*7+(f*w+d1)%7]=(((-1 if s else 1)*f*v+c)%63 if v>=0 else v)
 return tuple(T)
@lru_cache(None)
def can(A):
 C=[]
 for f in (1,2,4,8,16,32):
  for d0 in range(3):
   for d1 in range(7):
    for s in (0,1):
     T=transform(A,d0,d1,0,f,s);k=next((x for x in T if x>=0),0)
     C.append(tuple((x-k)%63 if x>=0 else x for x in T))
 return min(C)
# phase1 P, phase2 Pb; F phase2 Q + phase0 M.
S=can(join(at(PC,1),at(PB,2)))
F=can(join(at(QC,2),at(MC,0)))
P1=can(at(PC,1));M0=can(at(MC,0));Q2=can(at(QC,2))
@lru_cache(None)
def orbit(A):
 # slope exponents of all initial codes live in subgroup 21, only align relative scalars in subgroup.
 return list({transform(A,d0,d1,c,f,s)for d0 in range(3)for d1 in range(7)for c in (0,21,42)for f in (1,2,4,8,16,32)for s in (0,1)})
OF=orbit(F);OS=orbit(S);OP=orbit(P1);OM=orbit(M0)
@lru_cache(None)
def ub(A):return dim(A)-max(dim(meet(A,B))for B in OF)
print('orbit sizes',list(map(len,(OF,OS,OP,OM))), 'S bound',ub(S),flush=True)
CP={S,F,P1,M0,Q2};ineq=set()
for T in (S,P1):
 h=Counter()
 for B in orbit(T):
  I=can(meet(T,B));J=can(join(T,B));h[ub(I)+ub(J)]+=1
  if ub(I)+ub(J)<=2*ub(T):
   ineq.add((T,T,I,J));CP.update((I,J))
 print('self',dim(T),h,flush=True)
print('initial',len(CP),len(ineq))
for step in range(3):
 NEW=set()
 for A in list(CP):
  if dim(A)<3 or dim(A)>35:continue
  if ub(A)<1 and A not in (S,P1):continue
  for T in (S,P1):
   for B in orbit(T):
    I=can(meet(A,B));J=can(join(A,B))
    if A==I or A==J:continue
    if ub(I)+ub(J)>ub(A)+ub(T)-1:continue
    ineq.add((A,T,I,J));NEW.update((I,J))
 CP.update(NEW);print('step',step,'CP',len(CP),'ineq',len(ineq),flush=True)
 if len(CP)>10000:break
 from scipy.sparse import lil_matrix
 C=sorted(CP);idx={x:i for i,x in enumerate(C)}
 A=lil_matrix((len(ineq),len(C)))
 for i,(X,Y,I,J) in enumerate(ineq):
  for t,v in [(X,1),(Y,1),(I,-1),(J,-1)]:A[i,idx[t]]+=v
 obj=np.zeros(len(C));obj[idx[S]]=-1
 # also P relative bound from VII (M full)
 bounds=[(0,23/17 if x==P1 else ub(x))for x in C]
 res=linprog(obj,A_ub=A.tocsr(),b_ub=np.zeros(len(ineq)),bounds=bounds,method='highs')
 print('optimum S',res.fun,res.message,flush=True)
