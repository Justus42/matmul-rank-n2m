from cuts import *
def blocks(K,m):
 A={}
 for a,(B,C) in K.items():
  b=[pieces(x,m,2)for x in B];c=[pieces(x,m,3)for x in C]
  for i in range(2):
   for j in range(3):
    R=[xor(x[i]for x,y in zip(b,c)if y[j]>>k&1)for k in range(m)]
    if any(R):A[a,i,j]=R
 return A
def apply(A,x):
 s=0
 while x:
  j=(x&-x).bit_length()-1;x^=1<<j;s^=A[j]
 return s
class RREF:
 def __init__(self):self.R={}
 def add(self,x):
  while x:
   k=x.bit_length()-1
   if k in self.R:x^=self.R[k]
   else:self.R[k]=x;return x
  return 0
 def red(self,x):
  while x:
   k=x.bit_length()-1
   if k in self.R:x^=self.R[k]
   else:return x
  return 0
def hull(A,U,m):
 R=RREF();Q=[v for u in U if (v:=R.add(u))];start=len(Q)
 while Q and len(R.R)<m:
  u=Q.pop()
  for V in A.values():
   v=R.add(apply(V,u))
   if v:Q.append(v)
   if len(R.R)==m:break
 return start,len(R.R),canonical(R.R.values())
def transport(T,m):
 # independent recreation of common transporter using all endpoint constraints
 G=[]
 for a,b,w in T:
  p=sum(((a>>(2*j)&1))<<j for j in range(3));q=sum(((a>>(2*j+1)&1))<<j for j in range(3));x,y=pieces(b,m,2)[::-1]
  for P,z in ((p,x),(q,y),(p^q,x^y)):
   if P:
    G.extend(t(n,z,m,3)for n in range(1,8)if not(P&n).bit_count()%2)
 H=null(G,3*m);N=len(H)
 K=null([u for h in H for u in pieces(h,m,3)],m)
 return N,K
if __name__=='__main__':
 for tag in ('s0.json','k4-actual.json','left2-positive.json','mixed-mult.json'):
  m,T=load(tag);K=local(T);A=blocks(K,m);N,U=transport(T,m)
  print(tag,'blocks',len(A),'transport',N,'ker',len(U),'hull',hull(A,U,m)[:2], 'one generator',hull(A,[1],m)[:2],flush=True)
