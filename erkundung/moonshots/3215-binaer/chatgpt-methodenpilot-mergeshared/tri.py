import itertools,collections
from merge import *

def piv(A):
 B={}
 for a in A:
  x=a
  while x:
   i=x.bit_length()-1
   if i in B:x^=B[i]
   else:B[i]=x;break
 return B
def red(x,B):
 for i in sorted(B,reverse=True):
  if x>>i&1:x^=B[i]
 return x
def ker(A):
 B={};D=[]
 for j,x in enumerate(A):
  v=1<<j
  while x:
   i=x.bit_length()-1
   if i in B:x^=B[i][0];v^=B[i][1]
   else:B[i]=x,v;break
  if x==0:D.append(v)
 return D

def inter_coeff(A,B):return ker([red(x,piv(B)) for x in A]) if A else []
def combvec(A,z):
 x=0
 for j,a in enumerate(A):
  if z>>j&1:x^=a
 return x
def haspair(A,B):return next(((a,b) for a in A for b in B if (a&b).bit_count()%2),None)
def intersect_basis(A,B):return [combvec(A,k) for k in inter_coeff(A,B)]

def tri_data(T):
 G=collections.defaultdict(list)
 for a,b,c in T:
  if a and b and c:G[a].append((b,c))
 A={a:tuple(zip(*compress(B))) for a,B in G.items()}
 # Each source group is normalized to its own rank factorization.
 return A

def tri_reduce(T,only=False):
 A=tri_data(T);zero=((),());B={a:[piv(V) for V in X] for a,X in A.items()}
 def coeff(a,b,z):return ker([red(x,B.get(b,[{},{}])[z]) for x in A[a][z]])
 C={};I={}
 for a,b in itertools.product(A,range(1,64)):
  if a==b:continue
  for z in (0,1):C[a,b,z]=coeff(a,b,z)
 # Test every F2-projective line; source one of its occupied points.
 for a in sorted(A):
  V,W=A[a];n=len(V)
  for b in range(1,64):
   c=a^b
   if not c or b>c:continue
   for z in (0,1):
    # all row or all column, plus both mixed combinations below
    U=intersect_basis(C[a,b,z],C[a,c,z]);F=[1<<i for i in range(n)]
    hit=haspair(U,F) if z==0 else haspair(F,U)
    if hit:return (a,b,c,combvec(V,hit[0]),combvec(W,hit[1]),'both same '+str(z))
   for b0,c0 in ((b,c),(c,b)):
    hit=haspair(C[a,b0,0],C[a,c0,1])
    if hit:return (a,b,c,combvec(V,hit[0]),combvec(W,hit[1]),'mixed')
   # Two negative terms (possibly third rank +1).  One can test nonzero
   # bilinear forms on the common input/output spaces separately: for
   # F2 two nonzero forms admit a simultaneous value 1 (proof in report).
   for b0 in (b,c):
    if not b0 in A:continue
    U,H=C[a,b0,0],C[a,b0,1]
    if not haspair(U,H) or not haspair(C[b0,a,0],C[b0,a,1]):continue
    Vs=[combvec(V,i) for i in U];Ws=[combvec(W,i) for i in H]
    X,Y=[spanmap(X) for X in A[b0]]
    # Choose v with both forms nonzero (sum of two witness vectors if necessary).
    vchoices=Vs+[x^y for x,y in itertools.combinations(Vs,2)]
    for v in vchoices:
     for w in Ws+[x^y for x,y in itertools.combinations(Ws,2)]:
      # Evaluate a's pairing through explicit coords, not original terms.
      amap,bmap=spanmap(V),spanmap(W)
      if (amap[v]&bmap[w]).bit_count()%2 and (X[v]&Y[w]).bit_count()%2:return (a,b,c,v,w,'two negative')
    raise AssertionError('two nonzero forms must have simultaneous 1')
 return None

def apply_tri(T,H):
 a,b,c,v,w,*_=H;return merge_axis(T+[(a,v,w),(b,v,w),(c,v,w)])

def test_controls():
 # A rank-3 two-color-factor pattern with no shared rank-one subtraction
 # from two matrices, but a three-color transfer saves one term.
 T=[(1,1,1),(2,1,2),(3,2,1)]
 assert shared(T) is None
 H=tri_reduce(T);assert H is not None
 U=apply_tri(T,H);assert len(U)==2
 def tensor(T):
  B=[0]*4
  for a,b,c in T:
   for i,j in itertools.product(range(2),repeat=2):
    if a>>i&1 and b>>j&1:B[2*i+j]^=c
  return B
 assert tensor(T)==tensor(U)
 print('three-color mutant: pair transfer none; triangle',H,'rank 3->2')
 # Positive control at actual 79er, artificial splitting of one summand
 # into two absent colors. Recompression should repair it.
 T=load('s0');a,v,w=T[0];occ={t[0] for t in T};b=next(b for b in range(1,64) if b not in occ and a^b not in occ and a!=b);S=merge_axis(T[1:]+[(b,v,w),(a^b,v,w)])
 verify(S,16);assert len(S)==80
 H=tri_reduce(S);assert H;U=apply_tri(S,H);assert len(U)<=79;verify(U,16)
 print('actual split 79er: 80->',len(U),'triangle',H[:3],H[-1])
if __name__=='__main__':
 test_controls();T=load('s0');print('original79',tri_reduce(T));G,L,D=cards(T);d=6272;l1=4100;l2=256
 U=merge_axis(project(direct(T,T,16,16),32,l1|(l2<<16),d|(d<<16)));print('mixed count',len(U),'tri',tri_reduce(U));verify(U,31)
