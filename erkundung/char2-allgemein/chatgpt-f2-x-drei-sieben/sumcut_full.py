"""Fixed pure models, all proper cuts at width7, direct sum width14."""
from sumcut import *
from ledger import subs
G1=[(1,1,0,1),(7,3,1,0),(5,2,1,1),(6,2,0,2),(5,3,0,2),(3,2,0,2),(3,3,1,1),(7,3,0,2),(4,1,1,0),(2,3,1,2),(4,2,0,1),(2,1,1,2),(1,1,1,2)]
G2=[(5,5,0),(4,96,0),(2,82,0),(1,65,1),(3,67,2),(2,2,2),(3,88,2),(1,73,0),(7,7,0),(4,32,2),(3,24,1),(1,72,2),(4,100,1)]
def Bgen(G,m):return tuple(basis(tensor(p,x,m)for p,x,c0 in G if c0==c)for c in range(3))
def exactcuts(Bs,X):
 SS=subs(tuple(1<<j for j in range(X)));mx=Counter();N=Counter()
 for S in SS:
  Q=basis(S);j=X-len(Q);N[j]+=1;z=X-j
  def proj(x):return sum(dot((x>>(X*a))&((1<<X)-1),r)<<(a*z+i)for a in range(3)for i,r in enumerate(Q))
  f=sum(len(B)-rank(proj(x)for x in B)for B in Bs);mx[j]=max(mx[j],f)
  lim=2*j-1-(1 if z in (1,2)else 0)
  if j>0 and z>0:assert f<=lim,(j,f,lim)
 return mx,N
def groups(B,m):
 D=null(B,3*m);W=[null([sum(dot(a,tensor(P,1<<j,m))<<j for j in range(m))for a in D],m) for P in range(1,8)]
 return W,sum(map(len,W))-len(B)
if __name__=='__main__':
 G=[(p,tensor(p,mu,2)^(64 if e else 0),c)for p,mu,e,c in G1]
 B=Bgen(G,7);assert rank(x for b in B for x in b)==13
 a,f,Z,r=check(B,7,(64,));assert(a,f,r)==(2,0,0)and not any(Z)
 mx,N=exactcuts(B,7)
 print('toy7',G,'a/f',a,f,'all cuts',sorted(mx.items()),'counts',sorted(N.items()))
 G2p=[t for j,t in enumerate(G2)if j!=3] # remove one layer; corresponding full index16
 B2=Bgen(G2p,7);assert rank(x for b in B2 for x in b)==12
 for p,x,c in G2p:
  y=x&63;assert(y&7)in (0,p)and((y>>3)&3)in(0,p)and(not(y&32)or p==4)
 mx2,N2=exactcuts(B2,7)
 print('toy7 second, removed index3',G2p,'all cuts',sorted(mx2.items()))
 H=G+[(p,x<<7,c)for p,x,c in G2p];B14=Bgen(H,14)
 assert rank(x for b in B14 for x in b)==25
 a,f,Z,r=check(B14,14,(64,8192));dn=list(map(len,Z))
 assert a==4 and f==0 and sum(dn)==6
 assert all(v<=dot(n,5)+dot(n,6)for n,v in enumerate(dn,1))
 Ws=[groups(b,14)for b in B14];rho=sum(v for _,v in Ws)
 assert rho==0 and rank(x for W,_ in Ws for z in W for x in z)==14
 # convolution proves S for every right subspace of the direct sum.
 conv={j:max(mx[i]+mx2[j-i]for i in range(8)if 0<=j-i<=7)for j in range(15)}
 assert all(conv[j]<=2*j-1-(1 if 14-j in (1,2)else 0)for j in range(1,14))
 print('toy14',list(map(len,B14)),'h',5,'k2',2,'a/f',a,f,'dn',dn,'rho',rho,'normal restriction rank',r,'Y anchor upper',5,6,'all cut convolution',sorted(conv.items()))
