import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from indbase import *
from functools import lru_cache

def vs(bs):
 a=[0]
 for b in bs:a += [x^b for x in a]
 return a

def p_tensor(p,x):return reduce(xor,(x<<(18*i) for i in range(3) if p>>i&1),0)
def emb(p,x):return reduce(xor,(x<<(6*i) for i in range(3) if p>>i&1),0)
def tp(T,p,g):return sum(((sum(((t>>(6*i+g))&1) for i in range(3) if p>>i&1)&1)<<j) for j,t in enumerate(T))
@lru_cache(None)
def direct(T,W):
 labs=[];Y=[];E=[];wps=[];P=[]
 for p in range(1,8):
  L=ker([reduce(xor,((t>>(6*i))&63 for i in range(3) if p>>i&1),0) for t in T],6);labs.append(L)
  for x in L:P.append(p_tensor(p,emb(p,x)))
  B=[b for b in vs(local(p,T)) if W>>w(p,b)&1];wps.append(sum(1<<j for j in set(w(p,b) for b in B)))
  for b in span(B).values():
   for c in (1,2,3):
    a=(p if c&1 else 0)^((p<<3) if c&2 else 0);Y.append(prod(a,b));E.append(eps(a,b))
 B=len(span(P));Z=len(span(Y))-len(span(E));return B,Z,tuple(wps)

def affine(T,W):
 a=len(T);n=7*a;images=[span([tp(T,p,g) for g in range(6)]) for p in range(1,8)];diag=span([sum(tp(T,p,g)<<(a*(p-1)) for p in range(1,8)) for g in range(6)]);pairs=[];K=0
 # brute force affine maps, independent of the C++ linear system construction.
 for v in range(1<<12):
  z=[(v>>9)^reduce(xor,((v>>(3*i))&7 for i in range(3) if p>>i&1),0) for p in range(1,8)]
  if any(not(W>>cross(p,x)&1) for p,x in enumerate(z,1)):continue
  q0=[tp(T,x,5) for x in z];q1=[tp(T,x,4) for x in z]
  if any(red(x,I) or red(y,I) for x,y,I in zip(q0,q1,images)):continue
  K+=1;x=red(sum(v<<(a*i) for i,v in enumerate(q0)),diag);y=red(sum(v<<(a*i) for i,v in enumerate(q1)),diag);pairs.append(x|(y<<n))
 A=set(v for v in pairs if v>>n==0);B=set(v>>n for v in pairs if not(v&((1<<n)-1)));C=A&B;return K.bit_length()-1,len(C).bit_length()-1

# Direct polynomial-independent rank test and brute affine maps on actual and false models.
checks=[((81,1024,16544),255,26,0),((145,1024,16416),255,25,0),((81,1024,8226,131072),255,24,0),((4241,8354,67584),3,25,1),((4192,1088,65536),255,25,1),((4192,1088,65536),85,25,0),((131345,1188,67584),85,22,1),((1056,),17,32,1)]
for T,W,B,e in checks:
 b,z,wps=direct(T,W);k,extra=affine(T,W);assert (b,z-b,extra)==(B,e,e)
 print('T',*T,'W',W,'pure',b,'target',z,'affine_dim',k,'extra',extra)
# Counterexamples: generic injectivity is essential for the line lemma, proper
# W and B*>=25 are essential for the broad plane statement.
def det(A):
 from itertools import permutations
 return reduce(xor,(reduce(polmul,(A[i][j] for i,j in enumerate(p)),1) for p in permutations(range(len(A)))),0)
for T in [(4192,1088,65536),(131345,1188,67584)]:
 A=[[(t>>(6*i+4)&1)^((t>>(6*i+5)&1)<<1) for i in range(3)] for t in T];assert det(A);print('nonzero determinant polynomial',*T,det(A))
# A wrong assertion that ignores the genuine extra for full W is detected.
assert direct((4192,1088,65536),255)[1]>25
assert direct((131345,1188,67584),85)[1]>22
assert direct((1056,),17)[1]>32
print('three false weakenings rejected')
# GF(2^64) verification for the optional two-hole test.
F=(1<<64)|27
def gcd(a,b):
 while b:a,b=b,mod(a,b)
 return a
x=2
for j in range(1,65):
 x=mod(polmul(x,x),F)
 if j==32:assert gcd(x^2,F)==1
assert x==2
print('GF(2^64) irreducible')
