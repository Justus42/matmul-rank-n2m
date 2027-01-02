from gauge_intertwine import *
from nc_projector import WORDS,idx,coeff_pol,entries,prodpol,addpol
from itertools import product

def rectmult(x,y,a,b,c):
 # x matrix a x b, y b x c, column packed
 return sum(xor((x>>(a*j))&((1<<a)-1)for j in range(b)if y>>(b*i+j)&1)<<(a*i)for i in range(c))
def act(M,x,d):return xor((M>>(d*i))&((1<<d)-1)for i in range(d)if x>>i&1)
def localmaps(d,A,B,C):
 return [{k:sum(coord(C[k],act(M,x,d))<<(len(C[k])*i)for i,x in enumerate(W))for k,W in B.items()}for M in A]

def diag_data(d,A,B,X):
 R=[];T=[coeff_pol(A,c)for c in range(3)]
 for c,e in product(range(3),repeat=2):R+=entries(addpol(prodpol(T[c],T[e],d),dict((w,a)for a,w in T[c])if c==e else {}),d)
 for n in range(1,8):
  ps=[P for P in range(1,8)if not(n&P).bit_count()%2];r=len(B[n,ps[0]])
  for c in range(3):
   G=[coeff_pol(X[n,P],c)for P in ps]
   for i,j in product(range(3),repeat=2):R+=entries(addpol(prodpol(G[i],G[j],r),dict((w,a)for a,w in G[i])if i==j else {}),r)
 return [sum(((r>>j)&1)<<i for i,r in enumerate(R))for j in range(len(WORDS))]

def cross_sig(d,B,C,A0,A1,L0,L1,s,t):
 # A0: h->id, A1:id->h; s,t colors 0 or1 (color2 contains both)
 # each cross product variable contributes product entries for matching colors in the diagonal block
 z=0;off=0;g=mult(A0,A1,d)
 for c,e in product(range(3),repeat=2):
  if c in (s,2)and e in (t,2):z^=g<<off
  off+=d*d
 for n in range(1,8):
  ps=[P for P in range(1,8)if not(n&P).bit_count()%2];r=len(B[n,ps[0]]);q=len(C[n,ps[0]])
  for c in range(3):
   for P,Q in product(ps,repeat=2):
    if c in(s,2)and c in(t,2):z^=rectmult(L0[n,P],L1[n,Q],r,q,r)<<off
    off+=r*r
 return z

def solve(d,A,B,X,allg=True):
 from pathlib import Path
 D=diag_data(d,A,B,X);D0=D[0];V=basis(D[1:]);print('diag rank',len(V),'const remains',bool(red(D0,V)),flush=True)
 G=gl3()if allg else [[1,2,4]];hist=Counter();cols=[]
 for it,g in enumerate(G):
  C=gauge(B,g);S0=hom(d,C,B);S1=hom(d,B,C);L0=localmaps(d,S0,C,B);L1=localmaps(d,S1,B,C)
  V0=[cross_sig(d,B,C,x,y,l0,l1,s,t)for x,l0 in zip(S0,L0)for y,l1 in zip(S1,L1)for s,t in product(range(2),repeat=2)]
  R=basis([red(v,V)for v in V0]);hist[len(R)]+=1;V=basis(V+R);cols+=V0
  if it%20==0 or not red(D0,V):print('gauge',it,g,'cross new',len(R),'rank',len(V),'const remains',bool(red(D0,V)),flush=True)
  if not red(D0,V):return False,g,len(V),D,cols
 return True,None,len(V),D,cols
if __name__=='__main__':
 m,T=load('k4-actual.json');d,A,B,X=coeff(T,m);ok,g,r,D,C=solve(d,A,B,X);print('full stable excluded',ok,'first unexcluded gauge',g,'rank',r,flush=True)
