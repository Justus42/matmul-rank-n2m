from ext4def2 import *
import numpy as np
from scipy.optimize import linprog
from fractions import Fraction
from math import lcm
def flats(T,U,z):
 P=piv(U);w=32 if z==1 else 48;other=48 if z==1 else 32
 V=[lift(red(t[0],P),t[z],w) for t in T]
 return basis([combvec(V,sum(((t[3-z]>>k)&1)<<i for i,t in enumerate(T)))for k in range(other)])
def tight_rows(T,F):
 A=sorted(F-{0});n=len(T);orig=[sum(t[0]==a for t in T)for a in A]
 cons=[];S={frozenset({0})}
 for d in range(len(F).bit_length()-1):
  for U in sorted(S,key=lambda x:tuple(sorted(x))):
   c=tuple(int(a not in U) for a in A);r=sum(x*y for x,y in zip(c,orig))
   T0=[t for t in T if t[0] not in U]
   V1=flats(T0,U,1) if rk([t[2] for t in T0])==r else None
   V2=flats(T0,U,2) if rk([t[1] for t in T0])==r else None
   if V1 is not None and len(V1)!=r:V1=None
   if V2 is not None and len(V2)!=r:V2=None
   if V1 is not None or V2 is not None:cons.append((U,c,r,V1,V2))
  S={frozenset(set(W)|{x^v for x in W})for W in S for v in A if v not in W}
 return cons
def balanced(rows,A,n):
 C=np.array([r[1] for r in rows]).T
 weights=[];uncovered=set(range(len(rows)))
 while uncovered:
  c=np.array([-int(i in uncovered) for i in range(len(rows))])
  sol=linprog(c,A_ub=C,b_ub=np.ones(len(A)),A_eq=np.array([[r[2] for r in rows]]),b_eq=[n],bounds=(0,None),method='highs')
  if not sol.success or -sol.fun<1e-8:break
  w=[Fraction(float(x)).limit_denominator(10000)for x in sol.x]
  def valid(w):
   return all(x>=0 for x in w) and all(sum(w[j]*rows[j][1][i]for j in range(len(rows)))<=1 for i in range(len(A))) and sum(w[j]*rows[j][2]for j in range(len(rows)))==n
  if not valid(w):
   # Recover rational basic solution from its tight inequalities, not floating weights.
   import sympy as sp
   J=[j for j,x in enumerate(sol.x)if x>1e-8]
   I=[i for i in range(len(A))if abs((C@sol.x)[i]-1)<1e-7]
   matrix=sp.Matrix([[rows[j][1][i]for j in J]for i in I]+[[rows[j][2]for j in J]])
   b=sp.Matrix([1]*len(I)+[n])
   try:
    x,pars=matrix.gauss_jordan_solve(b)
    if pars.rows:break
    w=[Fraction(0)]*len(rows)
    for j,u in zip(J,x):w[j]=Fraction(int(u.p),int(u.q))
   except ValueError:break
   if not valid(w):break
  hit={i for i in uncovered if w[i]}
  assert hit
  uncovered-=hit
  weights.append(w)
 if not weights:return []
 w=[sum(x)for x in zip(*weights)]
 d=lcm(*(x.denominator for x in w));return [int(x*d)for x in w]
def run(T,F):
 A=sorted(F-{0});rows=tight_rows(T,F);w=balanced(rows,A,len(T))
 if not w:return None
 B={a:{z:[1<<i for i in range(32 if z==1 else 48)]for z in [1,2]}for a in A}
 for (U,c,r,V1,V2),wi in zip(rows,w):
  if not wi:continue
  for a in A:
   if a in U:continue
   b=red(a,piv(U))
   for z,V in ((1,V1),(2,V2)):
    if V is None:continue
    D=piv(V);R=B[a][z];W=32 if z==1 else 48
    B[a][z]=[combvec(R,k)for k in ker([red(lift(b,x,W),D)for x in R])]
 d=sum(w[j]*rows[j][2] for j in range(len(rows)))//len(T)
 for i,a in enumerate(A):
  if sum(w[j]*rows[j][1][i]for j in range(len(rows)))<d:B[a]={1:[],2:[]}
 old={a:{z:basis([t[z]for t in T if t[0]==a])for z in (1,2)}for a in A}
 assert all(not red(x,piv(B[a][z]))for a in A for z in [1,2]for x in old[a][z])
 excess=tuple((a,tuple(len(B[a][z])-len(old[a][z])for z in [1,2]))for a in A if any(len(B[a][z])!=len(old[a][z]) for z in [1,2]))
 # exact linear independence of possible slice matrices in new factor spaces
 # lift(x,y,48) iterates only 6 rows! fix:
 V=[lift(a,sum(y<<(i*48)for i in range(32)if x>>i&1),32*48)for a in A for x in B[a][1]for y in B[a][2]]
 # original target inside this direct sum and if independent, all slice matrices unique.
 return len(rows),sum(x>0 for x in w),excess,(len(V),rk(V)),w
if __name__=='__main__':
 T=load('s0');F={0,1,2,3,8,9,10,11,32,33,34,35,40,41,42,43};print(run([t for t in T if t[0] in F],F))
