#!/usr/bin/env python3
"""Cubic Brent pencil: binary specialization defect controls moving kernel."""
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from night import *
def pencil(T,m):
 # Matrix domain A⊗X (3m), codomain A⊗C (9m). Four degree-3 coefficients.
 M=[[]for _ in range(4)]
 for i in range(3):
  for k in range(m):
   vals=[[0]*3 for _ in range(4)]
   for a,b,w in T:
    x=av(a,1);y=av(a,2);p=bp(b,m,1)>>k&1;q=bp(b,m,2)>>k&1
    xi=x>>i&1;yi=y>>i&1
    for j in range(3):
     xj=x>>j&1;yj=y>>j&1
     coeff=(xi*xj*p,xi*xj*q^(xi*yj^yi*xj)*p,(xi*yj^yi*xj)*q^yi*yj*p,yi*yj*q)
     for l,v in enumerate(coeff):
      if v:vals[l][j]^=w
   for l in range(4):M[l].append(sum(w<<(3*m*j)for j,w in enumerate(vals[l])))
 # Check diagonal embedding in mixed coefficients and null in pure coefficients.
 for i in range(3):
  for k in range(m):
   for j in range(4):
    assert (M[j][i*m+k]>>(3*m*i)&((1<<(3*m))-1))==(1<<(i*m+k) if j in (1,2)else 0)
 A=M[0];B=M[3];C=[a^b^c^d for a,b,c,d in zip(*M)]
 # fixed common kernel of all four coefficients
 def stack(cols):return [sum(w<<(9*m*j)for j,w in enumerate(v))for v in zip(*cols)]
 K0=kernel(stack(M));Kstar=kernel(M[1])
 # exact identity using all degree-coefficients and rank of difference from fixed star
 assert rank(stack([A,B,C,M[1]]))==rank(stack(M))
 # all 3 binary specialization ranks and exact fixed-core dimension
 h=[rank(S)for S in (A,B,C)]
 assert len(Kstar)-len(K0)<=sum(h)
 return M,tuple(h),len(Kstar),len(K0)
def main():
 for n in NAMES:
  T=load(n);brent(T,16);M,h,kstar,k0=pencil(T,16)
  assert h==(0,0,0) and k0==kstar==17
  print(n,'binary h, star kernel, fixed kernel',h,kstar,k0)
 T=load('s0');a,b,w=T[61];a1=27;a2=a^a1;assert a==32 and a2==59
 S=T[:61]+[(a1,b,w),(a2,b,w)]+T[62:];brent(S,16)
 M,h,kstar,k0=pencil(S,16)
 print('actual nonminimal A-split',h,kstar,k0)
 assert sum(h)>0
 T=[tuple(x)for x in json.load(open('coupled246.json'))[3]];brent(T,32)
 M,h,kstar,k0=pencil(T,32)
 print('actual coupled 246er',h,kstar,k0)
if __name__=='__main__':main()
