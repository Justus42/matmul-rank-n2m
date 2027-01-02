from output_geometry import *
from dual_transport import cross
from cut_opt import coord
from random import Random
def build():
 n=len(FR);R=[]
 def col(t,d):return 1<<(2*t) if d==0 else 1<<(2*t+1) if d==1 else 3<<(2*t)
 for c in range(3):
  for P in range(1,8):R.append(xor(col(t,c)for t,(nn,fr)in enumerate(FR)if fr[c]==P))
 for i in range(3):
  for c in range(2):R.append(xor(col(t,c)for t,(nn,fr)in enumerate(FR)if nn>>i&1))
 K=null(R,2*n);m=len(K)
 X=[sum(((x>>j)&1)<<i for i,x in enumerate(K))for j in range(2*n)]
 seed=[(sum(((p>>j)&1)<<(2*j)|((q>>j)&1)<<(2*j+1)for j in range(3)),X[2*t]<<m|X[2*t+1])for t,(nn,(p,q,r))in enumerate(FR)]
 P=[sum(b<<(2*m*j)for j in range(6)if a>>j&1)for a,b in seed]
 print('univ width',m,'prod rank',rank(P))
 if rank(P)<42:return
 rng=Random(235)
 for d in range(4,10):
  for it in range(50):
   F=[rng.randrange(1<<d)for i in range(m)]
   conv=lambda x:xor(F[i]for i in range(m)if x>>i&1)
   A=[(a,(conv(b>>m)<<d)|conv(b&((1<<m)-1)))for a,b in seed]
   P=[sum(b<<(2*d*j)for j in range(6)if a>>j&1)for a,b in A]
   if rank(P)<42:continue
   B=basis(P);old=P[:];T=[[a,b,0]for a,b in A]
   for i in range(6):
    for j in range(d):
     b=1<<((i%2)*d+j);a=1<<i;x=b<<(2*d*i)
     if red(x,B):B=basis(B+[x]);old.append(x);T.append([a,b,0])
   for i in range(3):
    for j in range(d):
     t=(1<<j)<<(2*d*(2*i));t^=(1<<(d+j))<<(2*d*(2*i+1))
     h=coord(old,t);assert h is not None
     for k in range(len(T)):
      if h>>k&1:T[k][2]|=1<<(i*d+j)
   brent(T,d)
   O,Pi,Y,I,D,L,LL,M,H=data(T,d)
   sig3=sum(rank(Pi)-rank(D[c])-len(Y[c])for c in range(3))
   N=[xor(ten(cross(row[0][0],row[1][0]),T[I[j]][1],2*d)for j,row in enumerate(O)if l>>j&1)for l in L]
   assert len(N)>rank(N)
   print('counter',d,len(T),len(L),rank(N),sig3)
   json.dump({'m':d,'terms':T},open('normal-counter.json','w'));return
if __name__=='__main__':build()
