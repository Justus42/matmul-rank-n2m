"""Reproducible F4 normal-price checker. Python standard library only."""
import itertools, json, random
from collections import Counter
from pathlib import Path
from model import A, basis, rank, null, cross
from fano import allspaces,prof,tensor
from local import local
HERE=Path(__file__).resolve().parent
E=sum(1<<(2*i) for i in range(4096))
def sc(x,a):
 if a==0:return 0
 if a==1:return x
 lo=x&E;hi=(x>>1)&E;y=hi|((lo^hi)<<1)
 return y if a==2 else x^y
def mc(a,b):return sc(a,b)
def iv(a):return [None,1,3,2][a]
def en(x):return sum(a<<(2*i) for i,a in enumerate(x))
def bits(x,n):return en([(x>>i)&1 for i in range(n)])
def val(x,i):return (x>>(2*i))&3
def prod(x,y):
 z=0
 while x and y:
  j=(x&-x).bit_length()-1;j//=2
  a=val(x,j);b=val(y,j)
  if b:z^=mc(a,b)<<(2*j)
  x^=a<<(2*j)
 return z
def gfbase(X):
 P={}
 for a in X:
  while a:
   i=(a.bit_length()-1)//2;b=val(a,i)
   if i in P:a^=sc(P[i],b)
   else:P[i]=sc(a,iv(b));break
 return P
def gf_rank(X):return len(gfbase(X))
def gf_red(x,P):
 for j in sorted(P,reverse=True):
  if val(x,j):x^=sc(P[j],val(x,j))
 return x
def gfker(X):
 P={};K=[]
 for j,a in enumerate(X):
  h=1<<(2*j)
  while a:
   i=(a.bit_length()-1)//2;b=val(a,i)
   if i in P:
    x,y=P[i];a^=sc(x,b);h^=sc(y,b)
   else:
    P[i]=sc(a,iv(b)),sc(h,iv(b));break
  if not a:K.append(h)
 return K
def gflin(X,h):
 x=0
 while h:
  j=(h&-h).bit_length()-1;j//=2;b=val(h,j)
  x^=sc(X[j],b);h^=b<<(2*j)
 return x
def Bker(X):
 P={};K=[]
 for j,x in enumerate(X):
  h=1<<j
  while x:
   i=x.bit_length()-1
   if i in P:
    y,k=P[i];x^=y;h^=k
   else:P[i]=x,h;break
  if not x:K.append(h)
 return K
def Blin(X,h):
 x=0
 while h:
  j=(h&-h).bit_length()-1;x^=X[j];h^=1<<j
 return x
def Bcoords(X,y):
 return next((h^(1<<len(X)) for h in Bker(X+[y]) if h>>len(X)&1),None)
def ten(x,y,w):
 z=0
 while x:
  i=(x&-x).bit_length()-1;z^=y<<(i*w);x^=1<<i
 return z
def mask(x):return sum(int(v)<<i for i,v in enumerate(sum(x,[])))
def brent(T,m):
 tar=0
 for i,j,k in itertools.product(range(3),range(2),range(m)):tar^=1<<((2*i+j)*2*m*3*m+(j*m+k)*3*m+i*m+k)
 get=0
 for a,b,c in T:get^=ten(a,ten(b,c,3*m),2*m*3*m)
 return get==tar
def normal_labels(A0):return [cross(a&7,a>>3)for a in A0]
def functions(A0):
 l=[en([((a>>i)&1)^(((a>>(i+3))&1)*2)for a in A0])for i in range(3)]
 b=[en([mc(val(x,j),val(x,j))for j in range(len(A0))])for x in l]
 n=[en([(p>>i)&1 for p in normal_labels(A0)])for i in range(3)]
 Q=[prod(l[i],l[j])for i in range(3)for j in range(i,3)]
 M=[prod(l[i],b[j])for i in range(3)for j in range(3)]
 return l,b,n,Q,M
def proj(x,I):return en([val(x,i)for i in I])
def normal_test():
 l,b,n,Q,M=functions(A)
 N=normal_labels(A)
 print('F4 all 42 labels: quad,mixed,total',gf_rank(Q),gf_rank(M),gf_rank(Q+M))
 assert (gf_rank(Q),gf_rank(M),gf_rank(Q+M))==(6,9,15)
 sm=0
 for p in range(1,8):
  I=[j for j,z in enumerate(N)if z==p]
  qp=gf_rank(proj(x,I)for x in Q);mp=gf_rank(proj(x,I)for x in M)
  assert len(I)==6 and qp==mp==2
  # The row difference between the two projective point classes is N_p;
  # symmetric quotient (diag, offdiag sums) is binary and constant.
  keys=set()
  for j in I:
   row=[val(x,j) for x in M]
   key=en([row[0],row[4],row[8],row[1]^row[3],row[2]^row[6],row[5]^row[7]])
   keys.add(key)
  assert len(keys)==1
  sm^=next(iter(keys))
 assert sm==0
 print('7 normal groups: each 6 orientations, quad/mixed rank 2/2; mixed quotient sum 0')
