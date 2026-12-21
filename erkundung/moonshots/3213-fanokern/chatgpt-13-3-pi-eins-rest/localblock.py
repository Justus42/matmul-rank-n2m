from itertools import product
from functools import lru_cache
import sys
from crossblock import rank,par

def span(V):
 S={0}
 for x in V:S|={y^x for y in S}
 return S

def echelon(V):
 A={}
 for x in V:
  while x:
   i=x.bit_length()-1
   if i in A:x^=A[i]
   else:A[i]=x;break
 return tuple(sorted(A.values()))

def basis(V):
 A=echelon(V)
 S=[]
 for x in A:
  for v in S:
   if x>>(v.bit_length()-1)&1:x^=v
  S.append(x)
 return tuple(S)

def canonical(V):return basis(V)

@lru_cache(None)
def offspaces(g):
 # A map A/T -> G_T is encoded by its two g-bit output columns.
 # Enumerate subspaces of such maps, dimension min(d_T).
 O={0:{()}}
 for i in range(1,2*g+1):
  O[i]=set()
  for B in O[i-1]:
   S=span(B)
   for x in range(1<<(2*g)):
    if x not in S:O[i].add(canonical((*B,x)))
 ret=[]
 for r,pool in O.items():
  for V in pool:
   C=tuple(x&((1<<g)-1) for x in V)
   D=tuple(x>>g for x in V)
   if rank(C+D)!=g:continue
   # Two rows of length r in the outer 2-space, with all decomposable kernel tensors.
   R=[]
   for k in (1,2,3):
    for t in range(1,1<<r):
     z=0
     for i in range(r):
      if t>>i&1:z^=(C[i] if k&1 else 0)^(D[i] if k&2 else 0)
     if not z:R.append((t if k&1 else 0)^((t<<r) if k&2 else 0))
   if rank(R)!=2*r-g:continue
   I=tuple(span((C[i] if a&1 else 0)^(D[i] if a&2 else 0) for i in range(r)) for a in range(4))
   ret.append((r,span(V),I))
 return ret

def out(a,B):return sum(par((v&7)&a)<<i for i,v in enumerate(B))
def mv(c,B):return sum(par((v>>3)&c)<<i for i,v in enumerate(B))

@lru_cache(None)
def proj(T):
 U={0:0,T:0};j=1
 for x in (1,2,4):
  if x in U:continue
  for y,k in list(U.items()):U[y^x]=k^j
  j<<=1
 assert len(U)==8
 return U

@lru_cache(None)
def local(T,B,F,h,z,m):
 g=len(B);pr=proj(T)
 i=next(x for x in range(8) if pr[x]==1)
 j=next(x for x in range(8) if pr[x]==2)
 Phi=out(i,B)|(out(j,B)<<g)
 targets=[mv(1<<i,B) for i in range(m)]
 for r,V,I in offspaces(g):
  if Phi not in V:continue
  if h not in I[pr[1]] or z not in I[pr[1]]:continue
  if any(t not in I[pr[f]] for t,f in zip(targets,F)):continue
  return r
 return 100

def test(data,m,n):
 Q=tuple(q for q in range(2,8) if n==6 or q!=2)
 cnt=0
 for line in open(data):
  if not line.startswith('DATA '):continue
  T=[]
  for z in line.split()[1:]:
   t,vs=z.split(':')
   T.append((int(t),basis([int(x) for x in vs.strip(',').split(',')])))
  A=[[(q^1,mv(alpha,B)^out(q,B)) for alpha in range(1<<m)] for t,B in T for q in ()] # no heuristic filter
  found=False
  for alpha in product(range(1<<m),repeat=n):
   H=[]
   for t,B in T:
    S={mv(c,B)^out(q,B) for q,c in zip(Q,alpha) if q!=t}
    if len(S)!=1:break
    h=next(iter(S))
    z=mv(alpha[Q.index(t)],B)^h if t in Q else 0
    H.append((t,B,h,z))
   else:
    for F in product(range(1,8),repeat=m):
     costs=[local(t,B,F,h,z,m) for t,B,h,z in H]
     if sum(costs)<=7:
      found=True;break
    if found:break
  if found:
   cnt+=1
   if cnt<=2:print('Zeuge eines lokalen Hilfsmodells',T,alpha,F,costs)
 print('m',m,'n',n,'lokal realisierbare Blockdaten',cnt)
if __name__=='__main__':test(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
