from quotient_probe import *
def pairings(A,bc):return (A&bc).bit_count()%2
def bc(b,c):return sum(((c>>i)&1)*((b>>j)&1)<<(2*i+j)for i in range(3)for j in range(2))
def fromC(Q,m,f):
 C={}
 for a,b,c in Q:
  cc=sum((((c>>(i*m))&((1<<m)-1)&f).bit_count()%2)<<i for i in range(3))
  if cc:
   if a in C and C[a]!=cc:return None
   C[a]=cc
 A=list(sorted(C))
 if rank(A)!=len(A)or len(A)>6:return None
 BC=[]
 for i,a in enumerate(A):
  L=[bc(b,C[a])for b in range(1,4)if [pairings(x,bc(b,C[a]))for x in A]==[int(j==i)for j in range(len(A))]]
  if not L:return None
  BC.append(L[0])
 # choose rank-one dual basis on annihilator and retain fixed rows
 for b,c in itertools.product(range(1,4),range(1,8)):
  x=bc(b,c)
  if any(pairings(a,x)for a in A):continue
  if rank(BC+[x])>len(BC):BC.append(x)
 if len(BC)<6:return None
 As=[next(a for a in range(1,64)if [pairings(a,x)for x in BC]==[int(j==i)for j in range(6)])for i in range(6)]
 assert As[:len(A)]==A
 T=[]
 for a,x in zip(As,BC):
  b,c=next((b,c)for b,c in itertools.product(range(1,4),range(1,8))if bc(b,c)==x);T.append((a,b,c))
 assert brent(T,1) and indep(T,1,2) and indep(T,1,3)
 return T
if __name__=='__main__':
 R=(11,51,56);U=(25,38,63);m,T,_=construction(R,U);Y,_=search();Q=T+Y
 ex=[]
 for f in range(1,256):
  W=fromC(Q,m,f)
  if W:ex.append((f,W))
 print('rank6 arbitrary binary width1 C-morphism possible for f',len(ex),ex[:1])
