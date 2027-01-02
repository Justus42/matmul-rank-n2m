from base import *
from fast import *
def data(T,m):
 O=[];Pi=[];Y=[[],[],[]];Oidx=[];D=[[],[],[]]
 for i,(a,b,c0)in enumerate(T):
  p=sum(((a>>(2*j)&1)<<j)for j in range(3));q=sum(((a>>(2*j+1)&1)<<j)for j in range(3));x=b>>m;y=b&((1<<m)-1);row=[(p,x),(q,y),(p^q,x^y)]
  Pi.append(sum(ten(P,z,m)<<(3*m*d)for d,(P,z)in enumerate(row)))
  for c,(P,z)in enumerate(row):D[c].append(ten(P,z,m))
  if p and q and p!=q:O.append(row);Oidx.append(i)
  else:Y[next(d for d,(P,z)in enumerate(row)if not P)].append(i)
 o=len(O);v=rank(Pi);sig3=[v-rank(D[c])-len(Y[c])for c in range(3)]
 Pio=[Pi[i]for i in Oidx]
 L=fk([sum(z<<((3*(P-1)+c)*m)for c,(P,z)in enumerate(row))for row in O]);b=len(L)
 LL=[];M=[];deltas=[];actual=[];Tups=[]
 N=lambda w: xor(ten(row[0][0],row[1][1],m)for i,row in enumerate(O)if w>>i&1)
 for c in range(3):
  B=basis(l&sum(1<<i for i,row in enumerate(O)if row[c][0]==p)for l in L for p in range(1,8));LL.append(B)
  D0=basis(Pi[i]for i in Y[c]);Q=[red(xor(Pio[i]for i in range(o)if w>>i&1),D0)for w in B]
  W=[xor(w for i,w in enumerate(B)if h>>i&1)for h in fk(Q)];M.append(W)
  N0=lambda w:xor(ten(row[c][0],row[(c+1)%3][1],m)for i,row in enumerate(O)if w>>i&1)
  A=[N0(w)for w in W];actual.append(basis(A))
 return O,Pi,Y,Oidx,D,L,LL,M,actual
def evalrank(C,H):return rank(sum(((x&y).bit_count()%2)<<j for j,y in enumerate(H))for x in C)
def analyze(T,m):
 O,Pi,Y,Oidx,D,L,LL,M,A=data(T,m)
 H=basis(sum(A,[]));J=basis((v>>(m*i))&((1<<m)-1)for v in H for i in range(3))
 rect=[ten(p,x,m)for p in (1,2,4)for x in J]
 C={a:basis(c for p,b,c in T if p==a)for a in range(1,64)}
 HR=[evalrank(V,H)for V in C.values()];JR=[evalrank(V,rect)for V in C.values()]
 R=sum(map(len,C.values()))
 print('m,r,j,H,evals H,J',m,len(T),len(J),len(H),sum(HR),sum(JR),'ratio',sum(JR)/max(1,len(J)),'ranks per A',Counter((h,j)for h,j in zip(HR,JR)))
 # Y/Ω split
 for name,I in [('Omega',Oidx),('Y',sum(Y,[]))]:
  E={a:basis(T[i][2]for i in I if T[i][0]==a)for a in range(1,64)}
  print(name,'eval H,rect',sum(evalrank(U,H)for U in E.values()),sum(evalrank(U,rect)for U in E.values()))
 return J
if __name__=='__main__':
 for p in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','c_positive.json','dual-shrink.json'):
  m,T=load(p);analyze(T,m)
