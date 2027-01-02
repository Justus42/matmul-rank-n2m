from check import *
from pathlib import Path
import json
T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open(Path(__file__).with_name('s0.json')))]
m=16
def left(a):
 return sum((a>>(2*i)&1)<<i for i in range(3)),sum((a>>(2*i+1)&1)<<i for i in range(3))
def path(a,b):
 p,q=left(a);u=b&((1<<m)-1);v=b>>m
 return ten(p,v,m)^(ten(q,u,m)<<(3*m))^(ten(p^q,u^v,m)<<(6*m))
Ω=[];Y=defaultdict(list) if False else {0:[],1:[],2:[]}
for a,b,c in T:
 p,q=left(a);u=b&65535;v=b>>16
 if cross(p,q):Ω.append((a,b));continue
 missing=[p,q,p^q].index(0)
 # decompose inner R components; each pure term has one nonzero path color.
 RR=[v,u,u^v];cs=[i for i in range(3)if i!=missing]
 for i in cs:
  nr=[0,0,0];nr[i]=RR[i];nr[missing]=RR[i]
  bb=nr[1]|(nr[0]<<16)
  if bb:Y[missing].append((a,bb))
# choose independent basis in each Y path subspace
terms=Ω[:]
for missing,seq in Y.items():
 piv={}
 for a,b in seq:
  z=path(a,b);orig=z
  while z and z.bit_length()-1 in piv:z^=piv[z.bit_length()-1]
  if z:piv[z.bit_length()-1]=z;terms.append((a,b))
assert len(terms)==79
products=[ten(a,b,2*m)for a,b in terms]
assert rank(products)==len(products)
C=[0]*len(terms)
for i,k in itertools.product(range(3),range(m)):
 tar=sum(1<<((2*i+j)*2*m+j*m+k)for j in range(2))
 z=Bcoords(products,tar);assert z is not None
 for j in range(len(terms)):
  if z>>j&1:C[j]|=1<<(i*m+k)
TT=[(a,b,c)for (a,b),c in zip(terms,C)]
assert brent(TT,m)
n2=sum(rank([b&65535,b>>16])==2 for a,b,c in TT)
assert n2==len(Ω)
print('79er straff-normalized Y: length',len(TT),'left/right rank-two',len(Ω),n2,'Brent true')
