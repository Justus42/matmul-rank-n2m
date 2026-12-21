import ast,sys
from itertools import product,combinations
from collections import Counter
import importlib.util
spec=importlib.util.spec_from_file_location('rr','marked-rank.py');rr=importlib.util.module_from_spec(spec);spec.loader.exec_module(rr)
def rem(M,x):
 for p in sorted(M,reverse=True):
  if x>>p&1:x^=M[p]
 return x
def add(M,x):
 x=rem(M,x)
 if x:M[x.bit_length()-1]=x;return 1
 return 0
def basis(ls):
 M={}
 for x in ls:add(M,x)
 return M
def meet(A,B):
 W=list(A.values())+list(B.values())
 return basis(rr.xor(v for t,v in enumerate(list(A.values())) if u>>t&1) for u in rr.ker(W))
def points(B):
 L=[0]
 for x in B.values(): L += [x^a for a in L]
 return L[1:]
def paths(A,i,j):
 a,b=A
 return rr.tensor(a,j,13) ^ (rr.tensor(b,i,13)<<39) ^ (rr.tensor(a^b,i^j,13)<<78)
L=[(i,j) for i in range(8) for j in range(8) if i or j]
UNIT=[(1<<h,0) for h in range(13)]+[(0,1<<h) for h in range(13)]
RAW={A:[paths(A,i,j) for i,j in UNIT] for A in L}
def prod(A,z):
 return rr.tensor(A[0],z,26) ^ (rr.tensor(A[1],z,26)<<78)
def full(A,W):
 M=basis(W)
 return M
def test(B,ineq=4):
 BB=basis(v<<(39*c) for c in range(3) for v in B[c].values())
 assert len(BB)==24
 Q={A:basis(rem(BB,z) for z in RAW[A]) for A in L}
 # Count images containing a line, by the number of unordered matrix pairs.
 count=Counter()
 for a,b in combinations(L,2):
  count.update(points(meet(Q[a],Q[b])))
 keep=sorted(x for x,n in count.items() if n>=ineq*(ineq-1)//2)
 C=Counter()
 for w in keep:
  active=sum(rem(q,w)==0 for q in Q.values())
  assert active>=ineq
  for _ in [None]:
   pure=[rem(BB,((w>>(39*c))&((1<<39)-1))<<(39*c)) for c in range(3)]
   # w representative outside BB. theta = projection additions minus one.
   theta=sum(bool(x) for x in pure)-1
   if theta<=0:continue
   C[theta,active]+=1
   WW=basis([*BB.values(),w])
   prods=[]
   for a in L:
    for z in rr.ker([rem(WW,x) for x in RAW[a]]):
     prods.append(prod(a,z))
   C['rank',rr.rk(prods)]+=1
 return Counter(count.values()),C
if __name__=='__main__':
 for i,ln in enumerate(open(sys.argv[1])):
  F,K,j,r,D,W,u=ast.literal_eval(ln)
  if len(F)!=12:continue
  B=[basis(rr.tensor(p,u[3*t+c],13) for t,f in enumerate(F) for p in [f[c]]) for c in range(3)]
  ca,Cr=test(B)
  print('N12',i,K,sorted(ca.items()),sorted(Cr.items(),key=str),flush=True)
