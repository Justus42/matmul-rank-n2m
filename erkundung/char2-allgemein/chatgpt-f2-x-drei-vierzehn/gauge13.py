"""Verify the actual affine-card equivariance used for the three exact trees.
All maps used by makeaut(), not just random group elements."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from audit12 import *
def auts(MP):
 J=set.intersection(*({v for v in range(32)if m>>v&1}for m in MP))
 # identical greedy order as C++ makeaut
 jb=[]
 for v in sorted(J):
  if rem(v,basis(jb)):jb.append(v)
 cb=[]
 for v in [1,2,4,8,16]:
  if rem(v,basis(jb+cb)):cb.append(v)
 def f(vs):
  return {reduce(xor,(v for j,v in enumerate(vs)if m>>j&1),0):m for m in range(32)}
 coords=f(jb+cb)
 for xs in product(sorted(J-{0}),repeat=len(jb)):
  if rank(xs)!=len(jb):continue
  bb=(*xs,*cb)
  A=[reduce(xor,(v for j,v in enumerate(bb)if coords[x]>>j&1),0)for x in range(32)]
  if A[1]!=1 or A[2]!=2:continue
  assert all((m>>x&1)==(m>>A[x]&1)for m in MP for x in range(32))
  yield A
def test(name):
 z=read('data/'+name);i,ix,jx,k,n,b,g,MP,F,I,EC,YY,VV,td,mu,block=z
 f=[q for _,x,y in YY+VV for q in (*x,*y)]
 # Include group functions, relation generators, corrected cross and local block.
 for c in range(3):
  f += [q for p in range(7)for v in F[c][p]for q in v]
  f += [q for v in mu[c]for q in v]
  f += [q for a in block[c]for v in a for q in v]
 f += [q for a in EC for q in a]
 assert len(f)%5==0
 col=[bits(v>>j&1 for v in f)for j in range(n+1)]
 B=basis(col[1:]);assert len(B)==n
 l=(len(f)+4)//5
 # Transform in groups of 10 bits for fast and exact chunking.
 counts=0
 for A in auts(MP):
  lut=[A[t&31]|(A[t>>5]<<5)for t in range(1024)]
  def ap(x):
   r=0;j=0
   while x:r|=lut[x&1023]<<j;x>>=10;j+=10
   return r
  assert not rem(ap(col[0])^col[0],B)
  assert all(not rem(ap(v),B)for v in col[1:])
  counts+=1
 print(name,'all automorphisms',counts,'free dimension',n,'affine coordinates',len(f),flush=True)
 assert counts==1344
if __name__=='__main__':
 for name in sys.argv[1:]:test(name)
