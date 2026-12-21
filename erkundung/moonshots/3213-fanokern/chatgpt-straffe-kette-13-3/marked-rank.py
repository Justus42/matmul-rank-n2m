import ast,sys
from collections import Counter
def xor(xs):
 a=0
 for x in xs:a^=x
 return a
def tensor(p,x,n):return xor(x<<(j*n) for j in range(3) if p>>j&1)
def ker(cols):
 B={};K=[]
 for i,a in enumerate(cols):
  m=1<<i
  while a:
   j=a.bit_length()-1
   if j not in B:B[j]=(a,m);break
   b,n=B[j];a^=b;m^=n
  else:K.append(m)
 return K
def rk(xs):
 xs=list(xs);return len(xs)-len(ker(xs))
def arr(F,u):
 N=len(F);us=[u[3*t+c] for t in range(N) for c in (0,1)]
 # Three scalar equations for every relation among the 2N right generators.
 eq=[xor(1<<(i//2) for i in range(2*N) if s>>i&1 and F[i//2][i%2]>>a&1) for s in ker(us) for a in range(3)]
 z=ker([sum(1<<j for j,s in enumerate(eq) if s>>i&1) for i in range(N)])
 e=[sum(1<<j for j,h in enumerate(z) if h>>i&1) for i in range(N)]
 no=[next(p for p in range(1,8) if all((q&p).bit_count()%2==0 for q in f)) for f in F]
 return rk(tensor(p,e[t],len(z)) for t,f in enumerate(F) for p in f[:2]),rk(tensor(p,e[t],len(z)) for t,p in enumerate(no)),z
def main():
 C=Counter()
 for l in open(sys.argv[1]):
  F,K,j,r,D,W,u=ast.literal_eval(l);N=len(F)
  hr,nr,z=arr(F,u)
  C[N,j,hr,nr,hr+13-j>=11 and nr+16-N>=12]+=1
  if hr+13-j>=11 and nr+16-N>=12:print(l,end='')
 for k,c in sorted(C.items()):print(k,c,file=sys.stderr)
if __name__=='__main__':main()
