from check import *
from universal import cols
from quadratic_univ import pmul
from itertools import combinations
def mod(a,b):
 while a and a.bit_length()>=b.bit_length():a^=b<<(a.bit_length()-b.bit_length())
 return a
def gcd(a,b):
 while b:a,b=b,mod(a,b)
 return a
def div(a,b):
 z=0
 while a and a.bit_length()>=b.bit_length():
  k=a.bit_length()-b.bit_length();z|=1<<k;a^=b<<k
 assert not a
 return z
def norm(V):
 g=0
 for a in V:g=gcd(g,a)
 return [div(a,g)for a in V]if g>1 else V
def reduce(V,B):
 V=V[:]
 for i,W in sorted(B.items()):
  if V[i]:
   V=norm([pmul(a,W[i])^pmul(b,V[i])for a,b in zip(V,W)])
 return V
def bas(V):
 B={}
 for v in V:
  w=reduce(v,B)
  if any(w):B[next(i for i,a in enumerate(w)if a)]=norm(w)
 return B
def ell(a):
 u,v=cols(a);return [(u>>i&1)|((v>>i&1)<<1)for i in range(3)]
def cross(a,b):return [pmul(a[j],b[k])^pmul(a[k],b[j])for j,k in ((1,2),(0,2),(0,1))]
def dot(a,b):
 x=0
 for i,j in zip(a,b):x^=pmul(i,j)
 return x
def tensor(a,b):return [pmul(i,j)for i in a for j in b]
def columns(a,active):
 u,v=cols(a);L=ell(a)
 if not u or not v or u==v or active:
  H=[cross(L,[int(j==i)for j in range(3)])for i in range(3)]
 else:H=[cross([u>>i&1 for i in range(3)],[v>>i&1 for i in range(3)])]
 return [tensor([a>>i&1 for i in range(6)],tensor(L,h))for h in H if any(h)]
D=kernel(trans([1|2<<3|4<<6],9))
target=[]
for i in range(3):
 w=[0]*6;w[2*i]=2;w[2*i+1]=1
 for x in D:target.append(tensor(w,[x>>j&1 for j in range(9)]))
OM=[a for a in range(1,64)if all(cols(a))and cols(a)[0]!=cols(a)[1]]
LINES=set()
for a,b in combinations(OM,2):
 N=cross(ell(a),ell(b))
 if any(N):LINES.add(frozenset(c for c in OM if not dot(N,ell(c))))
from collections import Counter
if __name__=='__main__':
 print('line size distribution',sorted(Counter(map(len,LINES)).items()))
 # GF2(s) exact for maximal line+one labels; rank over GF2(s) may be smaller than universal polynomial model.
 C=Counter();examples={}
 todo=set(frozenset(S|{a})for S in LINES for a in OM if a not in S)
 print('supports',len(todo))
 # Compute rank of inactive base once and use modulo.
 base=bas([v for a in range(1,64)for v in columns(a,False)])
 tar=[reduce(v,base)for v in target]
 active={a:[reduce(v,base)for v in columns(a,True)]for a in OM}
 for S in sorted(todo,key=lambda x:(len(x),tuple(sorted(x)))):
  B=bas([v for a in sorted(S)for v in active[a]])
  miss=len(bas([reduce(v,B)for v in tar]));C[len(S),miss]+=1
  examples[len(S),miss]=tuple(sorted(S))
 print('histogram',sorted(C.items()))
 print('examples',examples)
