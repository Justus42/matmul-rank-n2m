import json
import numpy as np
for m,r,q,p in [(17,84,2,'3x2x17-r84-gf2-terms17.json'),(25,123,3,'3x2x25-r123-gf3-gf3_25.json')]:
 d=json.load(open(p))['summanden']; assert len(d)==r
 A,B,C=[np.array([np.array(t[k],dtype=np.int64).ravel() for t in d]) for k in 'uvw']
 actual=np.einsum('ta,tb,tc->abc',A,B,C,optimize=True)%q
 want=np.zeros_like(actual)
 for i in range(3):
  for k in range(2):
   for j in range(m):want[2*i+k,m*k+j,m*i+j]=1
 assert np.array_equal(actual,want)
 print(m,'F',q,'products',r,'Brent',want.size)
