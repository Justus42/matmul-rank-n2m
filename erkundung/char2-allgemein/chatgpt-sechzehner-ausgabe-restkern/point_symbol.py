import weighted as K
from itertools import product
import random
rng=random.Random(222)
for i in range(1000):
 h=[rng.randrange(8)for P in range(1,8)];M=[K.pack(K.XOR(h[P-1]for P in range(1,8)if P>>k&1 and (j==0 or P>>(j-1)&1)) for k in range(3))for j in range(4)]
 L=K.ker(M)
 if len(L)==1:
  x=K.unpack(L[0],4);f=[x[0]^K.XOR(x[j+1]for j in range(3)if P>>j&1)for P in range(1,8)]
  if all(f):print('mask',h,'matrix',M,'kernel',x,'affine values',f);break
else:raise AssertionError
