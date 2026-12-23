# Necessary integer constraints from DIM, the new coupling price and zero-defect bound.
from itertools import product
rows=[]
m=19
for k in range(2,m//8+1):
 for g,d,e in product(range(m+1),repeat=3):
  h=m-8*k-2*g-3*d-3*e
  if h<0:continue
  n=3*k+g+d+e
  if d>0:
   if m<9*k+2:continue
  else:
   if 2*m<19*k+7*g+6*e:continue
  rows.append((k,g,d,e,h,n,2*m-k-g))
assert rows==[(2,0,0,0,3,6,36)]
print("m19 critical profiles (k,g,d,e,h*,n,dim S):",rows)
