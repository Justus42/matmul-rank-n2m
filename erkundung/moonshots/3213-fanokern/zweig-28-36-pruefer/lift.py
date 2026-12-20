from normal import *
from check import *
def lift(p,N):
 R,U,K=canonical(p);L=[]
 for j in range(3):
  C=[1<<i for i in range(13) if not R[j]>>i&1]
  Y=[right(j,c,R,13) for c in C];P=projection(j,R,U)
  d=len(Y);W=[c<<26 for c in C]+K[j]+[u<<13 for u in K[j]];n=len(W)
  Q=[0]*n
  for x in range(d):
   Q[x]=P[x]<<40
   for a in range(4):Q[x]|=reduce(int.__xor__,[P[v] for v in bits(N[j][a][x])],0)<<(10*a)
  for a in range(4):
   for u,v in enumerate(U):
    if v in K[j]:
     Q[d+len(K[j])*(a//2)+K[j].index(v)]|=1<<(10*a+u+5*(a%2))
  M=[];E=[]
  for a in range(16):
   X=[]
   for f in Q:
    b=f>>40
    X.append((f&((1<<40)-1))^sum(b<<(10*l) for l in bits(a)))
   B=lin_kernel(X);w=next((x for x in B if x&((1<<d)-1)),0)
   if not w:continue
   for x in B:
    if x&((1<<d)-1)==0:x^=w
    if rk(M+[x])>len(M):M.append(x);E.append(a)
  assert len(M)==n
  # columns of inverse M
  for i,(f,a) in enumerate(zip(M,E)):
   V=[sum(((x>>z)&1)<<i for i,x in enumerate(M)) for z in range(n)]
   A={}
   for t,y in enumerate(V):
    b=1<<t
    while y:
     p=y.bit_length()-1
     if p not in A:A[p]=(y,b);break
     w,z=A[p];y^=w;b^=z
   x=1<<i;b=0
   while x:
    y,z=A[x.bit_length()-1];x^=y;b^=z
   O=reduce(int.__xor__,[W[z] for z in bits(b)],0)
   right0=reduce(int.__xor__,[Y[z] for z in bits(f&((1<<d)-1))],0)
   L.append(Term(j,a|((j+1)<<4),right0,O))
 return L
if __name__=="__main__":
 for f in Path('.').glob('normal-hit-*.json'):
  ix=int(f.stem.split('-')[-1]);p=profiles()[ix];U=canonical(p)[1];N=json.loads(f.read_text());L=lift(p,N)
  assert len(L)==36 and reconstruct(L,U)==L
  print(ix,inner(L,U),flush=True)
  json.dump([list((t.j,t.left,t.right,t.out)) for t in L],open('lift-'+str(ix)+'.json','w'))
