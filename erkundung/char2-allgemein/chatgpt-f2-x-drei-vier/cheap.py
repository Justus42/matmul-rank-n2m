from itertools import product
from collections import Counter

def rank(xs):
 b={}
 for x in xs:
  while x:
   i=x.bit_length()-1
   if i in b:x^=b[i]
   else:b[i]=x;break
 return len(b)
def sp(xs):
 S={0}
 for x in xs:S|={y^x for y in S}
 return S
def t(p,k):return sum(k<<(2*i) for i in range(3) if p>>i&1)
C=Counter()
for p,q,r in product(range(1,8),repeat=3):
 B=sp([t(p,1),t(q,2),t(r,3)])
 if len(B)!=8:continue
 # B is already the whole pure part over K in the saturated case.
 for w in range(1,64):
  if w in B:continue
  cos={w^b for b in B};
  P={s for s in range(1,8) if any(t(s,k) in cos for k in range(1,4))}
  if len(P)<3:continue
  # f1: even, simple components in B; each right may have only one pure point.
  if any(sum(t(s,k) in B for s in range(1,8))>1 for k in range(1,4)):continue
  # coset may be represented at a point in one way only modulo B, but all enumerate.
  C[(len(P),rank(P))]+=1
print('cheap K=2 (point count, point span)',sorted(C.items()))
assert set(k[0] for k in C)=={3}
