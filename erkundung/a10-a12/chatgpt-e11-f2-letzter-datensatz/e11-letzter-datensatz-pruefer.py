from itertools import product
def mult(x,y): return (y if x&1 else 0)^((y<<1) if x&2 else 0)
def rank(vs):
 B={}
 for v in vs:
  while v:
   i=v.bit_length()-1
   if i not in B:B[i]=v;break
   v^=B[i]
 return len(B)
def term(X,Y,J,K,I):
 a=X|Y<<2
 b=((J>>1)|((K>>1)<<1)|((I>>1)<<2))|(((J&1)|((K&1)<<1)|((I&1)<<2))<<3)
 return sum(b<<(6*i) for i in range(4) if (a>>i)&1)
targets=[(1<<(6*2*h+d))|(1<<(6*(2*h+1)+3+d)) for h,d in product(range(2),range(3))]
from collections import Counter
cnt=Counter();hits=[]
quads=sorted({mult(x,y) for x,y in product(range(1,4),repeat=2)})
inactive=[term(X,Y,J,K,I) for b in range(1,4) for a in range(1,4) for X,Y,J,K,I in [(0,a,b,0,0),(a,0,0,b,0),(a,a,0,0,b)]]
assert quads==[1,2,3,4,5,6]
assert rank(inactive)==12 and rank(inactive+targets)==15
for F,G,H in product(quads,repeat=3):
    active=[(X,Y,J,K,I) for X,Y,J,K,I in product(range(1,4),repeat=5) if X!=Y and (mult(X,J),mult(Y,K),mult(X^Y,I))==(F,G,H)]
    assert len(active)<=2
    rows=inactive+[term(*w) for w in active]
    r=rank(rows);r2=rank(rows+targets);cnt[(len(active),r,r2-r)]+=1
    if r==r2:hits.append(((F,G,H),active))
print("patterns",sorted(cnt.items()))
assert sum(cnt.values())==216 and not hits
print("surviving projected product spans:",len(hits))

# Quadratic/cubic scalar evaluation on the seven Fano points.
def monomials(d):
    return [(i,j,d-i-j) for i in range(d+1) for j in range(d+1-i)]
def row(p,mons):
    return sum(1<<j for j,es in enumerate(mons)
               if all(e==0 or (p>>i)&1 for i,e in enumerate(es)))
qrows=[row(p,monomials(2)) for p in range(1,8)]
crows=[row(p,monomials(3)) for p in range(1,8)]
from functools import reduce
from operator import xor
assert rank(qrows)==6 and reduce(xor,qrows)==0 and rank(crows)==7
print("Fano evaluations: degrees 2 and 3 have ranks",rank(qrows),rank(crows))
