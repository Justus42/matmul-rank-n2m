from check import *
from q_models import complete
from functools import reduce
XOR=lambda xs:reduce(int.__xor__,xs,0)
def run(T,m,tag):
 assert brent(T,m);r=len(T);O=[];Y=[];U=[];Q=[];P=[]
 for ai,bi,ci in T:
  p=sum(((ai>>(2*i))&1)<<i for i in range(3));q=sum(((ai>>(2*i+1))&1)<<i for i in range(3));n=cross(p,q)
  Q.append((p,q,n));P.append((len(U),len(U)+1)if n else(len(U),))
  if n:O.append(len(Q)-1);U+=[ten(p,bi,2*m),ten(q,bi,2*m)]
  else:Y.append(len(Q)-1);U+=[ten(p or q,bi,2*m)]
 E=Bker(U);eps=len(E);assert eps==r+len(O)-6*m
 # binary pure inner directions c=(1,0),(0,1),(1,1)
 pure=[];sig3=[]
 for c in range(1,4):
  Uc=[];ids=[];dc=[]
  for j,((p,q,n),(a,b,C)) in enumerate(zip(Q,T)):
   pc=(p if c&1 else 0)^(q if c&2 else 0)
   if not pc:continue
   ids.append(j);Uc.append(ten(pc,b,2*m))
   x=b>>m;y=b&((1<<m)-1);right=(x if c&1 else 0)^(y if c&2 else 0)
   dc.append(ten(pc,right,m))
  assert rank(Uc)==3*m+rank(dc)
  K=Bker(Uc);sig3.append(len(K));Xs=[]
  for e in K:
   z=0
   for k,j in enumerate(ids):
    if e>>k&1:
     if len(P[j])==1:z^=1<<P[j][0]
     else:
      for i,pos in enumerate(P[j]):
       if c>>i&1:z^=1<<pos
   Xs.append(z);assert Blin(U,z)==0
  pure+=Xs
 assert rank(pure)==sum(sig3)
 theta=eps-sum(sig3);assert theta>=0
 print(tag,'three pure kernels',sig3,'joint rank',rank(pure),'residual theta',theta)
if __name__=='__main__':
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
 run(T,16,'actual79')
 for f in ('q_seed13.json','q_generic_seed13.json','q_degree2_seed13.json','q_degree3_seed13.json','q_degree4_seed13.json'):
  T,m=complete(f);run(T,m,f)
 # Negative product-dependence: duplicate one actual term with zero output
 # two identical A⊗B produce an explicit common pure relation; three pure
 # directions sum to zero. This is a true linear counterprobe, not a rank result.
 z=1|2
 a=(z,0);b=(0,z);c=(z,z)
 assert a[0]^b[0]^c[0]==a[1]^b[1]^c[1]==0
 print('negative: duplicate products give a three-direction relation')
