from base import *
from fast import *
from output_geometry import data
from transport_cut import get_transport
# reproduce scalar formula independent
def cross(a,b):return ((a>>1&1)*(b>>2&1)^(a>>2&1)*(b>>1&1))|(((a&1)*(b>>2&1)^(a>>2&1)*(b&1))<<1)|(((a&1)*(b>>1&1)^(a>>1&1)*(b&1))<<2)
def aform(p,psi):return sum(psi<<(2*i)for i in range(3)if p>>i&1)
def ten3(a,b,c):return sum(1<<(i+6*j+36*k)for i in range(6)if a>>i&1 for j in range(6)if b>>j&1 for k in range(6)if c>>k&1)
def target(p,q,n):
 P=[p,q];out=0
 for i in range(3):
  for j in range(2):
   for l in range(3):
    for v in range(2):
     if P[v]>>l&1:
      x=cross(1<<i,n)
      out^=sum(1<<((2*i+j)+6*(2*l+1-j)+36*(2*u+v))for u in range(3)if x>>u&1)
 return out
def coord(U,x):
 D={}
 for i,y in enumerate(U):
  h=1<<i
  while y:
   j=y.bit_length()-1
   if j in D:z,k=D[j];y^=z;h^=k
   else:D[j]=y,h;break
 h=0
 while x:
  j=x.bit_length()-1
  if j not in D:return None
  y,k=D[j];x^=y;h^=k
 return h
KEY=[(p,psi,b,d)for p in range(1,7)for psi in (1,2,3)for b in (1,2)for d in (1,2,4)]
YY=[ten3(aform(p,v),aform(p,b),aform(d,v))for p,v,b,d in KEY]
assert rank(YY)==108
C=[]
for n,(p,q,r)in FR:
 a=aform(p,1)^aform(q,2);c=coord(YY,ten3(a,a,a)^target(p,q,n));assert c is not None;C.append(c)
def calc(T,m):
 O,Pi,Y,I,D,L,LL,M,H=data(T,m)
 N,F=get_transport(T,m)
 B=[basis(Pi[i]for i in Y[c])for c in range(3)]
 obs=[sum(red(xor(Pi[I[j]]for j,row in enumerate(O)if row[c][0]==p and l>>j&1),B[c])<<(9*m*(7*c+p-1))for c in range(3)for p in range(1,8))for l in L]
 V=[xor(l for i,l in enumerate(L)if h>>i&1)for h in fk(obs)];b=len(V)
 def hp(P,c,l):return xor(row[(c+1)%3][1]for j,row in enumerate(O)if row[c][0]==P and l>>j&1)
 K=[[ [hp(1<<i,1,l)^hp(1<<i,2,l)for i in range(3)], [hp(1<<i,0,l)^hp(1<<i,2,l)for i in range(3)] ]for l in V]
 def pol(c,M):
  C=[(c>>(m*i))&((1<<m)-1)for i in range(3)]
  return sum((((C[p]&M[q]).bit_count()^(C[q]&M[p]).bit_count())%2)<<j for j,(p,q)in enumerate(((1,2),(0,2),(0,1))))
 D0={(p,psi):0 for p in range(1,8)for psi in (1,2,3)}
 M0=D0.copy();cnt=Counter()
 # pack mixed matrix row in 2N, col in3b
 for t,(a,bb,cc) in enumerate(T):
  p=sum(((a>>(2*j)&1)<<j)for j in range(3));q=sum(((a>>(2*j+1)&1)<<j)for j in range(3));r=p^q
  x,y=bb>>m,bb&((1<<m)-1)
  if p and q and r:
   n=cross(p,q);e=FR.index((n,(p,q,r)));co=C[e]
   h=(F(x)>>((p&-p).bit_length()-1)*N)&((1<<N)-1)
   lvals=sum(((v>>I.index(t))&1)<<j for j,v in enumerate(V))
   for j,(P,psi,beta,d)in enumerate(KEY):
    if co>>j&1:
     row=h<<((beta.bit_length()-1)*N);col=lvals<<((d.bit_length()-1)*b)
     M0[P,psi]^=sum(row<<(2*N*k)for k in range(3*b)if col>>k&1)
  else:
   P=p or q;psi=(1 if p else 0)|(2 if q else 0);cnt[P,psi]+=1
   h0=(F(x)>>((P&-P).bit_length()-1)*N)&((1<<N)-1);h1=(F(y)>>((P&-P).bit_length()-1)*N)&((1<<N)-1)
   beta=h0|(h1<<N)
   ds=[pol(cc,W[0]if psi&1 else W[1])for W in K]
   col=sum(((d>>i)&1)<<(i*b+j)for j,d in enumerate(ds)for i in range(3))
   D0[P,psi]^=sum(beta<<(2*N*k)for k in range(3*b)if col>>k&1)
 def matrank(x):return rank((x>>(2*N*k))&((1<<(2*N))-1)for k in range(3*b))
 for psi in (1,2,3):
  Z=D0[7,psi]
  assert all(D0[P,psi]==M0[P,psi]^Z for P in range(1,8))
  a=sum(matrank(D0[P,psi])for P in range(1,8))
  low=sum(matrank(M0[P,psi]^M0[Q,psi])for P,Q in combinations(range(1,8),2))
  print('psi',psi,'Y actual',sum(cnt[P,psi]for P in range(1,8)),'matrix rank sum',a,'pair lower', (low+5)//6)
 print('m,r,N,b_valid',m,len(T),N,b)
if __name__=='__main__':
 for pn in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','c_positive.json','dual-shrink.json','normal-counter.json'):
  m,T=load(pn);calc(T,m)
