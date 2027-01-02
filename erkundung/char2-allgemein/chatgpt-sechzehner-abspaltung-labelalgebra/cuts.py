from fast import *
from random import Random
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
def local(T):
 K={}
 for a in range(1,64):
  B=[b for u,b,c in T if u==a];C=[c for u,b,c in T if u==a]
  assert rank(B)==len(B)==rank(C)
  K[a]=B,C
 return K
def t(v,x,m,n):return sum(x<<(m*i) for i in range(n)if v>>i&1)
def pieces(x,m,n):return [(x>>(m*i))&((1<<m)-1)for i in range(n)]
def modes(K,m,n,d):
 R={}
 for a,V in K.items():
  A=V[d]
  for v in range(1,1<<n):
   pivot=(v&-v).bit_length()-1
   Z=[]
   for b in A:
    P=pieces(b,m,n);Z.append(sum((P[i]^ (P[pivot] if v>>i&1 else 0))<<(m*i)for i in range(n)if i!=pivot))
   U=fk(Z)
   W=canonical(xor(pieces(b,m,n)[pivot]for i,b in enumerate(A)if u>>i&1)for u in U)
   assert len(W)==len(U)
   if W:R[a,v]=W
 return R
def line_lattice(K,m,n,d):
 M=modes(K,m,n,d);L=lat(list(M.values()))
 # sort by rank / list lexicographic
 R=[]
 for W in sorted(L):
  S=tuple((a,v)for (a,v),V in M.items()if all(not red(x,V)for x in W))
  r=sum(rank(v for b,v in S if a==b)for a in {a for a,v in S})
  R.append((r,W,S))
 return sorted(R,reverse=True),M
def kernels(K,U,m,n,d):
 S=canonical(U);out={}
 for a,V in K.items():
  A=V[d];out[a]=fk([sum(red(p,S)<<(m*i)for i,p in enumerate(pieces(b,m,n)))for b in A])
 return out
def price(K,U,H,m):
 R=kernels(K,U,m,2,0);S=kernels(K,H,m,3,1)
 x=sum(map(len,R.values()));y=sum(map(len,S.values()))
 z=sum(rank(sum(((u&v).bit_count()%2)<<j for j,v in enumerate(S[a]))for u in R[a])for a in K)
 return x,y,z
def report(tag):
 m,T=load(tag);brent(T,m);K=local(T)
 B,P=line_lattice(K,m,2,0);C,Q=line_lattice(K,m,3,1)
 print(tag,'width,length,mode counts,lattice sizes',m,len(T),len(P),len(Q),len(B),len(C),flush=True)
 print('B', sorted(Counter((s,len(W))for s,W,S in B).items()), 'C', sorted(Counter((s,len(W))for s,W,S in C).items()),flush=True)
 for s,W,S in B[:2]:
  for t,U,V in C[:2]:
   if any((u&h).bit_count()%2 for u in W for h in U):
    u,h=next((u,h)for u in W for h in U if (u&h).bit_count()%2)
    print('sample',s,t,price(K,[u],[h],m),flush=True)
 return m,T,K,B,C,P,Q
if __name__=='__main__':
 for tag in ('s0.json','k4-actual.json','left2-positive.json','mixed-mult.json'):
  report(tag)
