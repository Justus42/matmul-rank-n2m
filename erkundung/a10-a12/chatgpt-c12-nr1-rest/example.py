from itertools import product
from bit import col,mul
t=[(1,2,2,1),(2,1,1,2),(1,3,2,1),(2,3,1,2),(1,2,0,4),(1,3,0,4)]
C=[col(a,b,d,e,4,3) for a,b,d,e in t]
for w in product(range(1,8),repeat=6):
 if all(not __import__("functools").reduce(int.__xor__,(mul(a,b) for a,b in zip(w,r)),0) for r in zip(*C)):
  print("six-column weights (polynomial bits):",w);break
else:raise AssertionError