def arrangement(X,n0):
 A0=[];cols=[]
 for p,S in enumerate(X,1):
  for a in A:
   if cross(a&7,a>>3)==p:
    for x in basis(S):
     A0.append(a);cols.append(x)
 if not cols:return (0,0,0,0,0)
 W=[en([(x>>i)&1 for x in cols]) for i in range(n0)]
 l,b,N,Q,M=functions(A0)
 t,d,c,v=prof(X,n0)
 v0=gf_rank(prod(f,w)for f in N for w in W)
 assert t==gf_rank(W) and v0==v
 NQ=gf_rank(prod(f,w)for f in Q+M for w in W)-v
 quad=gf_rank(prod(f,w)for f in Q for w in W)
 mixed=gf_rank(prod(f,w)for f in M for w in W)-v
 assert mixed<=d-c and quad<=min(6*t,2*d)
 assert NQ<=quad+mixed and 2*NQ<=9*t+5*v
 assert NQ<=12*t and NQ<=4*t+3*v
 return t,d,c,v,NQ
def fano_tests():
 C=Counter()
 # all families of seven subspaces of F2^2.
 for X in itertools.product(allspaces(2),repeat=7):
  t,d,c,v=prof(X,2)
  f=5*v-3*t-2*(d-c)
  assert f>=0
  C[f]+=1
 print('Fano 2D complete',sum(C.values()),'slack range',min(C),max(C))
 rng=random.Random(920)
 for n0 in (1,3,4,5):
  seq=allspaces(n0)
  counts=Counter()
  for trial in range(1000):
   X=tuple(rng.choice(seq)for p in range(7))
   t,d,c,v=prof(X,n0)
   assert 5*v-3*t-2*(d-c)>=0
   if trial<40:
    a=arrangement(X,n0)
    counts['strict' if 2*a[-1]<9*a[0]+5*a[-2] else 'equal']+=1
  print('Fano random',n0,1000,'normal product checks',dict(sorted(counts.items())))
 # Sharp controls: all seven full and six full.
 for X in ([frozenset([0,1])]*7,[frozenset([0,1])]*6+[frozenset([0])]):
  print('sharp normal product model t,d,c,v,Qnorm',arrangement(X,1))
 # A genuine local-compatible map which is not global, for the stronger lifting approach.
 X=tuple(frozenset(S)for S in [[0,3,5,6],[0],[0,6],[0,7],[0,4],[0,2],[0,3]])
 defect,L,G,*_=local(X,3)
 assert defect==1
 print('counterprobe local lifting',prof(X,3),'local/global',L,G)
def moving():
 # Independently reproduce a nonminimal Brent procedure with a prescribed H relation.
 # E=ker(linear relation) in 3*3, X=E+E.
 n=3;rr=1|(2<<3)|(4<<6);basisE=null([rr],9);d=len(basisE);m=2*d
 terms=[];P=[]
 for a in range(1,64):
  # use left bit order row-major (u_i,v_i)
  u=sum((a>>(2*i)&1)<<i for i in range(3));v=sum((a>>(2*i+1)&1)<<i for i in range(3))
  def wedge(p,Z):
   return sum((( ((Z>>(i*n))&7) if p>>j&1 else 0)^(((Z>>(j*n))&7)if p>>i&1 else 0))<<(k*n)for k,(i,j)in enumerate(((0,1),(0,2),(1,2))))
  cols=[]
  for b in range(2*m):
   j=(b%m)//d+(0 if b>=m else 1);z=basisE[b%d]
   cols.append((wedge(u,z)<<(j*9))^(wedge(v,z)<<((j+1)*9)))
  for x in Bker(cols):terms.append((a,x));P.append(ten(a,x,2*m))
 ix=[];V=[];piv={}
 for j,p in enumerate(P):
  y=p
  while y and y.bit_length()-1 in piv:y^=piv[y.bit_length()-1]
  if y:piv[y.bit_length()-1]=y;ix.append(j);V.append(p)
 C=[0]*len(ix)
 for i,k in itertools.product(range(3),range(m)):
  tar=sum(1<<((2*i+j)*2*m+j*m+k)for j in range(2))
  q=Bcoords(V,tar);assert q is not None
  for j in range(len(ix)):
   if q>>j&1:C[j]|=1<<(i*m+k)
 T=[(*terms[j],c)for j,c in zip(ix,C)if c]
 assert brent(T,m)
 return T,m
