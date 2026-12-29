from core import *
from duals import cross
from collections import Counter
def square(p):
 # six monomials (p_i, p_ip_j)
 a,b,c=(p>>i&1 for i in range(3))
 return a|b<<1|c<<2|(a*b)<<3|(a*c)<<4|(b*c)<<5
PAIR=[(square(q)|(square(r)<<6),cross(q,r)) for q in range(8)for r in range(8)]
PD={a:b for a,b in PAIR}
def inc(B,v):
 return basis((*B,v))
def test():
 S={()};H=[]
 for d in range(4):
  hist=Counter()
  for B in S:
   vals=span(B);vec=[v|(w<<12)for v,w in PAIR if v in vals]
   hist[rank(vec)-d]+=1
  print('d',d,'spaces',len(S),'skew_kernel_hist',sorted(hist.items()))
  if d<3:
   T=set()
   for B in S:
    for v in PD:
     if rem(v,B):T.add(inc(B,v))
   S=T
 # attain d=4 with direct two points in each color
 B=basis([square(1),square(2),square(2)<<6,square(4)<<6])
 R=basis(v|(w<<12)for v,w in PAIR if v in span(B))
 print('d4 example',B,'rank',len(R),'skew',len(R)-len(B))
 assert len(R)-4==3
 # construct full width3 R as all allowed pure and Ω products
 m=3;terms=[]
 for p,q in product(range(8),repeat=2):
  if not p and not q:continue
  for x,y in product(range(8),repeat=2):
   if not x and not y:continue
   if any(l and cross(l,z)for l,z in ((p,x),(q,y),(p^q,x^y))):continue
   # extract path on colors 1,2; aligned P has z in {0,P}
   k=(square(q) if q and y else 0)|((square(p^q) if (p^q)and(x^y)else 0)<<6)
   if k not in span(B):continue
   terms.append((p,q,x,y))
 R=full_check(m,terms)
 print('sharp projection',len(terms),'rank',len(R),'pathrank',rank(path(*t,m)for t in terms))
 assert len(R)==19
if __name__=='__main__':test()
