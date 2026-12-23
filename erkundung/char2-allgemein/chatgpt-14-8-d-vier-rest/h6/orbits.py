from itertools import product
from collections import Counter
def rx(xs):
 b={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:
    for j in sorted(b,reverse=True):
     if j<k and x>>j&1:x^=b[j]
    for j in b:
     if (b[j]>>k)&1:b[j]^=x
    b[k]=x;break
 return tuple(b[k] for k in sorted(b))
def cols(T,g):
 return sum(((t>>(6*i+g))&1)<<(3*j+i) for j,t in enumerate(T) for i in range(3))
def mov(t):
 return sum(((t>>(6*i+4+j))&1)<<(2*i+j) for i in range(3) for j in range(2))
def key(T):
 # put moving part at high bits, row-reduce and remove high bits
 R=tuple(t&((1<<18)-1) for t in rx([t|(mov(t)<<18) for t in T]))
 Q=(cols(R,4),cols(R,5))
 return (Q,rx([*Q,*[cols(R,g) for g in range(4)]]))
def gl(n):
 return [a for a in product(range(1,1<<n),repeat=n) if len(rx(a))==n]
def trans(T,A,B):
 out=[]
 for t in T:
  vv=0
  for i in range(3):
   v=(t>>(6*i))&63; x=v>>4
   z=(v&15) ^ (((B[0] if x&1 else 0)^(B[1] if x&2 else 0))<<4)
   for j in range(3):
    if A[i]>>j&1:vv^=z<<(6*j)
  out.append(vv)
 return tuple(out)
groups={key(tuple(map(int,l.split()))):tuple(map(int,l.split())) for l in open('product-reps.txt')}
left=set(groups); A=gl(3);B=gl(2); print('GL',len(A),len(B))
print('keys',len(groups))
res=[]
while left:
 k=min(left);T=groups[k];orb={key(trans(T,a,b)) for a in A for b in B}; hit=left&orb;assert k in hit
 print('orbit',len(orb),len(hit),T);res.append(T);left-=hit
with open('product-orbits.txt','w') as f:
 for a in res:print(*a,file=f)
