from dual_price import *
from random import Random
# formal x,y variables per frame; impose group sum of lambda=1, and masked w_c Pfad sums
def construct(mask=1, copies=1, seed=10):
 frs=[fr for n,fr in FR for _ in range(copies)]
 n=len(frs);R=[]
 def coord(t,d):return (1<<(2*t)) if d==0 else (1<<(2*t+1)) if d==1 else 3<<(2*t)
 for c in range(3):
  for P in range(1,8):R.append(xor(coord(t,c)for t,fr in enumerate(frs)if fr[c]==P))
 for c in range(3):
  for d in range(3):
   for j in range(3):R.append(xor(coord(t,d)for t,fr in enumerate(frs)if (fr[c]&mask).bit_count()%2 and fr[d]>>j&1))
 K=null(R,2*n);m=len(K)
 X=[sum(((x>>j)&1)<<i for i,x in enumerate(K))for j in range(2*n)]
 T=[];P=[]
 for t,(p,q,z)in enumerate(frs):
  a=sum(((p>>j)&1)<<(2*j)|((q>>j)&1)<<(2*j+1)for j in range(3));b=(X[2*t]<<m)|X[2*t+1]
  P.append(sum(b<<(2*m*j)for j in range(6)if a>>j&1));T.append([a,b,0])
 print('formal m,n,prod rank',m,n,rank(P),flush=True)
 if rank(P)<n:return
 # complete naive coordinate products to actual algorithm
 B=basis(P);old=P[:]
 for i in range(6):
  for j in range(m):
   b=1<<((i%2)*m+j);a=1<<i
   x=b<<(2*m*i)
   if red(x,B):B=basis(B+[x]);old.append(x);T.append([a,b,0])
 for i in range(3):
  for j in range(m):
   t=(1<<j)<<(2*m*(2*i));t^=(1<<(m+j))<<(2*m*(2*i+1))
   H=fk(old+[t]);assert len(H)==1
   for k in range(len(T)):
    if H[0]>>k&1:T[k][2]|=1<<(i*m+j)
 # optionally shrink right dimension randomly, preserving product independence
 lift_check(T,m,'dual universal')
 json.dump({'m':m,'terms':T},open('dual-universal.json','w'))
if __name__=='__main__':construct()
