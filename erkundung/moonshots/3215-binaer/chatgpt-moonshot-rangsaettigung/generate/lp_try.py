from ext4def2 import *
import numpy as np
from scipy.optimize import linprog
def proj_rank(T,F,U,z):
 P=piv(U);w=32 if z==1 else 48;other=48 if z==1 else 32
 # literal flatten
 V=[lift(red(a,P),t[z],w) for t in T for a in [t[0]]]
 return rk([combvec(V,sum(((t[3-z]>>k)&1)<<i for i,t in enumerate(T)))for k in range(other)])
def lp(T,F):
 A=sorted(F-{0});n=len(T);orig=[sum(t[0]==a for t in T)for a in A]
 cons=[];rhs=[];stats=Counter();sat=[]
 S={frozenset({0})}
 for d in range(4):
  for U in S:
   r=max(proj_rank(T,F,U,1),proj_rank(T,F,U,2))
   c=[int(a in U) for a in A];cons.append(c);rhs.append(n-r);diff=n-r-sum(x*y for x,y in zip(c,orig));stats[d,diff]+=1
   if not diff:sat.append(c)
  S={frozenset(set(W)|{x^v for x in W})for W in S for v in A if v not in W}
 rr=linprog([-1]*len(A),A_ub=cons,b_ub=rhs,bounds=(0,None),method='highs')
 # exact sum = n; optimize per coordinate
 low=[];high=[]
 for i in range(len(A)):
  c=[int(j==i)for j in range(len(A))]
  r=linprog(c,A_ub=cons,b_ub=rhs,A_eq=[[1]*len(A)],b_eq=[n],bounds=(0,None),method='highs');assert r.success
  s=linprog([-x for x in c],A_ub=cons,b_ub=rhs,A_eq=[[1]*len(A)],b_eq=[n],bounds=(0,None),method='highs');assert s.success
  low.append(r.fun);high.append(-s.fun)
 print('counts',orig,'LP width',[(a,x,round(l,3),round(h,3))for a,x,l,h in zip(A,orig,low,high)if abs(h-l)>1e-6], 'tight',len(sat),stats)
if __name__=='__main__':
 T=load('s0');F={0,1,2,3,8,9,10,11,32,33,34,35,40,41,42,43};lp([t for t in T if t[0] in F],F)
