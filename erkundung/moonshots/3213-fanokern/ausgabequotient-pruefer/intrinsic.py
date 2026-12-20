from source import *
from itertools import combinations
def bs(W):
 B={}
 for v in W:
  while v:
   p=v.bit_length()-1
   if p not in B:B[p]=v;break
   v^=B[p]
 return B
def red(x,B):
 for p,v in B:
  if x>>p&1:x^=v
 return x
def form(a,b,e):return sum(b<<(e*i) for i in range(4) if a>>i&1)
def setup(m,L,U):
 # Complete U to a basis of the column space, then identify the annihilator of B_U with 2*complement.
 V=list(U);W=[]
 for i in range(m):
  if rk(V+[1<<i])>len(V):V.append(1<<i);W.append(1<<i)
 h=len(W);e=2*h
 E=[(l,1<<b) for l in (4,5) for b in range(2*m)]
 E+=list(product(range(4),U+[u<<m for u in U]))
 P=[sum(dot(q.left,1<<a)*dot(q.right,b)<<j for j,(a,b) in enumerate(E)) for q in L]
 N=lin_kernel(P)
 C=[[dot(q.right,b) for b in W+[u<<m for u in W]] for q in L]
 Q=[form(q.left,sum(z<<i for i,z in enumerate(c)),e) for q,c in zip(L,C)]
 def mix(w,arr):return __import__('functools').reduce(int.__xor__,(arr[j] for j in range(len(arr)) if w>>j&1),0)
 D=[mix(w,Q) for w in N];piv=sorted(bs(D).items(),reverse=True);assert rk(D)==len(D)
 S=[]
 for o in range(3*m):
  base=0
  for i,b in enumerate(W+[u<<m for u in W]):
   for l in range(4):
    base|=((brent(1<<l,b,m)>>o)&1)<<(e*l+i)
  S.append(base^mix(sum(((q.out>>o)&1)<<i for i,q in enumerate(L)),Q))
 return e,D,S,piv
def test(e,D,S,r):
 db=sorted(bs(D).items(),reverse=True)
 S0=[red(v,db) for v in S]
 n=rk(S0); B=sorted(bs(S0).items(),reverse=True)
 def rQ(v):return red(red(v,db),B)
 P=[[red(form(a,b,e),db) for b in lin_kernel([rQ(form(a,1<<i,e)) for i in range(e)])] for a in range(1,16)]
 inside=rk(v for L in P for v in L)
 ok=False;cap=None
 if n>r or n==r and inside<r:ok=True
 if n==r-1 and inside<n:
  need=n+1-inside
  free=[j for j in range(e*4) if j not in dict(db) and j not in dict(B)]
  M=[]
  for a in range(1,16):
   vals=[rQ(form(a,1<<i,e)) for i in range(e)]
   trans=[sum(((v>>j)&1)<<i for i,v in enumerate(vals)) for j in free]
   M.append(lin_kernel(trans))
  ok=all(rk(z for i in I for z in M[i])==len(free) for I in combinations(range(15),need))
  cap=need
 return n,inside,cap,ok
if __name__=="__main__":
 for k,extra,r in [(4,[1,2,4],27),(3,[1,2,4,5,7,8],26),(4,[1,2,4,5],26)]:
  L,R,U=constructZ(13,k,extra)
  e,D,S,piv=setup(13,L,U)
  print(len(L),len(U),"D",len(D),"top",test(e,[],S[:26],r),"invariant",test(e,D,S,r),flush=True)
