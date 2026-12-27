from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from tangent import *
from coreorbit import mul,inverse,gfker,grank,gspan,row_norm
def xor(q):
 z=0
 for a in q:z^=a
 return z
def mat(A,n,m):return [[(A>>(n*i+j))&1 for j in range(n)] for i in range(m)]
def combine(B,c,n):
 return [[xor(mul(k,(A>>(n*i+j))&1) for A,k in zip(B,c)) for j in range(n)] for i in range(n)]
def mm(A,B):
 return [[xor(mul(x,y) for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def inv(A):
 n=len(A);B=[r[:]+[int(i==j) for j in range(n)] for i,r in enumerate(A)]
 for i in range(n):
  k=next((k for k in range(i,n) if B[k][i]),None)
  if k is None:return None
  B[k],B[i]=B[i],B[k];h=inverse(B[i][i]);B[i]=[mul(h,x) for x in B[i]]
  for k in range(n):
   if k!=i:
    h=B[k][i]
    if h:B[k]=[x^mul(h,y) for x,y in zip(B[k],B[i])]
 return [r[n:] for r in B]
def enc(A,V):
 a=xor((x&1)<<(8*i+j) for i,r in enumerate(A) for j,x in enumerate(r))
 b=xor((x>>1)<<(8*i+j) for i,r in enumerate(A) for j,x in enumerate(r))
 u,v=encode(a,V),encode(b,V)
 return [(u>>j&1)|((v>>j&1)<<1) for j in range(len(V))]
if __name__=='__main__':
 R=models();(m,p),_=next(iter(R.items()));X,F,L=make_core(m);S=F[p-1];J6=endom([A if i!=p-1 else [] for i,A in enumerate(F)],8)
 F[p-1]=[S[1]];J=endom(F,8);V=transport(F,8);Hs=[mat(h,8,3) for h in canonical_H(X,3)]
 assert len(J)==6 and len(V)==5
 U=[A for c in gspan([[int(i==j) for i in range(len(J))] for j in range(len(J))],len(J)) if inv(A:=combine(J,c,8)) is not None]
 # H^0 P(s)^-1 J, where P(s) maps variable fiber onto fixed fiber
 def orbit(H):
  return {row_norm([enc(mm(g,A),V) for g in H]) for A in U}
 B=orbit(Hs);print('fixed target units F4',len(U),'binary orbit',len(B))
 for s in (2,3):
  C=[s^1,0,1,0,mul(s,s),0,0,1,s,0,0,0,s]
  P=combine(J6,C,8);Pi=inv(P);assert Pi is not None
  A=orbit([mm(g,Pi) for g in Hs])
  print('nonbinary parameter',s,'orbit',len(A),'intersection with binary',len(A&B))
  assert len(A&B)==0
  if s==2:A2=A
  else:print('two nonbinary specializations intersection',len(A2&A),'union',len(A2|A))
