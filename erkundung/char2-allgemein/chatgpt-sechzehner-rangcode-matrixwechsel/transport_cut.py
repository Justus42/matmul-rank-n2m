from output_geometry import *
from restriction import ap
def get_transport(T,m):
 O,Pi,Y,Oidx,D,L,LL,M,A=data(T,m)
 # solve F common transporter rows, x->F2^3, P×F(x)=0
 G=[]
 rows=[]
 for t,(a,b,c0)in enumerate(T):
  p=sum(((a>>(2*j)&1)<<j)for j in range(3));q=sum(((a>>(2*j+1)&1)<<j)for j in range(3));x=b>>m;y=b&((1<<m)-1);row=[(p,x),(q,y),(p^q,x^y)]
  rows.extend(row)
 for p,x in rows:
  if p:
   G+= [ten(n,x,m)for n in range(1,8)if not(p&n).bit_count()%2]
 H=null(G,3*m);N=len(H)
 def F(x):
  return sum(((x&((h>>(i*m))&((1<<m)-1))).bit_count()%2)<<(j+i*N)for j,h in enumerate(H)for i in range(3))
 assert rank(F(1<<j)for j in range(m))==3*N
 return N,F
def cut(T,m):
 N,F=get_transport(T,m)
 counts=[]
 for n in range(1,8):
  U=[p for p in range(1,8)if not(p&n).bit_count()%2];u,v=U[:2]
  def project(x):
   x=F(x)
   return sum(xor((x>>(i*N))&((1<<N)-1)for i in range(3)if p>>i&1)<<(j*N)for j,p in enumerate((u,v)))
  G={a:[]for a in range(1,16)};R=[];O=0
  for a,b,c in T:
   a=ap(a,u,v)
   b=(project(b>>m)<<(2*N))|project(b&((1<<m)-1))
   if a:
    G[a].append(b);R.append(sum(b<<(4*N*j)for j in range(4)if a>>j&1))
  cnt=sum(rank(B)for B in G.values())
  V=basis(R)
  # explicit target check, original projection covers target exactly
  for i in range(2):
   for j in range(2*N):
    t=(1<<j)<<(4*N*(2*i));t^=(1<<(2*N+j))<<(4*N*(2*i+1))
    assert not red(t,V)
  counts.append((cnt,len(V)))
 print(m,len(T),'N',N,'cut label sum/product span',counts,'baseline',7*N,'full transport',15*N)
if __name__=='__main__':
 for p in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','c_positive.json','dual-shrink.json'):
  m,T=load(p);cut(T,m)
