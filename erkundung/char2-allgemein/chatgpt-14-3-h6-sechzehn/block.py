"""Scalar cycle lifting; all 42 Fano cycles and all 6-bit K-lift maps.
This is independent of the particular 888 model."""
from itertools import product,combinations
import sys

def basis(v):
 B={}
 for x in v:
  while x:
   i=x.bit_length()-1
   if i in B:x^=B[i]
   else:B[i]=x;break
 return B
def rank(v):return len(basis(v))
def red(x,B):
 for i in sorted(B,reverse=True):
  if x>>i&1:x^=B[i]
 return x
def xor(v):
 z=0
 for x in v:z^=x
 return z
def dot(x,y):return (x&y).bit_count()%2
def ten(p,a,d):return sum(a<<(d*i) for i in range(3) if p>>i&1)
def off(p):return ((p&2!=0 and p&4!=0)*1)|((p&1!=0 and p&4!=0)*2)|((p&1!=0 and p&2!=0)*4)
def normal(p,q):return off(p)^off(q)^off(p^q)
def prod(p,q,x,y,w):
 L=3*w
 return ten(p,x,w)|(ten(p,y,w)<<L)|(ten(q,x,w)<<(2*L))|(ten(q,y,w)<<(3*L))
def pair(c,p,x,w):
 if c==0:return [prod(p,0,x,x,w),prod(p,p,x,0,w)]
 if c==1:return [prod(0,p,x,x,w),prod(p,p,0,x,w)]
 return [prod(p,0,0,x,w),prod(0,p,x,0,w)]
def cycle_patterns():
 P=range(1,8)
 return sorted({tuple(sorted((p^i*d,q^j*d,p^q^(i^j)*d) for i in (0,1) for j in (0,1))) for p in P for q in P if p!=q for d in P if d not in (p,q,p^q)})
def opts(p,P,R,k):
 if p in (P,R):return [(0,0),(k,1)]
 if p==P^R:return [(0,0),(k,0)]
 return [(0,0)]
def res(P,R,S,relax=False):
 patterns=cycle_patterns()
 assert len(patterns)==42
 # right width 5 = A (scalar alpha) + K
 # pure K-pair partners and one Y with null colour 2
 kk=pair(0,P^R,8,5)+pair(1,P^S,16,5)+[prod(P,P,8,16,5)]
 # check Y p,q=P => colour0 x, colour1 y, colour2 zero
 B=basis(kk);out=[];zero=0;types={}
 for edges in patterns:
  slots=sorted({(c,e[c]) for e in edges for c in range(3)})
  assert len(slots)==6 and rank(normal(p,q) for p,q,_ in edges)==3
  for lam in range(64):
   def val(n):return (dot(lam&7,n)|(dot(lam>>3,n)<<1))
   def rho(p):return p|(val(off(p))<<3)
   products=[t for c,p in slots for t in pair(c,p,rho(p),5)]
   active=[]
   for p,q,r in edges:
    h=[(x,y,l) for x,l in opts(p,P,R,1) for y,m in opts(q,P,S,2) if (l==m or relax) and x^y==val(normal(p,q))]
    if not h:break
    assert len(h)==1
    x,y,l=h[0];active.append(l)
    products.append(prod(p,q,rho(p)^(x<<3),rho(q)^(y<<3),5))
   else:
    # Independence test: relation in the scalar quotient is the sum of all 16.
    z=xor(products)
    A=0
    for i in range(4):
     for j in range(3):A|=7<<(15*i+5*j)
    assert not (A&z)
    z=red(z,B)
    types[sum(active)]=types.get(sum(active),0)+1
    if not z:zero+=1
    else:out.append(z)
 return types,zero,rank(out),sorted(set(out))
if __name__=='__main__':
 # Enumerate independently by two points per colour; require all 4 edges.
 P=range(1,8); other=set()
 for p,q in product(combinations(P,2),repeat=2):
  es=tuple(sorted((a,b,a^b) for a,b in product(p,q) if a!=b))
  if len(es)==4 and len({e[2] for e in es})==2:other.add(es)
 assert other==set(cycle_patterns())
 for es in other:
  slots=sorted({(c,e[c]) for e in es for c in range(3)})
  v=[t for c,p in slots for t in pair(c,p,p,3)]+[prod(p,q,p,q,3) for p,q,_ in es]
  assert len(v)==16 and rank(v)==15 and len(set(v))==16 and xor(v)==0
 print("scalar cycles",len(other),"two encodings agree; each rank 15 and sum zero")
 if "--false" in sys.argv:
  r=res(1,2,4,True)
  print("without parity",r[2])
  if r[2]>2:sys.exit(7)
  sys.exit(0)
 for S in (2,3,4):
  r=res(1,2,S); print('P=1 R=2 S=',S,r)
  assert r[2]==(2 if S==4 else 0)
 # Independent brute span of nonzero residues, rank two not merely pair count.
 z=res(1,2,4)[3]; ss={0}
 for a in z:ss|={a^b for b in ss}
 assert len(ss)==4
 print("residue span cardinality",len(ss))
 # Independent exact check of the pure scalar-cycle relation argument for high-only K.
 # Every configuration of two pure K subspaces with trivial intersection, and every
 # assignment of endpoint K corrections whose total is zero.
 sub=(frozenset({0}),frozenset({0,1}),frozenset({0,2}),frozenset({0,3}),frozenset({0,1,2,3}))
 ok=0
 for L,H in product(sub,repeat=2):
  if L&H!={0}:continue
  for x,y,u,v in product(L,L,H,H):
   if x^y^u^v:continue
   assert x==y and u==v
   ok+=1
 print("pure endpoint K corrections",ok,"all constant in each group")
 print("falsified parity condition changes rank 2 to",res(1,2,4,True)[2])
