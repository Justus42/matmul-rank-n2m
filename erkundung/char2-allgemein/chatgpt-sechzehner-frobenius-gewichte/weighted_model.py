import verify as B,weighted as K
from mrd_certificate import FR
from actual import data,rebuild,ten
from itertools import product
import random
# Universal F2 model realizing one chosen F8 pair-weight relation, not assumed a full algorithm.
v=(1,2,4);cv=[0]+[K.XOR(a for i,a in enumerate(v)if P>>i&1)for P in range(1,8)]
def model(F,weights):
 o=len(F);n=2*o+18;eq=[]
 for P in range(1,8):
  for c in range(3):
   cv2=K.mul(cv[P],cv[P]);cv3=K.mul(cv2,cv[P]);
   for bit in range(3):
    z=B.xor((1,2,3)[c]<<(2*i)for i,((normal,f),w)in enumerate(zip(F,weights))if f[c]==P and w>>bit&1)
    z^=sum(1<<(2*o+6*c+j)for j in range(3)if K.mul(1<<j,cv2)>>bit&1)
    z^=sum(1<<(2*o+6*c+3+j)for j in range(3)if K.mul(1<<j,cv3)>>bit&1)
    eq.append(z)
 Q=B.null(eq,n);X=B.cols(Q,n);m=len(Q)
 if not any(X[2*o:]):return None
 A=[(sum(((p>>j)&1)<<(2*j)|((q>>j)&1)<<(2*j+1)for j in range(3)),X[2*i+1]|(X[2*i]<<m))for i,(nn,(p,q,z))in enumerate(F)]
 if B.rank([ten(a,b,2*m)for a,b in A])!=o:return None
 return m,A
rng=random.Random(13)
for i in range(20):
 F=list(FR);weights=[rng.randrange(1,8)for e in F];M=model(F,weights)
 if M:
  m,A=M;print('independent pair witness width',m,'terms',len(A),'trial',i,flush=True)
  assert all(b for a,b in A)
  A += [(1<<(2*i+c),1<<(c*m+j))for i,j,c in product(range(3),range(m),range(2))]
  T=rebuild(m,A);print('full completion',len(T));c,t=data(T,m,'positive pair model');assert t>0;break
else:raise AssertionError('no independent pair witness')