def frame(T,m,name):
 assert brent(T,m)
 r=len(T);k=5*m-r
 labels=[sum((a>>(2*i+j)&1)<<(i+3*j)for i in range(3)for j in range(2))for a,b,c in T]
 l,b,N,Q,Mf=functions(labels)
 om=[i for i,p in enumerate(normal_labels(labels))if p];Y=[i for i in range(r)if i not in set(om)]
 K0=[bits(x,r)for x in Bker([c for a,b,c in T])]
 # J(y)=β((ω,1)y^T) using color (1,ω).
 J=[en([2*((bb>>j)&1)^((bb>>(m+j))&1)for aa,bb,cc in T])for j in range(m)]
 assert gf_rank(J)==m
 P=gfbase(J)
 # unnormalized Htilde: all l_i*h in J.
 cols=[sum(gf_red(val(x,t)<<(2*t),P)<<(2*r*i)for i,x in enumerate(l))for t in range(r)]
 H=gfker(cols);n=len(H)
 rho=3*n-gf_rank(prod(x,h)for x in l for h in H)
 K=6*n-gf_rank(prod(x,h)for x in Q for h in H)
 S=gf_rank(prod(x,j)for x in l for j in J);g=len(K0)-S
 C=gfbase(prod(x,j)for x in l for j in K0);d=len(C)-3*m-g
 e=n-3*k-g-d
 q=len(om)-len(C)+gf_rank(proj(x,Y)for x in C.values())
 # U0 in restricted Ω coordinate system.
 U=[bits(x,len(om))for x in Bker([T[i][2]for i in om])]
 u=len(U);lo=[proj(x,om)for x in l];bo=[proj(x,om)for x in b]
 L=gf_rank(prod(x,w)for x in lo for w in U)
 MM=gf_rank(prod(x,w)for x in lo+bo for w in U)
 assert L==gf_rank(prod(x,w)for x in bo for w in U)
 ab=[prod(x,w)for x in lo for w in U];ba=[prod(x,w)for x in bo for w in U]
 nO=len(om)
 t=3*u-gf_rank(x^(y<<(2*nO))for x,y in zip(ab,ba))
 # joint space (E,E') as pair, conditions lE=0, bE'=0, bE=lE'.
 PP=[x^(y<<(4*nO))for x,y in zip(ab,ba)]+[(y<<(2*nO))^(x<<(4*nO))for x,y in zip(ab,ba)]
 eta=6*u-gf_rank(PP)-2*t
 ratio=[mc(val(b[0],i) if val(l[0],i) else next(val(b[j],i) for j in range(3)if val(l[j],i)),iv(next(val(x,i)for x in l if val(x,i))))for i in Y]
 # ratio valid on rank-one Y, for any nonzero coordinate.
 for j,i in enumerate(Y):
  assert all(val(bb,i)==mc(ratio[j],val(aa,i))for aa,bb in zip(l,b))
 Dpair=gfker([prod(proj(f,Y),en(ratio))for f in K0]+[proj(f,Y)for f in K0])
 D=gf_rank(x&((1<<(2*len(K0)))-1)for x in Dpair)
 assert D<=g+d+q and q<=g+d
 assert 2*m-19*k-7*g-6*d-6*e+K>=0 and m-9*k-3*g-3*d-3*e+rho>=0
 assert 2*K<=26*(D-u)+12*eta+9*t+5*u
 print('actual Brent',name,'m,r,n,rho,K,u,L,M,t,eta,D,g,d,e,q',m,r,n,rho,K,u,L,MM,t,eta,D,g,d,e,q)
 return K,u,L,MM,t,eta,D
def main():
 normal_test();fano_tests()
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open(HERE/'s0.json'))]
 frame(T,16,'binary-79')
 TT,m=moving()
 frame(TT,m,'single relation (not minimal)')
 a,b,c=TT[0];bad=[(a,b,c^1)]+TT[1:]
 assert not brent(bad,m)
 print('corrupted Brent rejected')
if __name__=='__main__':main()
